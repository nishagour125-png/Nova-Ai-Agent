"""Planned SQLite tables. No tables are created in this scaffold.

conversations
  id, title, created_at, updated_at

messages
  id, conversation_id, role, content, created_at

memories
  id, content, status, source_message_id, created_at, decided_at
  status is pending, approved, or rejected.
  Only approved rows may be sent back to the model as long-term memory.

tasks
  id, title, details, status, due_at, created_at, updated_at

documents
  id, filename, status, summary, created_at

tool_invocations
  id, message_id, tool_name, status, created_at
  Records that a tool ran. Does not store API keys or raw secrets.
"""
