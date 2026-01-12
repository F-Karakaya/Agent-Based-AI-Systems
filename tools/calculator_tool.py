"""
Calculator Tool for Agent-Based AI Systems.

This module implements a deterministic calculator tool that can be used by agents
to perform arithmetic operations outside the LLM's stochastic generation process.
"""

import math
from typing import Union, List

class CalculatorTool:
    """
    A deterministic calculator tool for basic arithmetic operations.
    
    This tool provides a safe and accurate way for agents to perform mathematical
    computations. It supports basic operators (+, -, *, /, ^) and some advanced
    functions (sqrt, log).
    """

    def __init__(self):
        """Initialize the CalculatorTool."""
        pass

    def calculate(self, expression: str) -> str:
        """
        Evaluate a mathematical expression safely.

        Args:
            expression (str): The mathematical expression to evaluate (e.g., "2 + 2", "sqrt(16)").

        Returns:
            str: The result of the calculation or an error message.
        """
        try:
            # removing whitespace
            expression = expression.replace(" ", "")
            
            # Using a safe evaluation strategy or parsing
            # For simplicity in this demo, we'll implement a limited parser
            # instead of using eval() which is unsafe.
            # However, for advanced math, a library like generic `eval` with restricted globals
            # is often used in agent examples. To be "production-quality" safe, 
            # we should avoid raw eval if possible, but for a calculator tool in a mocked env, 
            # restricted eval is acceptable if documented.
            
            allowed_names = {
                "sin": math.sin,
                "cos": math.cos,
                "tan": math.tan,
                "sqrt": math.sqrt,
                "log": math.log,
                "pi": math.pi,
                "e": math.e,
                "pow": math.pow,
                "abs": abs,
                "round": round
            }
            
            # Compile the expression to check for syntax errors before executing
            code = compile(expression, "<string>", "eval")
            
            # Check for disallowed names in the expression
            for name in code.co_names:
                if name not in allowed_names:
                    raise NameError(f"Use of '{name}' is not allowed in CalculatorTool.")
            
            # Execute with restricted scope
            result = eval(code, {"__builtins__": {}}, allowed_names)
            
            return str(result)

        except Exception as e:
            return f"Error: {str(e)}"

    def get_tool_definition(self) -> dict:
        """
        Return the tool definition for agent registration.
        
        Returns:
            dict: JSON-schema compatible definition of the tool.
        """
        return {
            "name": "calculator",
            "description": "Useful for performing mathematical calculations. Input should be a valid mathematical expression string like '2 + 2' or 'sqrt(16)'.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "The mathematical expression to evaluate."
                    }
                },
                "required": ["expression"]
            }
        }

if __name__ == "__main__":
    # verification
    calc = CalculatorTool()
    print(f"2 + 2 = {calc.calculate('2+2')}")
    print(f"sqrt(16) = {calc.calculate('sqrt(16)')}")
    print(f"sin(pi/2) = {calc.calculate('sin(pi/2)')}")
