# Race Weekend Analysis using Semantic Kernel Function Chains

Lab 4: Building a Semantic Kernel Service Wrapper with Function Chains (Agentic AI)

## 1. Student Details
- **Name:** Keshav Agrawal
- **Registration Number:** 24215213

## 2. Problem Statement and Objectives
**Problem statement:** After a set of races, the raw results often contain spelling differences, duplicate rows, wrong values and missing pit stop times. Cleaning and analysing them by hand is slow and easy to get wrong. This project automates the work with Semantic Kernel function chains.

**Objectives:**
- Write reusable native Python functions and register them as Semantic Kernel plugins.
- Build a service wrapper that runs single functions and complete chains.
- Pass the output of each function to the next one.
- Clean the data, measure driver and team performance, and find unusual pit stops.
- Handle wrong inputs with clear messages.

No machine learning, language model or API key is used.

## 3. Dataset Description
All data is **sample data created for this lab**. Drivers, teams and results are fictional.

| File | Purpose |
|---|---|
| `data/race_data.csv` | Main input: 53 rows (48 valid results plus deliberate mistakes) |
| `data/race_data_first3.csv` | Smaller dataset with the first 3 races |
| `data/test_missing_column.csv` | Test: the `finish` column is missing |
| `data/test_empty.csv` | Test: headings only |
| `data/test_all_invalid.csv` | Test: every row is invalid |

| Column | Meaning |
|---|---|
| race_no, race | Race number and location |
| driver, team | Driver and team names |
| grid, finish | Starting and finishing position (finish is empty for DNF) |
| pit_stop_sec | Pit stop time in seconds |
| status | Finished or DNF |

Mistakes added to the main file: inconsistent capital letters and spaces, duplicate rows, a grid position of 45, a missing driver name, a finished driver with no position, and missing or "N/A" pit times.

## 4. Installation and Execution
Requires Python 3.10 or above.

```bash
git clone https://github.com/<your-username>/Lab04-SemanticKernel-FunctionChains.git
cd Lab04-SemanticKernel-FunctionChains
pip install -r requirements.txt
```

**Notebook:** open `Lab04_SemanticKernel.ipynb` in VS Code or Jupyter and run all cells from the top.

**Terminal:**
```bash
python main.py
python main.py data/race_data_first3.csv
```

## 5. Description of Individual Functions

| Plugin.Function | Input | Output | What it does |
|---|---|---|---|
| `data.load_data` | CSV file path | JSON rows | Checks the file, columns and rows, then loads the data |
| `data.clean_data` | JSON rows | Clean JSON and cleaning log | Fixes text, removes invalid and duplicate rows, fills missing pit times with the median, calculates points |
| `analysis.calculate_performance` | Clean JSON | Performance JSON | Points, wins, podiums, DNFs, averages, category and team totals |
| `analysis.detect_pit_outliers` | Clean JSON, multiplier | Outlier JSON | Finds unusual pit stops with the IQR method, using recorded times only |
| `report.performance_report` | Performance JSON | Markdown report | Writes the performance report |
| `report.pit_report` | Outlier JSON | Markdown report | Writes the pit stop report |

Each function is marked with the `@kernel_function` decorator.

**Performance category** (average points per race): 15 or more is *Front runner*, 10 to below 15 is *Midfield*, below 10 is *Needs improvement*.

## 6. Function Chain Architecture

```mermaid
flowchart TD
    A[CSV file] --> B[data.load_data]
    B -->|JSON rows| C[data.clean_data]
    C -->|clean JSON| D[analysis.calculate_performance]
    C -->|clean JSON| F[analysis.detect_pit_outliers]
    D -->|performance JSON| E[report.performance_report]
    F -->|outlier JSON| G[report.pit_report]
    E --> H[Performance report]
    G --> I[Pit stop report]
```

- **Performance chain:** Load → Clean → Calculate → Report
- **Pit stop chain:** Load → Clean → Detect outliers → Report

The two chains reuse the same load and clean functions.

## 7. Service Wrapper Functionality
`service_wrapper.py` contains the `RaceAnalysisService` class.

- Creates the `Kernel` and registers the three plugins with `add_plugin`.
- `list_functions()` shows all registered functions.
- `run_function()` runs one function through `kernel.invoke` with `KernelArguments`.
- `run_chain()` runs the steps in order and passes each output to the next step.
- Saves every intermediate and final result in `outputs/`.
- Stops the chain at the first failed step and reports the step number and reason.

## 8. Sample Inputs and Outputs

**Input**
```python
service = RaceAnalysisService()
outcome = await service.run_chain("performance", "data/race_data.csv")
```

**Intermediate output (cleaning log)**
```json
{"rows_received": 53, "invalid_rows_removed": 3, "duplicate_rows_removed": 2,
 "pit_times_filled": 6, "rows_after_cleaning": 48}
```

**Final output (part of the performance report)**

| driver | team | points | wins | category |
|---|---|---|---|---|
| Arjun Mehta | Falcon Racing | 169 | 4 | Front runner |
| Kenji Sato | Apex Motorsport | 146 | 2 | Front runner |
| Marco Rossi | Apex Motorsport | 130 | 1 | Front runner |
| Daniel Weber | Velocity GP | 88 | 1 | Midfield |
| Leo Martin | Falcon Racing | 71 | 0 | Needs improvement |
| Lucas Silva | Velocity GP | 58 | 0 | Needs improvement |

**Pit stop chain:** normal range 1.938 to 3.438 s. Outliers: Daniel Weber, Japan (9.8 s) and Marco Rossi, Singapore (8.4 s). Fastest pit crew on average: Falcon Racing.

Full results are in the `outputs/` folder.

## 9. Testing Results and Learning Outcomes

| Test | Result | Message |
|---|---|---|
| Main dataset, both chains | Passed | Reports created |
| First 3 races dataset | Passed | Report created |
| Manual execution vs chain | Passed | Both reports are identical |
| Multiplier 1.5 / 20 | Passed | 2 outliers / 0 outliers |
| File does not exist | Stopped at step 1 | File not found |
| Wrong file type | Stopped at step 1 | Only CSV files are supported |
| Missing column | Stopped at step 1 | Missing columns: finish |
| Empty file | Stopped at step 1 | The file has no data rows |
| Only invalid rows | Stopped at step 2 | No valid rows left after cleaning |
| Negative multiplier | Stopped at step 3 | Multiplier must be greater than 0 |
| Text as multiplier | Stopped at step 3 | Could not convert string to float |
| Unknown chain name | Not started | Unknown chain |

**Manual vs automated:** manual execution needs four calls and passing each output by hand. The chain needs one call and saves every step.

**Limitations:** the dataset is small, chains have no branching, data is passed as JSON text, and missing pit times are filled with one overall median.

**Learning outcomes:**
- Setting up a Semantic Kernel instance and registering native plugins.
- Writing small functions that can be reused in more than one chain.
- Understanding data flow between functions.
- Handling errors inside an automated workflow.

## Project Structure
```
Lab04-SemanticKernel-FunctionChains/
├── Lab04_SemanticKernel.ipynb
├── main.py
├── service_wrapper.py
├── plugins/
├── requirements.txt
├── README.md
├── reflection.md
├── .gitignore
├── data/
├── outputs/
└── screenshots/
```
