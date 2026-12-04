# F1 Race Performance Analysis API

Lab 3: Creating a FastAPI Service with Custom Actions and OpenAPI Specification (Agentic AI)

## 1. Student Details

- **Name:** Keshav Agrawal
- **Registration Number:** 24215213

## 2. Problem Statement and Objectives

**Problem statement:** Race results contain a lot of useful information, but it is hard to judge drivers and teams by looking at a raw table. This API takes the results of a racing season and turns them into simple performance figures.

**Objectives:**
- Build a REST API using FastAPI with GET and POST requests.
- Create custom actions for driver summaries, driver comparison, standings, pit stop outliers and missing values.
- Validate inputs and return clear error messages.
- Generate and study the OpenAPI specification.
- Test the API using Swagger UI.

Machine learning is not used in this project.

## 3. Dataset Description

File: `data/race_results.csv`

This is a **sample dataset created for this lab**. The drivers, teams and results are fictional. It has 48 rows (8 races, 6 drivers, 3 teams).

| Column | Meaning |
|---|---|
| race_no | Race number in the season |
| race | Race location |
| driver | Driver name |
| team | Team name |
| grid | Starting position |
| finish | Finishing position (empty if the driver retired) |
| points | Points scored |
| pit_stop_sec | Pit stop time in seconds (empty if not recorded) |
| status | Finished or DNF (Did Not Finish) |

The data has 5 missing finish positions, 5 missing pit stop times and 2 unusually slow pit stops, so that the analysis actions have something to find.

## 4. Installation and Execution

Requires Python 3.10 or above.

```bash
git clone https://github.com/<your-username>/Lab03-FastAPI-DataScience.git
cd Lab03-FastAPI-DataScience
pip install -r requirements.txt
```

**Option A: Run the notebook**

```bash
jupyter notebook Lab03_FastAPI.ipynb
```

Run the cells from top to bottom.

**Option B: Run from the terminal**

```bash
uvicorn main:app --reload
```

Use only one option at a time, because both use port 8000.

| Page | URL |
|---|---|
| Swagger UI | http://127.0.0.1:8000/docs |
| ReDoc | http://127.0.0.1:8000/redoc |
| OpenAPI specification | http://127.0.0.1:8000/openapi.json |

## 5. API Endpoints and Custom Actions

| Method | Endpoint | Purpose | Type |
|---|---|---|---|
| GET | `/` | Welcome message | General |
| GET | `/drivers` | List drivers and teams | Data |
| GET | `/results` | All results, or one race using `race_no` | Data |
| POST | `/results` | Add a new race result | Data |
| GET | `/drivers/{name}/summary` | Points, wins, podiums, DNFs, averages and consistency of a driver | Custom action |
| POST | `/compare` | Head to head comparison of two drivers | Custom action |
| GET | `/standings` | Driver or team standings | Custom action |
| GET | `/analysis/pit-outliers` | Unusual pit stop times using the IQR method | Custom action |
| GET | `/analysis/missing-values` | Missing value count and percentage | Custom action |

**How some figures are calculated**
- *Positions gained* = grid position minus finish position.
- *Finish standard deviation:* a lower value means a more consistent driver.
- *IQR method:* a pit stop is an outlier if it is below Q1 - 1.5 x IQR or above Q3 + 1.5 x IQR.
- *Points:* 25, 18, 15, 12, 10, 8, 6, 4, 2, 1 for positions 1 to 10.

New results added through POST are kept in memory only. They are cleared when the server restarts.

## 6. Sample Inputs and Outputs

### Driver summary
`GET /drivers/Arjun Mehta/summary`

```json
{
  "driver": "Arjun Mehta",
  "team": "Falcon Racing",
  "races": 8,
  "total_points": 169,
  "wins": 4,
  "podiums": 8,
  "dnfs": 0,
  "average_finish": 1.62,
  "average_positions_gained": 0.0,
  "finish_std_dev": 0.74,
  "median_pit_stop_sec": 2.4
}
```

### Compare two drivers
`POST /compare`

Input:
```json
{"driver_1": "Arjun Mehta", "driver_2": "Kenji Sato"}
```

Output (driver statistics shortened):
```json
{
  "points_leader": "Arjun Mehta",
  "points_difference": 23,
  "head_to_head": {"races_both_finished": 8, "Arjun Mehta": 6, "Kenji Sato": 2}
}
```

### Add a result
`POST /results`

Input:
```json
{"race_no": 9, "race": "Qatar", "driver": "Arjun Mehta", "grid": 2,
 "finish": 1, "pit_stop_sec": 2.4, "status": "Finished"}
```

Output (status 201):
```json
{
  "message": "Result added",
  "result": {"race_no": 9, "race": "Qatar", "driver": "Arjun Mehta",
             "team": "Falcon Racing", "grid": 2, "finish": 1, "points": 25,
             "pit_stop_sec": 2.4, "status": "Finished"}
}
```

### Error handling

| Test | Status | Message |
|---|---|---|
| Same result added twice | 409 | This driver already has a result for this race |
| Unknown driver | 404 | Driver 'Unknown Driver' not found |
| Driver compared with himself | 400 | Choose two different drivers |
| Grid position of 50 | 422 | Input should be less than or equal to 20 |
| `by=engine` in standings | 422 | Input should be 'driver' or 'team' |

## 7. Results and Learning Outcomes

**Results (original dataset)**
- Arjun Mehta leads the drivers' standings with 169 points, 23 ahead of Kenji Sato.
- Apex Motorsport leads the teams' standings with 276 points, followed by Falcon Racing (240) and Velocity GP (146).
- Arjun Mehta finished on the podium in all 8 races.
- Two pit stop outliers were found: 9.8 s (Daniel Weber, Japan) and 8.4 s (Marco Rossi, Singapore).
- `finish` and `pit_stop_sec` each have 5 missing values (10.42%).

**Learning outcomes**
- Creating GET and POST endpoints with FastAPI.
- Validating inputs with Pydantic and using proper HTTP status codes.
- Using Pandas for grouping, summary statistics, outliers and missing values.
- Understanding how FastAPI generates the OpenAPI specification.
- Testing an API and managing the project with GitHub.

## Project Structure

```
Lab03-FastAPI-DataScience/
├── main.py
├── Lab03_FastAPI.ipynb
├── requirements.txt
├── README.md
├── openapi.json
├── .gitignore
├── reflection.md
├── data/race_results.csv
└── screenshots/
```
