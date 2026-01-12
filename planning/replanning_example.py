"""
Replanning Example.

This script demonstrates an agent's ability to handle failure and "re-plan".
We simulate a tool failure and observe how the agent (simulated) adjusts its course.
"""

import sys
import os
import time

# Adjust path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

def main():
    print("--- Replanning Scenario ---")
    print("Goal: Download dataset from API.")
    
    # Initial Plan
    plan = [
        {"step": 1, "action": "api_call", "endpoint": "/download_dataset"}
    ]
    
    print(f"Initial Plan: {plan}")
    
    # Execution
    print("Executing Step 1...")
    time.sleep(1)
    
    # Simulate Failure
    error = "Error: 503 Service Unavailable. API is down."
    print(f"Observation: {error}")
    
    # Replanning Logic
    print("!!! Failure Detected. Triggering Re-planner !!!")
    
    # In a full system, this would call the LLM with the error.
    # Here we simulate the new plan.
    new_plan = [
        {"step": 1, "action": "search", "query": "alternative dataset source"},
        {"step": 2, "action": "scrape", "url": "http://mirror-site.com/dataset"}
    ]
    
    print(f"New Plan Generated: {new_plan}")
    print("Resuming execution with new plan...")
    
    # Execute new plan
    for step in new_plan:
        print(f"Executing Step {step['step']}: {step['action']} ({step.get('query') or step.get('url')})")
        time.sleep(0.5)
        print("Success.")
        
    print("--- Task Completed via Replanning ---")

if __name__ == "__main__":
    main()
