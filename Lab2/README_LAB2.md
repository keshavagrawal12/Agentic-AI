# Lab 2: OpenAI-style API Integration with Python (Chat Completions)

**Assistant:** PitWall Guide, the same motorsport persona as Lab 1.
**Platform:** NVIDIA API through the `openai` Python package, run in Google Colab or Jupyter.

## Objectives
- Build an AI assistant in Python using the chat-completions API.
- Keep the API key out of the code (Colab Secrets or environment variable).
- Implement single-turn and multi-turn conversations with conversational memory.
- Add basic exception handling and test with different queries.

## Files
| File | Purpose |
|---|---|
| `Lab2_OpenAI_API_Chat_Completions_PitWall.ipynb` | Main notebook |
| `test_results.md` | Test queries, real outputs, observations |
| `requirements.txt` | Python packages |
| `.env.example` | Shows the variable name only, with no real key |
| `screenshots/` | Screenshots of the notebook outputs |

## Implementation steps
1. `load_api_key()` reads `NVIDIA_API_KEY` from Colab Secrets, then the environment, then a hidden prompt.
2. `pick_working_model()` finds a chat model that answers, since NVIDIA retires models over time.
3. `ask_once()` makes a single-turn call: system prompt plus one question, with no memory.
4. `PitWallChat` is the multi-turn assistant. It keeps a `history` list and sends it with every call, so the model can see earlier messages. `_trim()` keeps only the last 6 exchanges to control cost.
5. Each call is wrapped in `try/except` for `AuthenticationError`, `RateLimitError`, `APIConnectionError`, `APIStatusError` and general errors. On failure the unanswered question is removed from memory.
6. Tests: a memory demo (WRC average speed with follow-up questions), the same follow-up with no memory, and seven different queries. A wrong key is then used on purpose to test error handling.

## Execution procedure
1. Get an NVIDIA API key from build.nvidia.com.
2. In Colab: click the key icon, add a secret named `NVIDIA_API_KEY`, and turn on notebook access.
   Locally: `pip install -r requirements.txt`, then set the `NVIDIA_API_KEY` environment variable.
3. Run all cells in order. Do not rerun the connection cell halfway through, because it picks the model again.
4. Save screenshots into `screenshots/` and write the real outputs and observations in `test_results.md`.
5. Check that no real key is saved in the notebook. The `nvapi-wrong-key-for-testing` text is a fake key used for the error test.

## Learning outcomes
- The API is stateless. Memory means resending the conversation, and trimming controls cost and length.
- Specific exception handling gives clear messages and keeps the program running.
- Credentials belong in Secrets or environment variables, never in code or on GitHub.
- A fixed model name can break when a model is retired, so the code checks for a working one.
