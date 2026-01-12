"""
Executor Agent for Agent-Based AI Systems.

This agent is responsible for "Execution". It takes a structured plan (list of steps)
and executes them one by one, reporting success or failure.
"""

import sys
import os
import json

# Adjust path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from tools.search_tool import SearchTool
from tools.file_tool import FileTool
from tools.calculator_tool import CalculatorTool

class ExecutorAgent:
    """
    Executes a predefined plan.
    """
    
    def __init__(self):
        self.tools = {
            "search": SearchTool(),
            "file_tool": FileTool(),
            "calculator": CalculatorTool()
        }
        
    def execute_plan(self, plan: list):
        """
        Execute the plan step-by-step.

        Args:
            plan (list): List of steps.
        """
        print("--- Executor Starting ---")
        for i, step in enumerate(plan):
            print(f"Executing Step {i+1}: {step.get('step_name', 'Unknown')}")
            
            tool_name = step.get('tool')
            instruction = step.get('instruction')
            
            result = "Skipped"
            
            if tool_name in self.tools:
                tool = self.tools[tool_name]
                try:
                    # Simple dispatch logic
                    if tool_name == "search":
                        result = tool.search(instruction)
                    elif tool_name == "calculator":
                        result = tool.calculate(instruction)
                    elif tool_name == "file_tool":
                        # Simplistic heuristic for demo
                        result = tool.write_file("summary.txt", instruction) # Assuming instruction contains content to write for this specific mock plan
                    
                    print(f"Result: {result[:50]}...") # Truncate log
                except Exception as e:
                    print(f"Error executing step: {e}")
            else:
                print(f"Tool {tool_name} not available.")
            
            print("-" * 20)

if __name__ == "__main__":
    # Mock plan for testing
    mock_plan = [
        {"step_name": "Research", "tool": "search", "instruction": "Agent Based AI"},
        {"step_name": "Save", "tool": "file_tool", "instruction": "Summary of AI..."}
    ]
    
    executor = ExecutorAgent()
    executor.execute_plan(mock_plan)
