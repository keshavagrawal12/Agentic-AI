# Reflective Learning Answers

**Name:** Keshav Agrawal | **Registration Number:** 24215213

## 1. Why did you choose this application?
I like motorsport, and a race team really does work as a group: an analyst, a strategist and a team boss who checks the plan. This made it easy to give each agent a clear role.

## 2. What is a multi-agent system, and why use one instead of a single prompt?
It is a set of AI agents where each one has its own role and instructions, and they talk to each other to solve one task. A single prompt tries to do everything at once. With separate agents, one agent only collects facts, one only gives advice, and one only checks. The checking agent can catch mistakes that the first answer contains.

## 3. How does the group chat work in your project?
I used `RoundRobinGroupChat`. The agents take turns in a fixed order: DataAnalyst, RaceStrategist, ChiefReviewer. Every agent can see all earlier messages, so the strategist builds on the analyst's facts and the reviewer checks both.

## 4. How did you decide when the conversation should stop?
Two conditions are combined. The first is the ChiefReviewer writing the word `APPROVED`. The second is a maximum number of messages. The second one is a safety limit so the agents cannot keep talking and use up the free API quota.

## 5. How does feedback and refinement happen?
If the reviewer finds a problem, it starts its message with `REVISE:` and lists fixes. Because of the round robin order, the DataAnalyst speaks next and fixes the facts, then the strategist and reviewer go again. Test 3 shows this.

## 6. How did you reduce wrong or invented answers?
The agents are told to use only the data in the task and never to invent numbers. If the data is missing, they must say so. Test 4b checks this with drivers who are not in the dataset. The reviewer also checks the numbers.

## 7. What challenges did you face and how did you solve them?
- **Using Groq with AutoGen:** AutoGen does not know the details of non-OpenAI models, so I had to pass `model_info` to the client and set a different `base_url`.
- **Stopping the chat:** At first the word APPROVED could appear in any message. I limited the check to messages from the ChiefReviewer only.
- **Free tier limits:** The free API can refuse requests when used too fast. I added a retry with a wait and a message limit.
- **Keeping the API key safe:** I read the key from Colab Secrets, an environment variable or a typed prompt, so it is never in the code.

## 8. What are the limitations of your system?
The data is small and made up. The agents cannot run code, only read a text summary. The model can still make mistakes, so a person must check the final report.

## 9. How would you improve it?
Give the DataAnalyst a tool that runs Pandas code on the real file. Use a larger real dataset. Add a fourth agent for weather or tyre strategy. Use a selector-based group chat so the next speaker is chosen by need rather than by fixed order.
