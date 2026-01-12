"""
AutoGen Chat Pattern.

This script demonstrates a conversational pattern between agents (Communicational Intelligence),
simulating AutoGen. Agents communicate via message passing to solve tasks.
"""

import sys
import os

# Adjust path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from orchestration.framework_simulator import UserProxyAgent, AssistantAgent

# 1. Create Agents
user_proxy = UserProxyAgent(
    name="User_Proxy",
    code_execution_config=True
)

assistant = AssistantAgent(
    name="Assistant_Agent",
    llm_config={"model": "gpt-4-mock"}
)

# 2. Initiate Chat
if __name__ == "__main__":
    print("--- Starting AutoGen Chat ---")
    task_msg = "Plot a chart of NVDA stock price change YTD."
    
    # In a real AutoGen flow, this would trigger a loop of code generation and execution.
    # Here, we demonstrate the initiation handshake.
    
    response = user_proxy.initiate_chat(
        assistant,
        message=task_msg
    )
    
    print("--- Chat Finished ---")
