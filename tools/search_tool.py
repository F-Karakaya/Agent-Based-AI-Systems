"""
Search Tool for Agent-Based AI Systems.

This module implements a simulated search tool. In a real-world scenario, this 
could connect to Google Custom Search or Bing Search API. For this repository,
we use a reliable mock implementation to ensure reproducibility and deterministic execution.
"""

from typing import List, Dict

class SearchTool:
    """
    A tool that simulates web search or document retrieval.
    
    It maintains a consistent 'index' of mock results to ensure that agent demos
    are reproducible and do not depend on external internet connectivity or changing
    web content.
    """

    def __init__(self):
        """Initialize the SearchTool with a mock database."""
        self.mock_db = {
            "agent based ai": [
                {"title": "Agent-Based Models - Wikipedia", "snippet": "An agent-based model (ABM) is a class of computational models for simulating the actions and interactions of autonomous agents..."},
                {"title": "What is an AI Agent?", "snippet": "An AI agent is a system that can perceive its environment, reason, and take actions to achieve a specific goal."}
            ],
            "langchain": [
                {"title": "LangChain", "snippet": "LangChain is a framework for developing applications powered by language models. It enables applications that are ..."}
            ],
            "multi-agent orchestration": [
                {"title": "Multi-Agent Orchestration Patterns", "snippet": "Common patterns include hierarchical (manager-worker), sequential hand-offs, and joint collaboration (swarm)..."}
            ],
            "python": [
                {"title": "Welcome to Python.org", "snippet": "The official home of the Python Programming Language."}
            ]
        }
    
    def search(self, query: str) -> str:
        """
        Execute a search query.

        Args:
            query (str): The search query.

        Returns:
            str: A formatted string containing the top search results.
        """
        query_lower = query.lower()
        results = []
        
        # Simple keyword matching for the mock
        for key, items in self.mock_db.items():
            if key in query_lower or query_lower in key:
                results.extend(items)
        
        if not results:
             # Fallback for generic queries
             return "No specific results found in mock database. Try queries like 'agent based ai', 'langchain', or 'multi-agent orchestration'."

        formatted_results = "Search Results:\n"
        for i, res in enumerate(results[:3], 1): # Limit to top 3
            formatted_results += f"{i}. {res['title']}: {res['snippet']}\n"
            
        return formatted_results

    def get_tool_definition(self) -> dict:
        """
        Return the tool definition for agent registration.

        Returns:
            dict: JSON-schema compatible definition of the tool.
        """
        return {
            "name": "search",
            "description": "Useful for finding information about topics. Input should be a search query string.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "The search query."
                    }
                },
                "required": ["query"]
            }
        }

if __name__ == "__main__":
    # verification
    search_tool = SearchTool()
    print(search_tool.search("What is agent based ai?"))
