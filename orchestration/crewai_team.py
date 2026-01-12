"""
CrewAI Team Pattern.

This script demonstrates a role-based multi-agent team architecture (Collaborative Intelligence),
simulating CrewAI. Agents have specific roles and work together on tasks.
"""

import sys
import os

# Adjust path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from orchestration.framework_simulator import Agent, Task, Crew
from agents.mock_llm import MockLLM

# 1. Define Agents
researcher = Agent(
    role='Senior Researcher',
    goal='Uncover groundbreaking technologies in Agentic AI',
    backstory='Driven by curiosity, you explore the depths of the internet.',
    verbose=True,
    llm=MockLLM()
)

writer = Agent(
    role='Tech Content Strategist',
    goal='Craft compelling content on tech advancements',
    backstory='You are a famous tech blogger.',
    verbose=True,
    llm=MockLLM()
)

# 2. Define Tasks
task1 = Task(
    description='Analyze the latest trends in autonomous agents.',
    agent=researcher
)

task2 = Task(
    description='Write a blog post about the analysis.',
    agent=writer
)

# 3. Create Crew
tech_crew = Crew(
    agents=[researcher, writer],
    tasks=[task1, task2],
    verbose=True
)

if __name__ == "__main__":
    print("--- Starting CrewAI Team Execution ---")
    result = tech_crew.kickoff()
    print("\n########################\n## Crew Execution Result ##\n########################\n")
    print(result)
