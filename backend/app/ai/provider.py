"""Swappable chat-provider interface.

Planned contract (not implemented):
  The rest of Nova talks to one ChatProvider interface.
  The first adapter will call a local Ollama server.
  Later adapters (OpenAI-compatible APIs, Anthropic) can be added
  without changing chat, memory, or tool code.
  The browser never calls a provider directly.
"""
