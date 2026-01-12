"""
Mock LLM for Agent-Based AI Systems.

This module helps simulate LLM responses to ensure the repository is runnable 
without an OpenAI API key. It provides deterministic or context-aware responses 
based on prompts.
"""

import time
import re

class MockLLM:
    """
    A simulated Large Language Model.
    
    It uses simple keyword matching and rule-based logic to generate responses,
    mimicking how a real LLM would reply to agent prompts (e.g., ReAct pattern).
    """

    def __init__(self, model_name: str = "gpt-4-mock"):
        self.model_name = model_name

    def generate(self, prompt: str, stop: list = None) -> str:
        """
        Generate a text response based on the prompt.

        Args:
            prompt (str): The input prompt.
            stop (list, optional): Stop sequences.

        Returns:
            str: The generated text.
        """
        # Simulate latency
        time.sleep(0.5)
        
        prompt_lower = prompt.lower()
        
        # --- Single Agent / ReAct Logic Simulation ---
        if "answer the following questions as best you can" in prompt_lower:
            # Check for calculator tool request
            if "calculator" in prompt_lower and "tool" in prompt_lower:
                # Detect what math to do (simple heuristic)
                if "2 + 2" in prompt:
                    return 'Thought: I need to calculate 2 + 2.\nAction: calculator\nAction Input: 2 + 2\n'
                if "sqrt(16)" in prompt:
                    return 'Thought: I need to calculate the square root of 16.\nAction: calculator\nAction Input: sqrt(16)\n'
            
            # Check for search tool request
            if "search" in prompt_lower:
                if "agent based ai" in prompt_lower:
                    return 'Thought: I need to search for "Agent Based AI" to answer the question.\nAction: search\nAction Input: Agent Based AI\n'

            # If an observation is present, we might be reaching the final answer
            if "observation:" in prompt_lower:
                 if "4" in prompt_lower and "2 + 2" in prompt: # rudimentary check
                     return 'Thought: I have the result.\nFinal Answer: The result of 2 + 2 is 4.'
                 if "mock database" in prompt_lower or "wikipedia" in prompt_lower:
                     return 'Thought: I have found information about agents.\nFinal Answer: Agent-Based AI involves systems that can perception, reason, and act.'
        
        # --- Planner Logic Simulation ---
        if "steps to complete the task" in prompt_lower:
             if "research" in prompt_lower or "plan" in prompt_lower:
                 return """
1. step_name: Research
   tool: search
   instruction: Search for definitions of Agent-Based AI.
2. step_name: Summarize
   tool: file_tool
   instruction: Write the summary to a file.
"""
        
        # Default fallback
        return "Thought: I am unsure what to do. \nFinal Answer: I cannot answer this without better tools."

if __name__ == "__main__":
    llm = MockLLM()
    print(llm.generate("Answer the following questions as best you can. Question: What is 2 + 2?"))
