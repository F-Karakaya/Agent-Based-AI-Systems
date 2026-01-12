"""
Short-Term Memory for Agent-Based AI Systems.

This module implements a short-term memory buffer, often used to store the 
conversation history or immediate context (observations, thoughts) of an agent.
It simulates the "Context Window" of an LLM.
"""

from typing import List, Dict, Any
import json

class ShortTermMemory:
    """
    A sliding window or token-limited memory buffer.
    
    In a real system, this would manage token counts to fit within the LLM's context window.
    Here, we implement a message-count based buffer for simplicity and clarity.
    """

    def __init__(self, max_messages: int = 10):
        """
        Initialize the short-term memory.

        Args:
            max_messages (int): The maximum number of messages to retain.
        """
        self.messages: List[Dict[str, Any]] = []
        self.max_messages = max_messages

    def add_message(self, role: str, content: str, metadata: Dict[str, Any] = None):
        """
        Add a message to memory.

        Args:
            role (str): The role of the message sender (e.g., 'user', 'assistant', 'system').
            content (str): The content of the message.
            metadata (dict, optional): Additional metadata (e.g., timestamp, token_count).
        """
        message = {
            "role": role,
            "content": content,
            "metadata": metadata or {}
        }
        self.messages.append(message)
        self._enforce_limit()

    def _enforce_limit(self):
        """Ensure memory does not exceed the maximum message count."""
        if len(self.messages) > self.max_messages:
            # Remove the oldest message (FIFO), usually preserving system prompt is better
            # but for this simple deque-like structure, we just pop(0).
            # In a production system, we might summarize the removed messages.
            self.messages.pop(0)

    def get_context(self) -> List[Dict[str, Any]]:
        """
        Retrieve the current context.

        Returns:
            list: The list of messages in memory.
        """
        return self.messages

    def clear(self):
        """Clear the memory."""
        self.messages = []

    def to_string(self) -> str:
        """
        Convert memory to a formatted string for LLM prompting.

        Returns:
            str: Formatted conversation history.
        """
        formatted = ""
        for msg in self.messages:
            formatted += f"{msg['role'].upper()}: {msg['content']}\n"
        return formatted

if __name__ == "__main__":
    # verification
    stm = ShortTermMemory(max_messages=3)
    stm.add_message("system", "You are a helpful assistant.")
    stm.add_message("user", "Hello")
    stm.add_message("assistant", "Hi there!")
    stm.add_message("user", "What is the weather?") # strict FIFO will remove "system" in this simple impl
    
    print(stm.to_string())
