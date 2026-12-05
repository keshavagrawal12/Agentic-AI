"""Functions that turn analysis results into readable reports."""
import json

import pandas as pd
from semantic_kernel.functions import kernel_function


def table(rows: list) -> str:
    """Make a Markdown table from a list of dictionaries."""
    df = pd.DataFrame(rows)
    lines = ["| " + " | ".join(df.columns) + " |", "|" + "---|" * len(df.columns)]
    for row in df.itertuples(index=False):
        lines.append("| " + " | ".join(str(value) for value in row) + " |")
    return "\n".join(lines)


class ReportPlugin:

    @kernel_function(name="performance_report", description="Write the performance report")
    def performance_report(self, performance_json: str) -> str:
        data = json.loads(performance_json)
        best, team = data["drivers"][0], data["teams"][0]
        log = "\n".join(f"- {key.replace('_', ' ')}: {value}" for key, value in data["cleaning_log"].items())
        return (
            "# Race Performance Report\n\n"
            f"Races analysed: {data['races_analysed']}\n\n"
            "## Summary\n"
            f"- Top driver: {best['driver']} with {best['points']} points and {best['wins']} wins\n"
            f"- Top team: {team['team']} with {team['points']} points\n\n"
            "## Driver performance\n" + table(data["drivers"]) + "\n\n"
            "## Team standings\n" + table(data["teams"]) + "\n\n"
            "## Data cleaning\n" + log + "\n"
        )

    @kernel_function(name="pit_report", description="Write the pit stop report")
    def pit_report(self, outlier_json: str) -> str:
        data = json.loads(outlier_json)
        fastest = next(iter(data["team_average_without_outliers"]))
        slow = table(data["outliers"]) if data["outliers"] else "No unusual pit stops found."
        averages = [{"team": t, "average_sec": v} for t, v in data["team_average_without_outliers"].items()]
        return (
            "# Pit Stop Report\n\n"
            f"Recorded stops: {data['recorded_stops']}\n\n"
            f"Normal range: {data['lower_limit']} to {data['upper_limit']} seconds\n\n"
            "## Unusual pit stops\n" + slow + "\n\n"
            "## Team averages (without outliers)\n" + table(averages) + "\n\n"
            f"Fastest pit crew: {fastest}\n"
        )
