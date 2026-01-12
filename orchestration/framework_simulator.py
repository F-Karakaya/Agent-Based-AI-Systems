"""
Framework Mechanics Simulator.

To ensure this repository is fully runnable and deterministic without requiring
complex installations of rapidly changing libraries (LangGraph, CrewAI, AutoGen),
this module allows us to simulate their core patterns and interfaces.

This demonstrates the *architecture* and *control flow* of these frameworks
using the consistent internal `MockLLM`.
"""

from typing import List, Dict, Callable, Any
import time

# --- LangGraph Simulation ---
class StateGraph:
    def __init__(self, state_schema):
        self.nodes = {}
        self.edges = {}
        self.entry_point = ""
        self.state = state_schema

    def add_node(self, name, func):
        self.nodes[name] = func

    def set_entry_point(self, name):
        self.entry_point = name

    def add_edge(self, start_node, end_node):
        if start_node not in self.edges:
            self.edges[start_node] = []
        self.edges[start_node].append(end_node)

    def add_conditional_edges(self, start_node, condition_func, mapping):
        # Simplified: we handle this in the runner
        self.edges[start_node] = (condition_func, mapping)

    def compile(self):
        return CompiledGraph(self)

class CompiledGraph:
    def __init__(self, graph):
        self.graph = graph

    def invoke(self, inputs):
        current_node = self.graph.entry_point
        state = inputs
        path = []
        
        while True:
            path.append(current_node)
            # Execute Node
            node_func = self.graph.nodes[current_node]
            output = node_func(state)
            
            # Update state with output (simplified: merge dicts)
            state.update(output)
            
            # Find next node
            if current_node not in self.graph.edges:
                break # End structure
                
            edge_info = self.graph.edges[current_node]
            
            if isinstance(edge_info, list):
                # Standard edge
                current_node = edge_info[0]
            elif isinstance(edge_info, tuple):
                # Conditional edge
                condition, mapping = edge_info
                next_key = condition(state)
                current_node = mapping[next_key]
                
            if current_node == "END":
                break
                
        return state

# --- CrewAI Simulation ---
class Agent:
    def __init__(self, role, goal, backstory, verbose=True, allow_delegation=False, llm=None):
        self.role = role
        self.goal = goal
        self.backstory = backstory
        self.llm = llm

    def execute_task(self, task_desc):
        # Simulate work
        return f"[{self.role}] Completed task: {task_desc}."

class Task:
    def __init__(self, description, agent):
        self.description = description
        self.agent = agent

class Crew:
    def __init__(self, agents, tasks, verbose=True):
        self.agents = agents
        self.tasks = tasks

    def kickoff(self):
        results = ""
        for task in self.tasks:
            res = task.agent.execute_task(task.description)
            results += res + "\n"
        return results

# --- AutoGen Simulation ---
class UserProxyAgent:
    def __init__(self, name, code_execution_config=False):
        self.name = name

    def initiate_chat(self, recipient, message):
        print(f"{self.name} (to {recipient.name}):\n{message}\n")
        reply = recipient.generate_reply(message)
        print(f"{recipient.name} (to {self.name}):\n{reply}\n")
        return reply

class AssistantAgent:
    def __init__(self, name, llm_config=None):
        self.name = name

    def generate_reply(self, message):
        # Simulate a reply
        return f"Result based on '{message}': I have processed your request."
