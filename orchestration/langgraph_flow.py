"""
LangGraph Flow Pattern.

This script demonstrates a state-based workflow where the application state 
moves between nodes (Agent, Tool) based on logic, simulating LangGraph.
"""

import sys
import os

# Adjust path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from orchestration.framework_simulator import StateGraph
from agents.mock_llm import MockLLM

# 1. Define State
# The state is a dictionary that tracks the key information in the flow.
initial_state = {
    "input": "",
    "agent_thought": "",
    "tool_output": "",
    "final_answer": ""
}

# 2. Define Nodes
def agent_node(state):
    print("--- Node: Agent ---")
    question = state["input"]
    llm = MockLLM()
    # Simple prompt
    response = llm.generate(f"User Question: {question}")
    return {"agent_thought": response}

def tool_node(state):
    print("--- Node: Tool ---")
    # Simulate tool usage based on thought
    thought = state["agent_thought"]
    if "search" in thought.lower():
         return {"tool_output": "Search Results: Agents are autonomous systems."}
    return {"tool_output": "No tool needed."}

def end_node(state):
    print("--- Node: End ---")
    return {"final_answer": f"Processed: {state['agent_thought']} with context {state.get('tool_output', '')}"}

# 3. Define Logic
def should_continue(state):
    # If the agent wants to use a tool (keyword "Action"), go to tool node
    if "Action:" in state["agent_thought"]:
        return "continue"
    return "end"

# 4. Build Graph
workflow = StateGraph(initial_state)

workflow.add_node("agent", agent_node)
workflow.add_node("tool", tool_node)
workflow.add_node("ender", end_node)

workflow.set_entry_point("agent")

# Conditional Edge
workflow.add_conditional_edges(
    "agent",
    should_continue,
    {
        "continue": "tool",
        "end": "ender"
    }
)

# Normal Edge
workflow.add_edge("tool", "ender")
workflow.add_edge("ender", "END")

if __name__ == "__main__":
    app = workflow.compile()
    
    inputs = {"input": "I need to search for agent based ai."}
    print("Starting LangGraph Flow...\n")
    final_state = app.invoke(inputs)
    
    print("\n--- Final Graph State ---")
    print(final_state)
