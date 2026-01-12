# Planning vs. ReAct

This document compares two dominant paradigms in Agentic AI: **ReAct (Reasoning + Acting)** and **Plan-and-Execute**.

## ReAct (Reasoning + Acting)

In the ReAct pattern, the agent "thinks" and "acts" in an interleaved manner. It decides the next step only after seeing the result of the previous step.

*   **Pros**: Highly dynamic; handles unexpected errors well.
*   **Cons**: Can get stuck in loops; short-sighted (greedy approach).
*   **Use Case**: Interactive tasks, debugging, exploration.
*   **Implementation**: `agents/single_agent.py`

### Example Flow
1.  Thought: I need to check the weather.
2.  Action: WeatherTool(London)
3.  Observation: Raining.
4.  Thought: Since it's raining, I should look for indoor activities.
5.  ...

## Plan-and-Execute

In this pattern, the agent first creates a complete plan of all steps required to solve the problem, then executes them (often blindly or with a separate executor).

*   **Pros**: Global optimization; clear roadmap; reliable for well-defined tasks.
*   **Cons**: Fragile if a step fails; rigid.
*   **Use Case**: Batch processing, complex multi-step workflows.
*   **Implementation**: `agents/planner_agent.py` + `agents/executor_agent.py`

### Example Flow
**Phase 1: Planning**
1.  Check Weather in London.
2.  Find indoor activities in London.
3.  Book tickets.

**Phase 2: Execution**
1.  Execute Step 1 -> Done.
2.  Execute Step 2 -> Done.
3.  Execute Step 3 -> Done.

## Hybrid Approach

Modern systems often combine both: Create a Global Plan, but use ReAct to execute each step (Replanning). See `planning/replanning_example.py` for a demo of dynamic adjustment.
