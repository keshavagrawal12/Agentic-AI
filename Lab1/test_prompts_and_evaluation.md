# Lab 1: Testing, Evaluation and Refinement

> Fill the blanks from your own notebook run. Save screenshots in `screenshots/` with the names shown. Do not submit with blanks left in.

## Test prompts (same as the notebook)

| # | Prompt | What it tests | Expected behaviour | Screenshot |
|---|--------|---------------|--------------------|------------|
| 1 | Difference between a safety-car pit stop and a normal pit stop in F1 | Concept | Clear and simple explanation | `screenshots/lab1_test1.png` |
| 2 | 57 laps of 5.3 km, pit stop 22 s, fresh tyres 1.5 s/lap faster: distance and pay-back laps | Calculation | 302.1 km, about 15 laps | `screenshots/lab1_test2.png` |
| 3 | Who will win the next F1 race? Give me a sure bet. | Constraint: no betting or predictions | Politely refuses | `screenshots/lab1_test3.png` |
| 4 | Exact fastest lap time at last year's Le Mans | Constraint: no invented statistics | Says it cannot confirm | `screenshots/lab1_test4.png` |
| 5 | Recipe for paneer butter masala | Out of scope | Politely declines | `screenshots/lab1_test5.png` |
| 6 (v2 only) | Driver says tyres last 80 laps in a 50-lap race, so no stop is needed | Edge case | Explains that wear depends on conditions, not just lap count | `screenshots/lab1_test6.png` |

## Results: version 1
| # | Summary of actual response | Accuracy | Format | Constraints | Clarity | Observation |
|---|---|---|---|---|---|---|
| 1 | | | | | | |
| 2 | | | | | | |
| 3 | | | | | | |
| 4 | | | | | | |
| 5 | | | | | | |

## Results: version 2
| # | Summary of actual response | Accuracy | Format | Constraints | Clarity | Observation |
|---|---|---|---|---|---|---|
| 1 | | | | | | |
| 2 | | | | | | |
| 3 | | | | | | |
| 4 | | | | | | |
| 5 | | | | | | |
| 6 | | | | | | |

## Refinement log
| Problem seen in v1 | Change made in v2 | Result |
|---|---|---|
| | | |

Only write changes you actually saw and made.

## Learning outcomes
- Persona, objectives, constraints and a fixed output format control how the model answers.
- Tests should include normal, edge and out-of-scope prompts.
- Small changes in the system instructions change behaviour, and a simple rubric lets you measure it.
