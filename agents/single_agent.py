"""
Single Agent Implementation for Agent-Based AI Systems.

This module implements a generic agent capable of using tools and maintaining
a short-term memory. It follows a ReAct (Reasoning + Acting) loop pattern.
"""

import sys
import os
import re

# Adjust path to import tools and memory
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from tools.calculator_tool import CalculatorTool
from tools.search_tool import SearchTool
from memory.short_term_memory import ShortTermMemory
from agents.mock_llm import MockLLM

class SingleAgent:
    """
    A unified agent class that combines an LLM, Memory, and Tools.
    """

    def __init__(self, name: str, goal: str):
        """
        Initialize the agent.

        Args:
            name (str): Name of the agent.
            goal (str): The main objective.
        """
        self.name = name
        self.goal = goal
        self.memory = ShortTermMemory()
        self.llm = MockLLM()
        
        # Register Tools
        self.tools = {
            "calculator": CalculatorTool(),
            "search": SearchTool()
        }

    def run(self, user_input: str) -> str:
        """
        Execute the agent loop.

        Args:
            user_input (str): The prompt or task from the user.

        Returns:
            str: The final answer.
        """
        # Initialize Context
        self.memory.add_message("system", f"You are {self.name}. Your goal is: {self.goal}. You have access to tools: {list(self.tools.keys())}. Use the following format:\nThought: ...\nAction: ...\nAction Input: ...\nObservation: ...")
        self.memory.add_message("user", user_input)
        
        max_steps = 5
        curr_step = 0
        
        final_answer = ""
        
        print(f"--- Agent {self.name} Started ---")
        
        while curr_step < max_steps:
            # 1. Construct Prompt from Memory
            prompt = self.memory.to_string()
            
            # 2. Get LLM Response
            response = self.llm.generate(prompt)
            print(f"Step {curr_step + 1} LLM Output:\n{response}\n")
            self.memory.add_message("assistant", response)
            
            # 3. Parse Action
            if "Final Answer:" in response:
                final_answer = response.split("Final Answer:")[1].strip()
                break
                
            action_match = re.search(r"Action:\s*(\w+)", response)
            action_input_match = re.search(r"Action Input:\s*(.+)", response)
            
            if action_match and action_input_match:
                tool_name = action_match.group(1)
                tool_input = action_input_match.group(1).strip()
                
                # 4. Execute Tool
                observation = f"Error: Tool {tool_name} not found."
                if tool_name in self.tools:
                    tool = self.tools[tool_name]
                    if tool_name == "calculator":
                        observation = tool.calculate(tool_input)
                    elif tool_name == "search":
                        observation = tool.search(tool_input)
                
                print(f"Observation: {observation}\n")
                self.memory.add_message("user", f"Observation: {observation}")
            else:
                # If no action is parsed but no Final Answer, we force a stop or ask for clarification
                # For this mock, we assume it's done if it doesn't ask for a tool
                if "Thought:" in response and not "Action:" in response:
                     break
            
            curr_step += 1
            
        return final_answer

if __name__ == "__main__":
    # Test Run
    agent = SingleAgent("ReasoningBot", "Answer questions accurately.")
    result = agent.run("What is 2 + 2?")
    print(f"Final Result: {result}")
    
    # Save trace validation
    with open("outputs/demos/single_agent_trace.txt", "w", encoding='utf-8') as f:
        f.write(f"Task: What is 2 + 2?\nResult: {result}\n")
    
