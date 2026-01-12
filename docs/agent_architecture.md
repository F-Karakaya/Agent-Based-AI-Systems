# Agent Architecture

This document outlines the high-level architecture of the agents implemented in this repository.

## Component Overview

An AI Agent is composed of four main components:
1.  **Profile (Role/Goal)**: Defines the agent's purpose.
2.  **Memory**: Stores context (Short-term) and knowledge (Long-term).
3.  **Planning**: Decomposes goals into actions.
4.  **Tools**: Interfaces to interacts with the external world.

### Diagram

```mermaid
graph TD
    User[User Input] -->|Task| Agent
    subgraph Agent Loop
        Think[Reasoning/Planning]
        Mem[Memory]
        Tools[Tool Execution]
        act[Action]
        
        Think <--> Mem
        Think --> act
        act --> Tools
        Tools -->|Observation| Think
    end
    Think -->|Final Answer| Result
```

## Data Flow

1.  **Perception**: The agent receives a task from the user.
2.  **Context Construction**: The agent queries its `ShortTermMemory` and `LongTermMemory` to build a prompt context.
3.  **Reasoning (LLM)**: The LLM processes the context and decides on the next step (Thought) and Action.
4.  **Execution**: The `Executor` invokes the selected Tool (e.g., `CalculatorTool`, `SearchTool`).
5.  **Observation**: The Tool returns an output, which is fed back into memory.
6.  **Loop**: Steps 3-5 repeat until the goal is met.

## Implementation Details

-   **SingleAgent**: Implements a standard ReAct loop.
-   **PlannerAgent**: Focuses purely on step 2 & 3 to produce a static plan.
-   **ExecutorAgent**: Focuses on Step 4 & 5 to carry out a plan.
