# Memory Inspection

This document provides concrete examples of what the agent "remembers" during execution.

## Short-Term Memory (Context Window)

The short-term memory acts as a sliding window of the conversation.

### Snapshot
```json
[
  {
    "role": "system",
    "content": "You are a helpful assistant."
  },
  {
    "role": "user",
    "content": "What is the capital of France?"
  },
  {
    "role": "assistant",
    "content": "The capital of France is Paris."
  }
]
```
*Why it matters*: Without this, the agent wouldn't know you just asked about France if you followed up with "And what is its population?".

## Long-Term Memory (Vector Store)

The long-term memory stores knowledge snippets with embeddings.

### Snapshot
```json
[
  {
    "content": "Project Deadline is Dec 31st.",
    "metadata": {"source": "email"},
    "embedding": [0.12, 0.05, -0.9, ...]
  },
  {
    "content": "The server IP is 192.168.1.55",
    "metadata": {"type": "config"},
    "embedding": [0.88, -0.1, 0.2, ...]
  }
]
```
*Why it matters*: Allows retrieval of specific facts ("What is the server IP?") across different sessions or long conversations.

## Inspection Logs

See `evaluation/agent_trace_logs.json` for a real-time log of how memory influences valid execution paths.
