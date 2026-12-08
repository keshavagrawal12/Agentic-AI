# Viva Notes (short, spoken style)

## One-minute explanation
"My project is a Race Strategy Team made of three AutoGen agents. The DataAnalyst reads the season data and states facts. The RaceStrategist turns those facts into three recommendations. The ChiefReviewer checks both. If something is wrong it writes REVISE and the chat goes back to the analyst. When it is happy it writes the final report and the word APPROVED, and the chat stops. I use Groq's free API, and the chat also has a maximum message limit so it cannot run forever."

## Walkthrough of the notebook
1. **Install and imports:** `AssistantAgent` is one agent. `RoundRobinGroupChat` is the group chat. The two termination classes decide when to stop.
2. **Model config:** Groq is OpenAI compatible, so I use `OpenAIChatCompletionClient` with Groq's `base_url`. `model_info` is needed because the model is not from OpenAI. The key comes from Colab Secrets, an environment variable, or a typed prompt.
3. **`season_summary`:** Pandas groups the CSV into driver points, wins, podiums, retirements and slow pit stops. This text is added to every task so the agents have real data.
4. **`PERSONAS`:** a dictionary of agent name and system message. The system message is the agent's role and rules.
5. **`build_team`:** creates one `AssistantAgent` per persona. The stop rule is `TextMentionTermination("APPROVED", sources=["ChiefReviewer"]) | MaxMessageTermination(n)`. The `|` means stop on either one.
6. **`validate_request`:** rejects empty, very short or very long input before any API call.
7. **`run_conversation`:** validates, builds a fresh team, streams messages with `run_stream`, prints and saves them, retries on errors, then builds the final response and a log file.
8. **`final_response`:** takes the last ChiefReviewer message if it contains APPROVED. If not, it returns the last message and marks it as not approved.
9. **Tests:** five scenarios. Each calls `run_conversation` with different input.

## Likely questions
- **Why round robin?** Simple and predictable. Each agent speaks in a fixed order, which is easy to explain and test.
- **How do agents share information?** In a group chat every agent sees the full message history.
- **Why two termination conditions?** APPROVED ends the chat normally. The message limit is a safety net that protects the API quota.
- **How did you handle wrong answers?** Agents may only use the given data, and the reviewer checks it. Test 4b proves they do not invent drivers.
- **Where is the feedback loop?** The reviewer's REVISE message, then round robin sends the turn back to the DataAnalyst. Test 3 shows it.
- **Why a fresh team for every test?** Agents remember messages, so a new team avoids carrying old chats into the next test.
- **How is the API key kept safe?** It is never in the code or on GitHub. `.gitignore` also blocks `.env` files.
- **What would you improve?** Give the analyst a code tool, use more data, and try a selector group chat.
