# Orchestration Patterns

As tasks become too complex for a single agent, we use **Multi-Agent Orchestration**. This repository demonstrates three key patterns.

## 1. Chain (Sequential)

Agents pass their output as input to the next agent. A rigid pipeline.

*   **Concept**: Agent A -> Agent B -> Agent C
*   **Application**: Data processing pipeline (Clean -> Analyze -> Summarize).

## 2. Graph (State Machine)

Agents are nodes in a graph. Control flow is determined by edges (conditional logic). This allows loops and branching.

*   **Concept**: LangGraph.
*   **Mechanism**: A shared `State` object is passed around. Nodes update the state.
*   **Implementation**: `orchestration/langgraph_flow.py`
*   **Use Case**: Complex decision trees, customer support bots.

## 3. Swarm / Collaborative Team

Roles are assigned (e.g., Researcher, Writer), and a manager (or the agents themselves) delegates tasks.

*   **Concept**: CrewAI / AutoGen.
*   **Mechanism**: A "Crew" object manages the lifecycle. Agents can often talk to each other to clarify requirements.
*   **Implementation**: `orchestration/crewai_team.py`
*   **Use Case**: Creative projects, software development teams.

## Comparison

| Feature | Chain | Graph | Swarm |
| :--- | :--- | :--- | :--- |
| **Flexibility** | Low | High | Medium/High |
| **Complexity** | Low | High | Medium |
| **Control** | Strict | Explicit | Delegated |
