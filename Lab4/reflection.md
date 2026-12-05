# Learning Reflection

**Name:** Keshav Agrawal
**Registration Number:** 24215213

## 1. Why did you select this particular application?
I am interested in motorsport. Race data needs cleaning before it can be analysed, so it suits a step by step workflow.

## 2. What is the role of Semantic Kernel in your application?
Semantic Kernel holds all my functions as plugins. My code asks the kernel to run a function by its plugin name and function name. It passes in the arguments and returns the result. I did not use a language model, so the order of the steps is decided by my service wrapper.

## 3. What functions did you develop, and how are they connected?
I made six functions: load data, clean data, calculate performance, detect pit outliers, performance report and pit report. The load and clean functions are shared. After cleaning, one chain calculates performance and the other detects pit stop outliers, and each ends with its own report.

## 4. How does the service wrapper manage function execution?
It creates the kernel, registers the plugins and keeps a list of steps for each chain. It runs the steps one at a time, gives each output to the next function, saves it in the outputs folder and stops if a step fails.

## 5. How does function chaining improve data processing and automation?
One command completes the whole process. The steps always run in the same order, so there is less chance of manual mistakes. Saved intermediate files show where a problem happened. Functions can also be reused in other chains.

## 6. What challenges did you encounter, and how did you resolve them?
- **Passing data between functions:** A table had to be passed from one step to the next, so I converted it to JSON text and rebuilt it in the next function.
- **Long error messages:** Semantic Kernel wraps errors and prints long logs. The wrapper picks out the original message and hides the extra logs.
- **Messy names:** The same team written with different capital letters was treated as different teams. I removed extra spaces and used the most common spelling.

## 7. How would you extend your application to solve a more complex data science problem?
I would add a larger public dataset with lap times, create a chain for race strategy analysis such as tyre stints, add charts, and connect the wrapper to my Lab 3 FastAPI service. A local model through Ollama could also write a summary in plain language.
