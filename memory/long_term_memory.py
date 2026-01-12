"""
Long-Term Memory for Agent-Based AI Systems.

This module implements a persistent memory system. In production, this would use 
Vector Databases like Pinecone, Weaviate, or Chroma. Here, we implement a 
local JSON-based store with simulated embedding similarity for portability and 
demonstration of the RAG (Retrieval-Augmented Generation) pattern.
"""

import json
import os
import math
from typing import List, Dict, Any

class LongTermMemory:
    """
    A persistent memory store that saves documents to a file and supports 
    semantic retrieval (simulated).
    """

    def __init__(self, storage_file: str = "memory_store.json"):
        """
        Initialize the LongTermMemory.

        Args:
            storage_file (str): Path to the JSON file for persistence.
        """
        self.storage_file = storage_file
        self.documents: List[Dict[str, Any]] = []
        self._load_memory()

    def _load_memory(self):
        """Load memory from disk if it exists."""
        if os.path.exists(self.storage_file):
            try:
                with open(self.storage_file, 'r', encoding='utf-8') as f:
                    self.documents = json.load(f)
            except Exception as e:
                print(f"Warning: Could not load memory: {e}")
                self.documents = []

    def _save_memory(self):
        """Save current memory state to disk."""
        try:
            with open(self.storage_file, 'w', encoding='utf-8') as f:
                json.dump(self.documents, f, indent=2)
        except Exception as e:
            print(f"Error saving memory: {e}")

    def _mock_embedding(self, text: str) -> List[float]:
        """
        Create a mock embedding vector for a string.
        
        In a real system, this would call OpenAI's embedding API or a local model.
        Here, we create a deterministic vector based on character codes to simulate
        dimensionality. This is NOT semantic, but allows the code structure to 
        remain identical to a real implementation.
        """
        # Create a vector of size 10
        vec = [0.0] * 10
        for i, char in enumerate(text):
            vec[i % 10] += ord(char)
        
        # Normalize
        magnitude = math.sqrt(sum(x*x for x in vec))
        if magnitude > 0:
            vec = [x / magnitude for x in vec]
            
        return vec

    def _cosine_similarity(self, vec1: List[float], vec2: List[float]) -> float:
        """Calculate cosine similarity between two vectors."""
        dot_product = sum(a * b for a, b in zip(vec1, vec2))
        return dot_product # vectors are already normalized

    def add_document(self, content: str, metadata: Dict[str, Any] = None):
        """
        Add a document to long-term memory.

        Args:
            content (str): The text content to store.
            metadata (dict, optional): Additional info.
        """
        doc = {
            "content": content,
            "metadata": metadata or {},
            "embedding": self._mock_embedding(content)
        }
        self.documents.append(doc)
        self._save_memory()

    def search(self, query: str, top_k: int = 3) -> List[Dict[str, Any]]:
        """
        Retrieve relevant documents for a query.

        Args:
            query (str): The query string.
            top_k (int): Number of results to return.

        Returns:
            list: List of matching documents sorted by relevance.
        """
        query_vec = self._mock_embedding(query)
        
        scored_docs = []
        for doc in self.documents:
            score = self._cosine_similarity(query_vec, doc["embedding"])
            scored_docs.append((score, doc))
        
        # Sort by score descending
        scored_docs.sort(key=lambda x: x[0], reverse=True)
        
        # Return top_k docs (stripping score and embedding for clean output)
        results = []
        for score, doc in scored_docs[:top_k]:
            results.append({
                "content": doc["content"],
                "metadata": doc["metadata"],
                "score": score
            })
            
        return results

    def reset(self):
        """Clear all memory."""
        self.documents = []
        self._save_memory()

if __name__ == "__main__":
    # verification
    ltm = LongTermMemory(storage_file="test_memory.json")
    ltm.reset()
    ltm.add_document("The sky is blue.", {"topic": "nature"})
    ltm.add_document("Python is a programming language.", {"topic": "tech"})
    ltm.add_document("The sun is a star.", {"topic": "space"})
    
    results = ltm.search("programming")
    print("Search results for 'programming':")
    for res in results:
        print(f"- {res['content']} (Score: {res['score']:.4f})")
    
    # Clean up
    if os.path.exists("test_memory.json"):
        os.remove("test_memory.json")
