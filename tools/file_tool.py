"""
File Tool for Agent-Based AI Systems.

This module provides a safe interface for agents to read and write files.
It acts as a form of persistent memory or workspace for the agents.
"""

import os
from typing import Optional

class FileTool:
    """
    A tool for file operations (read/write).
    
    This tool allows an agent to persist outputs to disk or read information
    from existing files, enabling multi-step workflows where intermediate
    results are stored as files.
    """

    def __init__(self, working_directory: str = "."):
        """
        Initialize the FileTool.

        Args:
            working_directory (str): The directory to restrict file operations to.
                                     Defaults to current directory.
        """
        self.working_directory = os.path.abspath(working_directory)

    def _get_safe_path(self, filename: str) -> str:
        """
        Resolve and verify the file path to ensure it's within the working directory.
        
        Args:
            filename (str): The relative path to the file.

        Returns:
            str: The absolute path to the file.
            
        Raises:
            ValueError: If the path attempts to break out of the working directory.
        """
        # Join path
        full_path = os.path.abspath(os.path.join(self.working_directory, filename))
        
        # Check if the file is within the working directory
        if not full_path.startswith(self.working_directory):
            raise ValueError(f"Access denied: {filename} is outside the working directory.")
            
        return full_path

    def read_file(self, filename: str) -> str:
        """
        Read the contents of a file.

        Args:
            filename (str): The name of the file to read.

        Returns:
            str: Content of the file or an error message.
        """
        try:
            path = self._get_safe_path(filename)
            if not os.path.exists(path):
                return f"Error: File '{filename}' not found."
            
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
            return content
        except Exception as e:
            return f"Error reading file: {str(e)}"

    def write_file(self, filename: str, content: str) -> str:
        """
        Write content to a file. Overwrites if exists.

        Args:
            filename (str): The name of the file to write to.
            content (str): The content to write.

        Returns:
            str: Success message or error message.
        """
        try:
            path = self._get_safe_path(filename)
            
            # Ensure directory exists
            os.makedirs(os.path.dirname(path), exist_ok=True)
            
            with open(path, 'w', encoding='utf-8') as f:
                f.write(content)
            return f"Successfully wrote to '{filename}'."
        except Exception as e:
            return f"Error writing file: {str(e)}"

    def get_tool_definition(self) -> dict:
        """
        Return the tool definitions for agent registration.
        
        Note: This class provides two logical tools: read and write.
        Wait, for simplicity in some frameworks, we might bundle them or expose them separately.
        Here we'll expose a unified definition or separate ones?
        Let's provide a list of definitions.
        """
        return [
            {
                "name": "read_file",
                "description": "Read the contents of a file.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "filename": {"type": "string", "description": "Path to the file."}
                    },
                    "required": ["filename"]
                }
            },
            {
                "name": "write_file",
                "description": "Write content to a file.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "filename": {"type": "string", "description": "Path to the file."},
                        "content": {"type": "string", "description": "Content to write."}
                    },
                    "required": ["filename", "content"]
                }
            }
        ]

if __name__ == "__main__":
    # verification
    ft = FileTool()
    print(ft.write_file("test_file.txt", "Hello world from FileTool"))
    print(ft.read_file("test_file.txt"))
