"""
API Tool for Agent-Based AI Systems.

This module simulates a general-purpose REST API client. It helps demonstrate 
how agents can interact with external services, handle structured inputs,
and process JSON outputs.
"""

import json
from typing import Dict, Any

class ApiTool:
    """
    A simulated API Client tool.
    
    It serves mock endpoints to allow agents to 'fetch' weather data, 
    user profiles, or other structured data without needing real network calls.
    """

    def __init__(self):
        """Initialize the ApiTool with mock endpoints."""
        self.routes = {
            "GET /weather": self._get_weather,
            "GET /users": self._get_users,
            "POST /status": self._post_status
        }
        
    def call_api(self, method: str, endpoint: str, data: Dict[str, Any] = None) -> str:
        """
        Simulate an API call.

        Args:
            method (str): HTTP method (GET, POST).
            endpoint (str): API endpoint (e.g., /weather).
            data (dict, optional): Payload for POST requests.

        Returns:
            str: JSON string response.
        """
        key = f"{method.upper()} {endpoint}"
        
        if key in self.routes:
            response = self.routes[key](data)
            return json.dumps(response, indent=2)
        else:
            return json.dumps({"error": "404 Not Found", "message": f"Endpoint {key} not supported in mock."})

    def _get_weather(self, data):
        # Mock weather data
        location = data.get("location", "Unknown") if data else "Unknown"
        return {
            "location": location,
            "temperature": 22,
            "condition": "Sunny",
            "humidity": "45%"
        }

    def _get_users(self, data):
        # Mock user list
        return {
            "users": [
                {"id": 1, "name": "Alice", "role": "Admin"},
                {"id": 2, "name": "Bob", "role": "User"}
            ]
        }
        
    def _post_status(self, data):
        # Mock posting a status update
        status = data.get("status", "") if data else ""
        return {
            "success": True,
            "message": "Status updated successfully",
            "posted_content": status
        }

    def get_tool_definition(self) -> dict:
        """
        Return the tool definition.
        
        Returns:
            dict: JSON-schema compatible definition.
        """
        return {
            "name": "call_api",
            "description": "Useful for interacting with external APIs. Supports 'GET /weather', 'GET /users', 'POST /status'.",
            "parameters": {
                "type": "object",
                "properties": {
                    "method": {"type": "string", "enum": ["GET", "POST"]},
                    "endpoint": {"type": "string", "description": "The API endpoint (e.g. /weather)"},
                    "data": {"type": "object", "description": "Optional data payload as JSON object."}
                },
                "required": ["method", "endpoint"]
            }
        }

if __name__ == "__main__":
    # verification
    api = ApiTool()
    print(api.call_api("GET", "/weather", {"location": "London"}))
    print(api.call_api("POST", "/status", {"status": "Agent online"}))
