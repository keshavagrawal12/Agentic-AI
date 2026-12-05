"""Functions that analyse cleaned race data."""
import json

import pandas as pd
from semantic_kernel.functions import kernel_function


class AnalysisPlugin:

    @kernel_function(name="calculate_performance", description="Calculate driver and team performance")
    def calculate_performance(self, data_json: str) -> str:
        data = json.loads(data_json)
        df = pd.DataFrame(data["rows"])
        df["finish"] = pd.to_numeric(df["finish"])
        df["gained"] = df["grid"] - df["finish"]
        df["win"] = df["finish"] == 1
        df["podium"] = df["finish"] <= 3
        df["dnf"] = df["finish"].isna()

        drivers = df.groupby(["driver", "team"], as_index=False).agg(
            races=("race_no", "count"),
            points=("points", "sum"),
            wins=("win", "sum"),
            podiums=("podium", "sum"),
            dnfs=("dnf", "sum"),
            average_finish=("finish", "mean"),
            average_gained=("gained", "mean"),
        )
        drivers = drivers.sort_values(["points", "wins"], ascending=False).round(2)

        # Performance category based on average points per race
        per_race = drivers["points"] / drivers["races"]
        drivers["category"] = per_race.apply(
            lambda p: "Front runner" if p >= 15 else ("Midfield" if p >= 10 else "Needs improvement")
        )

        teams = df.groupby("team", as_index=False)["points"].sum()
        teams = teams.sort_values("points", ascending=False)

        return json.dumps({
            "drivers": json.loads(drivers.to_json(orient="records")),
            "teams": json.loads(teams.to_json(orient="records")),
            "races_analysed": int(df["race_no"].nunique()),
            "cleaning_log": data["cleaning_log"],
        })

    @kernel_function(name="detect_pit_outliers", description="Find unusual pit stop times using IQR")
    def detect_pit_outliers(self, data_json: str, multiplier: float = 1.5) -> str:
        multiplier = float(multiplier)
        if multiplier <= 0:
            raise ValueError("Multiplier must be greater than 0")

        data = json.loads(data_json)
        df = pd.DataFrame(data["rows"])
        real = df[~df["pit_filled"]]  # ignore filled values
        if len(real) < 4:
            raise ValueError("At least 4 recorded pit stops are needed")

        q1, q3 = real["pit_stop_sec"].quantile([0.25, 0.75])
        lower = q1 - multiplier * (q3 - q1)
        upper = q3 + multiplier * (q3 - q1)
        is_outlier = (real["pit_stop_sec"] < lower) | (real["pit_stop_sec"] > upper)
        outliers = real[is_outlier]
        normal = real[~is_outlier]
        team_average = normal.groupby("team")["pit_stop_sec"].mean().sort_values().round(3)

        return json.dumps({
            "lower_limit": round(float(lower), 3),
            "upper_limit": round(float(upper), 3),
            "recorded_stops": len(real),
            "outliers": json.loads(outliers[["race", "driver", "team", "pit_stop_sec"]].to_json(orient="records")),
            "team_average_without_outliers": team_average.to_dict(),
        })
