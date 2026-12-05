"""Functions that load and clean race data."""
import json
from pathlib import Path

import pandas as pd
from semantic_kernel.functions import kernel_function

REQUIRED = ["race_no", "race", "driver", "team", "grid", "finish", "pit_stop_sec", "status"]
POINTS = {1: 25, 2: 18, 3: 15, 4: 12, 5: 10, 6: 8, 7: 6, 8: 4, 9: 2, 10: 1}


class DataPlugin:

    @kernel_function(name="load_data", description="Load race results from a CSV file")
    def load_data(self, file_path: str) -> str:
        path = Path(file_path)
        if not path.is_file():
            raise ValueError(f"File not found: {file_path}")
        if path.suffix.lower() != ".csv":
            raise ValueError("Only CSV files are supported")

        df = pd.read_csv(path, dtype=str)
        missing = [col for col in REQUIRED if col not in df.columns]
        if missing:
            raise ValueError(f"Missing columns: {', '.join(missing)}")
        if df.empty:
            raise ValueError("The file has no data rows")

        return json.dumps({"rows": json.loads(df.to_json(orient="records"))})

    @kernel_function(name="clean_data", description="Clean race results")
    def clean_data(self, data_json: str) -> str:
        df = pd.DataFrame(json.loads(data_json)["rows"])
        log = {"rows_received": len(df)}

        # 1. Fix extra spaces and capital letters in text columns
        for col in ["race", "driver", "team", "status"]:
            df[col] = df[col].fillna("").str.strip()
            key = df[col].str.lower()
            common = df.groupby(key)[col].agg(lambda s: s.mode().iloc[0])
            df[col] = key.map(common)

        # 2. Convert number columns. Text such as "N/A" becomes empty
        for col in ["race_no", "grid", "finish", "pit_stop_sec"]:
            df[col] = pd.to_numeric(df[col], errors="coerce")

        # 3. Remove invalid rows
        finished = df["status"].str.lower() == "finished"
        retired = df["status"].str.lower() == "dnf"
        valid = (
            (df["driver"] != "")
            & (df["team"] != "")
            & df["race_no"].between(1, 24)
            & df["grid"].between(1, 20)
            & ((finished & df["finish"].between(1, 20)) | (retired & df["finish"].isna()))
        )
        log["invalid_rows_removed"] = int((~valid).sum())
        df = df[valid]

        # 4. Remove duplicate results
        before = len(df)
        df = df.drop_duplicates(subset=["race_no", "driver"]).copy()
        log["duplicate_rows_removed"] = before - len(df)

        if df.empty:
            raise ValueError("No valid rows left after cleaning")

        # 5. Fill missing pit stop times with the median
        df.loc[df["pit_stop_sec"] <= 0, "pit_stop_sec"] = float("nan")
        df["pit_filled"] = df["pit_stop_sec"].isna()
        if df["pit_filled"].all():
            raise ValueError("No pit stop times are available")
        log["pit_times_filled"] = int(df["pit_filled"].sum())
        df["pit_stop_sec"] = df["pit_stop_sec"].fillna(df["pit_stop_sec"].median())

        # 6. Calculate points from the finishing position
        df["points"] = df["finish"].map(POINTS).fillna(0).astype(int)
        log["rows_after_cleaning"] = len(df)

        return json.dumps({"rows": json.loads(df.to_json(orient="records")), "cleaning_log": log})
