"""Semantic Kernel service wrapper: registers plugins and runs function chains."""
import logging
from pathlib import Path

from semantic_kernel import Kernel
from semantic_kernel.functions import KernelArguments

from plugins import AnalysisPlugin, DataPlugin, ReportPlugin

# Hide the library's long error logs. The wrapper shows its own short messages
logging.getLogger("semantic_kernel").setLevel(logging.CRITICAL)

# Each step: (plugin, function, name of the input argument)
CHAINS = {
    "performance": [
        ("data", "load_data", "file_path"),
        ("data", "clean_data", "data_json"),
        ("analysis", "calculate_performance", "data_json"),
        ("report", "performance_report", "performance_json"),
    ],
    "pitstop": [
        ("data", "load_data", "file_path"),
        ("data", "clean_data", "data_json"),
        ("analysis", "detect_pit_outliers", "data_json"),
        ("report", "pit_report", "outlier_json"),
    ],
}


class RaceAnalysisService:

    def __init__(self, output_dir: str = "outputs"):
        self.kernel = Kernel()
        self.kernel.add_plugin(DataPlugin(), plugin_name="data")
        self.kernel.add_plugin(AnalysisPlugin(), plugin_name="analysis")
        self.kernel.add_plugin(ReportPlugin(), plugin_name="report")
        self.output_dir = Path(output_dir)

    def list_functions(self) -> list:
        return [f"{f.plugin_name}.{f.name}" for f in self.kernel.get_full_list_of_function_metadata()]

    async def run_function(self, plugin: str, function: str, **inputs) -> str:
        """Run one registered function through the kernel."""
        try:
            result = await self.kernel.invoke(
                plugin_name=plugin, function_name=function, arguments=KernelArguments(**inputs)
            )
        except Exception as error:
            # Semantic Kernel wraps errors, so find the original message
            while error.__cause__ is not None:
                error = error.__cause__
            raise RuntimeError(f"{plugin}.{function} failed: {error}") from None
        return str(result.value)

    async def run_chain(self, chain: str, file_path: str, label: str = None, verbose: bool = True, **options) -> dict:
        """Run a chain. The output of each step is the input of the next step."""
        if chain not in CHAINS:
            return {"success": False, "error": f"Unknown chain '{chain}'. Choose from: {', '.join(CHAINS)}"}

        folder = self.output_dir / (label or chain)
        folder.mkdir(parents=True, exist_ok=True)
        for old in folder.glob("step_*"):
            old.unlink()

        value = file_path
        steps = CHAINS[chain]
        for number, (plugin, function, argument) in enumerate(steps, start=1):
            inputs = {argument: value}
            if function == "detect_pit_outliers" and "multiplier" in options:
                inputs["multiplier"] = options["multiplier"]
            try:
                value = await self.run_function(plugin, function, **inputs)
            except RuntimeError as error:
                if verbose:
                    print(f"Step {number} stopped the chain -> {error}")
                return {"success": False, "failed_step": number, "error": str(error)}

            extension = "md" if plugin == "report" else "json"
            output_file = folder / f"step_{number}_{function}.{extension}"
            output_file.write_text(value, encoding="utf-8")
            if verbose:
                preview = value if len(value) <= 250 else value[:250] + " ..."
                print(f"Step {number}/{len(steps)}: {plugin}.{function}")
                print(f"Saved: {output_file.as_posix()}")
                print(preview if extension == "json" else "(final report)")
                print("-" * 70)

        return {"success": True, "result": value}
