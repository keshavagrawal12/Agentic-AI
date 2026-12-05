"""Lab 4: Race analysis using Semantic Kernel function chains.
Keshav Agrawal | 24215213

Run:  python main.py
      python main.py data/race_data_first3.csv
"""
import asyncio
import sys

from service_wrapper import CHAINS, RaceAnalysisService


async def main():
    file_path = sys.argv[1] if len(sys.argv) > 1 else "data/race_data.csv"
    service = RaceAnalysisService()
    print("Registered functions:", ", ".join(service.list_functions()))

    for chain in CHAINS:
        print(f"\n===== {chain.upper()} CHAIN =====")
        outcome = await service.run_chain(chain, file_path)
        if outcome["success"]:
            print(outcome["result"])


if __name__ == "__main__":
    asyncio.run(main())
