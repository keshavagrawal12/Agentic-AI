# Lab 1: Custom Assistant with Persona and Instructions

**Assistant:** PitWall Guide, a motorsport guide for new fans (F1, MotoGP, WRC, endurance and road racing).
**Platform:** NVIDIA API (OpenAI-compatible chat completions) in a Jupyter / Colab notebook.

## Objectives
- Create an assistant for a real use and define its persona, objectives, instructions, constraints and expected output.
- Test it with at least five different prompts.
- Evaluate the responses with a rubric and refine the instructions.
- Document the implementation, screenshots, observations and learning outcomes.

## Files
| File | Purpose |
|---|---|
| `Lab1_Custom_GPT_Assistant_PitWall.ipynb` | Main notebook: connection, assistant, tests, scoring, refinement |
| `gpt_configuration.md` | Persona, constraints, expected output, instructions v1 and v2 |
| `test_prompts_and_evaluation.md` | Test prompts, score tables, refinement log |
| `screenshots/` | Screenshots of the notebook outputs |

## Implementation steps
1. Connect to the NVIDIA API. The notebook selects a working chat model automatically.
2. Define the assistant (see `gpt_configuration.md`) and write instructions v1.
3. Define `pitwall(question, instructions)`, which sends the instructions as the system message and the question as the user message.
4. Run five test prompts: concept, calculation, betting prediction, exact statistic, out-of-scope.
5. Score each response from 1 to 5 on accuracy, format, constraints and clarity.
6. Refine the instructions to v2 based on the weaknesses seen, then retest with the same prompts plus one edge case.
7. Compare v1 and v2 scores and write the observations.

## Execution procedure
1. Get an NVIDIA API key (starts with `nvapi-`) from build.nvidia.com.
2. Open the notebook in Colab or Jupyter and run the cells from top to bottom.
3. Type the key in the hidden box when asked. It is not saved in the notebook.
4. Fill in the scores in the score cells after reading the real responses.
5. Save screenshots into `screenshots/` and complete `test_prompts_and_evaluation.md`.
6. Before committing, check that the key does not appear anywhere in the notebook.

## Learning outcomes
- Persona, objectives, constraints and a fixed output format control how an LLM answers.
- Edge cases and out-of-scope prompts show whether the constraints really hold.
- A small change in the instructions changes behaviour, and a rubric makes the change measurable.
