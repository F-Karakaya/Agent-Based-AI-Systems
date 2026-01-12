"""
Planner Agent for Agent-Based AI Systems.

This agent is responsible for "Planning". It takes a high-level goal and 
modifies it into a sequence of steps (Task Decomposition).
"""

import sys
import os
import json

# Adjust path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from agents.mock_llm import MockLLM

class PlannerAgent:
    """
    An agent capable of breaking down a complex task into a plan.
    """
    
    def __init__(self):
        self.llm = MockLLM()
        
    def create_plan(self, task: str) -> list:
        """
        Generate a plan for the given task.

        Args:
            task (str): High-level task description.

        Returns:
            list: A list of dictionaries representing steps.
        """
        prompt = f"""
        You are a Planner Agent.
        Goal: Create a step-by-step plan for the following task.
        Task: {task}
        format:
        1. step_name: ...
           tool: ...
           instruction: ...
        """
        
        response = self.llm.generate(prompt)
        return self._parse_plan(response)

    def _parse_plan(self, response: str) -> list:
        """
        Parse the text response into a structured list.
        """
        steps = []
        lines = response.strip().split('\n')
        current_step = {}
        
        for line in lines:
            line = line.strip()
            if line.startswith("1.") or line.startswith("2.") or line.startswith("3."):
                if current_step:
                    steps.append(current_step)
                current_step = {}
                # simplistic parsing
                parts = line.split(":", 1)
                if len(parts) > 1:
                     current_step["step_name"] = parts[1].strip()
            elif line.startswith("tool:"):
                current_step["tool"] = line.split(":")[1].strip()
            elif line.startswith("instruction:"):
                 current_step["instruction"] = line.split(":")[1].strip()
                 
        if current_step:
            steps.append(current_step)
            
        return steps

if __name__ == "__main__":
    planner = PlannerAgent()
    plan = planner.create_plan("Research Agent Based AI and save a summary.")
    print(json.dumps(plan, indent=2))
