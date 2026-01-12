"""
Plan Execution Trace.

This script demonstrates the full pipeline: Planning -> Execution.
It logs the execution trace to a JSON file for analysis.
"""

import sys
import os
import json
import time

# Adjust path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from agents.planner_agent import PlannerAgent
from agents.executor_agent import ExecutorAgent

def main():
    task = "Find information about 'LangGraph' and save it to a file."
    
    # 1. Plan
    planner = PlannerAgent()
    plan = planner.create_plan(task)
    
    # 2. Execute
    executor = ExecutorAgent()
    
    logs = []
    
    print(f"Executing Task: {task}")
    
    # We manually iterate here to capture logs instead of using executor.execute_plan directly
    # or we modify Executor to return logs. For this script, we'll wrap the logic.
    
    for i, step in enumerate(plan):
        step_log = {
            "step_id": i + 1,
            "timestamp": time.time(),
            "plan_step": step,
            "status": "pending"
        }
        
        try:
            print(f"Running Step {i+1}: {step['step_name']}")
            # Execute logic (simplified replication of ExecutorAgent logic for tracing access)
            tool_name = step.get('tool')
            instruction = step.get('instruction')
            
            observation = "Success" # Mock
            if tool_name in executor.tools:
                 tool = executor.tools[tool_name]
                 if tool_name == "search":
                     observation = tool.search(instruction)
                 elif tool_name == "file_tool":
                     observation = tool.write_file("langgraph_info.txt", instruction)
            
            step_log["status"] = "success"
            step_log["observation"] = observation
            
        except Exception as e:
            step_log["status"] = "failed"
            step_log["error"] = str(e)
            
        logs.append(step_log)
        
    # 3. Save Trace
    os.makedirs("evaluation", exist_ok=True)
    with open("evaluation/agent_trace_logs.json", "w", encoding="utf-8") as f:
        json.dump(logs, f, indent=2)
        
    print(f"Trace saved to evaluation/agent_trace_logs.json")

if __name__ == "__main__":
    main()
