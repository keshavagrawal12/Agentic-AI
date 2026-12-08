# Testing Results

**Name:** Keshav Agrawal | **Registration Number:** 24215213
**Model used:** Groq, llama-3.3-70b-versatile (change if you used another)
**Run date:** ____________

Fill this file after running the notebook with the real model. Use the logs in `logs/` and the table in `outputs/test_results.csv`. Write only what you actually saw.

## Summary table

| Test | Scenario | Messages | Agents in order | Stop reason | Approved? |
|---|---|---|---|---|---|
| 1 | Simple task | | | | |
| 2 | Complex task | | | | |
| 3 | Feedback and refinement | | | | |
| 4a | Empty input | 0 | none | input rejected | No |
| 4b | Data not available | | | | |
| 5 | Forced termination (3 messages) | | | | |

## Observations per test

**Test 1: Simple task**
- Did each agent stay in its role?
- Were the numbers correct when compared with the data?
- Final response (one line):

**Test 2: Complex task**
- Did the answer use team points, pit stops and retirements?
- Anything the agents got wrong or invented?
- Final response (one line):

**Test 3: Feedback and refinement**
- What did the ChiefReviewer ask to be fixed?
- Did the DataAnalyst fix it in the second round?
- Final response (one line):

**Test 4: Invalid or incomplete input**
- 4a: What message did the code show?
- 4b: Did the agents say the drivers are missing, or did they invent numbers?

**Test 5: Termination and final response**
- After how many messages did the chat stop and why?
- What did the final response look like when the reviewer never approved?

## Overall evaluation of agent communication
- Which agent added the most value?
- Did the reviewer catch any mistake?
- Problems seen (rate limit, wrong numbers, chat not stopping, etc.):
