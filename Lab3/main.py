"""F1 Race Performance Analysis API - Lab 3 (Agentic AI)
Keshav Agrawal | 24215213
"""
from pathlib import Path
from typing import Literal, Optional

import pandas as pd
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field

DATA_FILE = Path(__file__).parent / "data" / "race_results.csv"
POINTS = {1: 25, 2: 18, 3: 15, 4: 12, 5: 10, 6: 8, 7: 6, 8: 4, 9: 2, 10: 1}

# Load the dataset once when the app starts
df = pd.read_csv(DATA_FILE)

app = FastAPI(
    title="F1 Race Performance Analysis API",
    description="Analyse driver, team and pit stop performance using a sample racing season.",
    version="1.0.0",
)


class RaceResult(BaseModel):
    race_no: int = Field(..., ge=1, le=24, examples=[9])
    race: str = Field(..., min_length=3, max_length=40, examples=["Qatar"])
    driver: str = Field(..., examples=["Arjun Mehta"])
    grid: int = Field(..., ge=1, le=20, examples=[2])
    finish: Optional[int] = Field(None, ge=1, le=20, examples=[1])
    pit_stop_sec: Optional[float] = Field(None, gt=1.5, lt=60, examples=[2.4])
    status: Literal["Finished", "DNF"] = "Finished"


class CompareRequest(BaseModel):
    driver_1: str = Field(..., examples=["Arjun Mehta"])
    driver_2: str = Field(..., examples=["Kenji Sato"])


def to_records(data: pd.DataFrame):
    """Convert a DataFrame to a list of dictionaries. Empty values become null."""
    data = data.astype(object)
    return data.where(data.notna(), None).to_dict(orient="records")


def find_driver(name: str) -> str:
    """Return the correct driver name (ignores capital letters) or raise 404."""
    for driver in df["driver"].unique():
        if driver.lower() == name.strip().lower():
            return driver
    raise HTTPException(status_code=404, detail=f"Driver '{name}' not found")


def driver_stats(name: str) -> dict:
    """Calculate the performance figures of one driver."""
    d = df[df["driver"] == name]
    finished = d.dropna(subset=["finish"])
    gained = finished["grid"] - finished["finish"]
    has_finish = len(finished) > 0
    pits = d["pit_stop_sec"].dropna()
    return {
        "driver": name,
        "team": d["team"].iloc[0],
        "races": int(len(d)),
        "total_points": int(d["points"].sum()),
        "wins": int((d["finish"] == 1).sum()),
        "podiums": int((d["finish"] <= 3).sum()),
        "dnfs": int((d["status"] == "DNF").sum()),
        "average_finish": round(float(finished["finish"].mean()), 2) if has_finish else None,
        "average_positions_gained": round(float(gained.mean()), 2) if has_finish else None,
        "finish_std_dev": round(float(finished["finish"].std()), 2) if len(finished) > 1 else None,
        "median_pit_stop_sec": round(float(pits.median()), 2) if len(pits) else None,
    }


@app.get("/", tags=["General"])
def home():
    """Welcome endpoint."""
    return {
        "message": "Welcome to the F1 Race Performance Analysis API",
        "records": int(len(df)),
        "documentation": "/docs",
    }


@app.get("/drivers", tags=["Data"])
def list_drivers():
    """List all drivers with their teams."""
    return to_records(df[["driver", "team"]].drop_duplicates())


@app.get("/results", tags=["Data"])
def get_results(race_no: Optional[int] = Query(None, ge=1, le=24)):
    """Show all race results, or the results of one race."""
    data = df if race_no is None else df[df["race_no"] == race_no]
    if data.empty:
        raise HTTPException(status_code=404, detail=f"No results for race number {race_no}")
    return to_records(data)


@app.post("/results", status_code=201, tags=["Data"])
def add_result(result: RaceResult):
    """Add a new race result. Points are calculated automatically."""
    global df
    driver = find_driver(result.driver)

    if result.status == "Finished" and result.finish is None:
        raise HTTPException(status_code=400, detail="A finished driver needs a finish position")
    if result.status == "DNF" and result.finish is not None:
        raise HTTPException(status_code=400, detail="A DNF result cannot have a finish position")

    same_race = df[df["race_no"] == result.race_no]
    if not same_race.empty and same_race["race"].iloc[0].lower() != result.race.strip().lower():
        raise HTTPException(status_code=400, detail=f"Race {result.race_no} is {same_race['race'].iloc[0]}")
    if (same_race["driver"] == driver).any():
        raise HTTPException(status_code=409, detail="This driver already has a result for this race")
    if result.finish is not None and (same_race["finish"] == result.finish).any():
        raise HTTPException(status_code=409, detail="This finish position is already taken")

    row = result.model_dump()
    row["driver"] = driver
    row["race"] = result.race.strip()
    row["team"] = df.loc[df["driver"] == driver, "team"].iloc[0]
    row["points"] = POINTS.get(result.finish, 0)

    new_row = pd.DataFrame([row])[df.columns]
    df = pd.concat([df, new_row], ignore_index=True)
    return {"message": "Result added", "result": to_records(new_row)[0]}


@app.get("/drivers/{name}/summary", tags=["Custom Actions"])
def driver_summary(name: str):
    """Custom action: performance summary of a driver."""
    return driver_stats(find_driver(name))


@app.post("/compare", tags=["Custom Actions"])
def compare_drivers(request: CompareRequest):
    """Custom action: compare two drivers head to head."""
    a = find_driver(request.driver_1)
    b = find_driver(request.driver_2)
    if a == b:
        raise HTTPException(status_code=400, detail="Choose two different drivers")

    # Only races that both drivers finished are counted
    table = df.pivot(index="race_no", columns="driver", values="finish")[[a, b]].dropna()
    stats_a, stats_b = driver_stats(a), driver_stats(b)

    if stats_a["total_points"] == stats_b["total_points"]:
        leader = "Tied on points"
    else:
        leader = a if stats_a["total_points"] > stats_b["total_points"] else b

    return {
        "points_leader": leader,
        "points_difference": abs(stats_a["total_points"] - stats_b["total_points"]),
        "head_to_head": {
            "races_both_finished": int(len(table)),
            a: int((table[a] < table[b]).sum()),
            b: int((table[b] < table[a]).sum()),
        },
        "driver_stats": [stats_a, stats_b],
    }


@app.get("/standings", tags=["Custom Actions"])
def standings(by: Literal["driver", "team"] = "driver"):
    """Custom action: championship standings for drivers or teams."""
    table = df.groupby(by, as_index=False)["points"].sum()
    table = table.sort_values("points", ascending=False).reset_index(drop=True)
    table.insert(0, "position", range(1, len(table) + 1))
    return to_records(table)


@app.get("/analysis/pit-outliers", tags=["Custom Actions"])
def pit_outliers(multiplier: float = Query(1.5, ge=0.5, le=5)):
    """Custom action: find unusual pit stop times using the IQR method."""
    times = df["pit_stop_sec"].dropna()
    q1, q3 = times.quantile(0.25), times.quantile(0.75)
    iqr = q3 - q1
    lower, upper = q1 - multiplier * iqr, q3 + multiplier * iqr
    outliers = df[(df["pit_stop_sec"] < lower) | (df["pit_stop_sec"] > upper)]
    return {
        "q1": round(float(q1), 3),
        "q3": round(float(q3), 3),
        "lower_limit": round(float(lower), 3),
        "upper_limit": round(float(upper), 3),
        "outlier_count": int(len(outliers)),
        "outliers": to_records(outliers[["race", "driver", "team", "pit_stop_sec"]]),
    }


@app.get("/analysis/missing-values", tags=["Custom Actions"])
def missing_values():
    """Custom action: count the missing values in each column."""
    counts = df.isna().sum()
    return {
        "total_rows": int(len(df)),
        "missing": {
            col: {"count": int(n), "percent": round(float(n) / len(df) * 100, 2)}
            for col, n in counts.items() if n > 0
        },
    }
