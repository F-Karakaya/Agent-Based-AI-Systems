"""
Task Decomposition Example.

This script demonstrates how the PlannerAgent breaks down a complex user request
into atomic, executable steps (Chain of Thought / Plan-and-Solve).
"""

import sys
import os
import json

# Adjust path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from agents.planner_agent import PlannerAgent

def main():
    planner = PlannerAgent()
    
    complex_task = "Analyze the sentiment of the last 10 reviews for Product X and summarize them in a file."
    
    print(f"Original Task: {complex_task}\n")
    print("--- Decomposing Task ---")
    
    # In a real system, the PlannerAgent uses the LLM to generate the plan steps.
    # Our MockLLM is configured to handle "steps to complete the task" prompts.
    plan = planner.create_plan(complex_task)
    
    print("Generated Plan:")
    print(json.dumps(plan, indent=2))
    
    # Save the output for demonstration
    os.makedirs("outputs/demos", exist_ok=True)
    with open("outputs/demos/planning_trace.txt", "w", encoding="utf-8") as f:
        f.write(f"Task: {complex_task}\n\nPlan:\n{json.dumps(plan, indent=2)}")

if __name__ == "__main__":
    main()
