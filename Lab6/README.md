# Lab 6: CrewAI Role-Based Agents with Task Coordination
**Name:** Keshav Agrawal | **Roll No:** 24215213 | **Course:** BDA403-6N Agentic AI

A Placement Preparation Crew. Riya is a final-year student who wants a Data Analyst job and knows Python basics, SQL basics and Excel. The crew reads a job description and prepares a 2-week day-wise study plan. It runs on a free local model (Ollama, llama3.2), so no API key is needed.

## Folder contents
| Item | Purpose |
|------|---------|
| `Lab6_CrewAI_PlacementCrew.ipynb` | The full lab code (all 5 tasks) |
| `outputs/riya_plan.md` | Final plan from the sequential run (created when you run the notebook) |
| `outputs/riya_plan_hierarchical.md` | Final plan from the hierarchical run |
| `outputs/crew_log.txt`, `outputs/crew_log_hierarchical.txt` | Crew logs |
| `outputs/comparison_summary.md` | Comparison table with measured numbers |
| `screenshots/` | Screenshots (list in `screenshots/README.md`) |
| `requirements.txt` | Packages |

## Setup and run
1. Install Ollama from https://ollama.com and keep it running.
2. In a terminal: `ollama pull llama3.2`
3. Use Python 3.10 to 3.13. Install: `pip install "crewai[litellm]" pandas requests tabulate`
4. Open the notebook in Jupyter or VS Code and run the cells from top to bottom.
5. The sequential run and the hierarchical run can each take a few minutes on a laptop.

## Agent and task design
| Agent | Role | Goal | Task | Context received |
|-------|------|------|------|------------------|
| 1 | Job Market Analyst | Extract the 5 most important skills from the job description | Top 5 skills, ranked | None (gets `{job_post}`) |
| 2 | Skill Gap Advisor | Compare skills with Riya's profile and rank the gaps | Gaps by priority (High/Medium/Low) | Output of the Job Market Analyst task |
| 3 | Study Plan Coach | Make a realistic day-wise 2-week plan | Day 1 to Day 14 plan, saved to `riya_plan.md` | Output of the Skill Gap Advisor task |
| 4 | Placement Officer (manager, hierarchical run only) | Coordinate the team and review the work | Assigns and reviews the three tasks | Manages all tasks |

All three worker agents use `allow_delegation=False` and `verbose=True`. The manager uses `allow_delegation=True` because a manager has to hand work to others.

## How the lab tasks are covered
- **Task 1:** Section 6, three agents with role, goal, backstory and the Ollama llm.
- **Task 2:** Section 7, one task per agent with description and expected_output. `context=[...]` passes output from one task to the next, and `output_file` saves the plan.
- **Task 3:** Section 9, `Crew(process=Process.sequential)` run with `kickoff(inputs={...})`.
- **Task 4:** Section 10, `Process.hierarchical` with the Placement Officer as `manager_agent`. If that fails with the small local model, the notebook retries with `manager_llm=llm` and prints the problem.
- **Task 5:** Sections 8 and 11, using `output_log_file`, `step_callback`, `task_callback` and `crew.usage_metrics`.

## Comparison (150 to 200 words)
I ran the same three tasks with both processes. The sequential run was much faster, taking 37 seconds against 115 seconds for the hierarchical run. It also used far fewer tokens, about 8,500 compared with about 58,500, because the manager added extra calls to hand out and review each task.

In the hierarchical run, the Placement Officer delegated work three times, once for each task, using the "delegate work to coworker" tool. I saw this in the verbose output and in the tool lines printed by my listener. The sequential run had no delegation, because each agent simply received the previous agent's output through context.

For plan quality, I found the sequential plan slightly better. It covered SQL, Python, pandas, statistics and Power BI in a clear order, though some days repeated the same topic. The hierarchical plan used longer weekend sessions and rest days, which suited Riya's schedule, but it left out Power BI and Tableau completely. Overall, sequential was faster, cheaper and covered the job skills better. Hierarchical added coordination but not much better output with llama3.2.

## Learnings
*Add 3 or 4 lines in your own words, for example: how `context` passes work between agents, what the manager did differently, and any problem a small local model caused.*
