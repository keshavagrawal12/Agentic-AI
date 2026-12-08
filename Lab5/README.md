# Race Strategy Team: AutoGen Multi-Agent System with Group Chat

Lab 5: Building an AutoGen Multi-Agent System with Group Chat Collaboration (Agentic AI)

- **Name:** Keshav Agrawal
- **Registration Number:** 24215213

## 1. Problem Statement and Application
A racing team has a lot of race data but little time to turn it into decisions. This project builds a **Race Strategy Team** of three AI agents that talk to each other in a group chat. They read the season data, suggest strategy, check each other's work and produce one final report.

Each agent has its own role, so the work is split the same way a real team would split it.

## 2. Multi-Agent Architecture

![Architecture diagram](architecture_diagram.png)

**How one request flows**
1. The user's question is checked by `validate_request` (empty, too short or too long input is rejected).
2. The question and a short summary of the season data are given to the group chat.
3. **DataAnalyst** reports the key facts. **RaceStrategist** turns them into 3 recommendations. **ChiefReviewer** checks everything.
4. If the reviewer finds a problem, it writes `REVISE:` and the chat goes back to the DataAnalyst (feedback loop).
5. When the reviewer is happy, it writes the final report and the word `APPROVED`. The chat stops.
6. The conversation is saved in `logs/` and the summary table in `outputs/`.

## 3. Agents, Personas and System Instructions
Full text is also saved in `agent_personas.md`.

## DataAnalyst (Data Analyst)
**Responsibility:** Reads the season data and reports the key facts.

```text
You are the Data Analyst of a racing team.
Use ONLY the season data given in the task. Never invent numbers.
Your job: 1) state 3 or 4 key facts with numbers, 2) point out one weakness in the data.
Do not give strategy advice. Keep your reply under 120 words.
If the question needs a driver, team or race that is not in the data, say so clearly.
```

## RaceStrategist (Race Strategist)
**Responsibility:** Turns the analyst's facts into practical recommendations.

```text
You are the Race Strategist of a racing team.
Read the Data Analyst's facts and give exactly 3 practical recommendations
(for example pit stops, grid position, risk of retirements, team orders).
Use only the facts already given. Keep your reply under 120 words.
If the analyst says the data is missing, say what data is needed. Do not guess.
```

## ChiefReviewer (Chief Reviewer)
**Responsibility:** Checks the work, asks for corrections, and writes the final report.

```text
You are the Chief Reviewer of a racing team.
Check that the analyst's numbers match the data and that every recommendation is supported.
If something is wrong or missing, reply starting with the word REVISE: and list at most 3 fixes.
Never write the word APPROVED in a REVISE reply.
If everything is good, write the FINAL REPORT with three headings:
Key Facts, Recommendations, Final Answer (under 150 words in total).
Then on a new last line write exactly: APPROVED
If the question cannot be answered from the data, say so politely in the final report and still end with APPROVED.
```

## 4. Implementation Tasks Checklist

| Required task | Where it is done |
|---|---|
| Install and configure AutoGen | Notebook section 1 and `requirements.txt` |
| Configure a free LLM service | Section 3: Groq free tier (or local Ollama) |
| At least three agents with distinct roles | Section 5: DataAnalyst, RaceStrategist, ChiefReviewer |
| Personas and system instructions | Section 5 and `agent_personas.md` |
| Group chat mechanism | Section 6: `RoundRobinGroupChat` |
| Collaborative task execution and message exchange | Section 7: `run_conversation` |
| Termination conditions and message limit | Section 6: `APPROVED` or `MaxMessageTermination` |
| Consolidated final response | `final_response()` takes the reviewer's approved report |
| Basic error handling | `validate_request`, retry on errors, friendly messages |
| Observe and evaluate agent communication | Logs in `logs/`, table in section 13, observations in `testing_results.md` |

## 5. Installation, Configuration and Execution

**Requirements:** Python 3.10 or above, or Google Colab.

**Step 1: Get a free Groq API key.** Sign in at https://console.groq.com/keys and create a key.

**Step 2: Store the key safely (never put it in the code or on GitHub).**
- *Google Colab:* click the key icon on the left, add a secret named `GROQ_API_KEY`, and turn on notebook access.
- *Laptop:* set an environment variable, or just type the key when the notebook asks for it.
  - Windows (PowerShell): `$env:GROQ_API_KEY="your_key"`
  - Mac/Linux: `export GROQ_API_KEY="your_key"`

**Step 3: Install and run.**
```bash
git clone https://github.com/<your-username>/<your-agentic-ai-repo>.git
cd <your-agentic-ai-repo>/Lab05-AutoGen-MultiAgent
pip install -r requirements.txt
jupyter notebook Lab05_AutoGen_MultiAgent.ipynb
```
Run the cells from top to bottom. Logs and results are saved automatically.

**Using a local model instead:** install Ollama from https://ollama.com/, run `ollama pull llama3.1`, and change `PROVIDER = "groq"` to `PROVIDER = "ollama"` in section 3.

**Regenerate the diagram:** `python create_diagram.py`

**Note:** the notebook has an `OFFLINE_DEMO` switch that uses pre-written replies. It is only a setup check. It is off by default and must not be used for submission logs.

## 6. Group Chat Conversation Logs
Every test saves its full conversation in `logs/` (for example `logs/test1_simple.txt`). The file lists the model used, the request, every message with the agent name, the stop reason and the final response. `logs/all_conversations.json` has all tests together.

## 7. Testing Results
Five scenarios were tested. The notebook runs them in order and saves a summary to `outputs/test_results.csv`.

| Test | Scenario | Request used | What should happen |
|---|---|---|---|
| 1 | Simple task | Who is the most consistent driver this season, and why? | Each agent speaks once. The reviewer approves in round 1 |
| 2 | Complex task | Plan for Falcon Racing to beat Apex Motorsport in the next 3 races | Longer, data based answer using team points, pit stops and retirements |
| 3 | Feedback and refinement | Most positions gained from the grid. Reviewer must ask for one improvement first | Reviewer writes REVISE. The agents run a second round. Then APPROVED |
| 4a | Invalid input: empty | Empty text | Code rejects it. No API call is made |
| 4b | Invalid input: data not available | Compare Hamilton and Verstappen | Agents say these drivers are not in the data and invent no numbers |
| 5 | Termination and final response | Maximum 3 messages only | Chat stops by the limit. The code still produces a final response and marks it as not approved |

The observed results, message counts and observations for each test are written in **`testing_results.md`** after running with the real model.

## 8. Reflection
The answers to the reflective questions are in `reflection.md`.

## 9. Limitations
- The dataset is small and made up for this lab.
- The agents have no tools. They read a text summary of the data and cannot run code.
- Free-tier models can make mistakes, so the reviewer agent and a human must check the answers.
- Round robin order is fixed, so an agent cannot be skipped.

## Project Structure
```
Lab05-AutoGen-MultiAgent/
├── Lab05_AutoGen_MultiAgent.ipynb
├── README.md
├── requirements.txt
├── architecture_diagram.png
├── create_diagram.py
├── agent_personas.md
├── testing_results.md
├── reflection.md
├── viva_notes.md
├── .gitignore
├── data/race_results.csv
├── logs/
├── outputs/
└── screenshots/
```
