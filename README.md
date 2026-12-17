# Nova

Nova is a personal AI agent and chatbot that runs on your computer. You talk to it in a browser. A Python server handles the conversation, memory, and tools. Your notes and chat history stay in a local SQLite database.

This repository is a scaffold only. The folders and placeholder files describe the design. Chat, memory, search, tasks, PDF reading, and tool calling are not built yet.

## Architecture

Nova is a small local app with three parts:

1. **Frontend** — a React screen styled with Tailwind CSS. It sends messages to the backend and shows replies. It does not hold API keys and does not call an AI provider itself.
2. **Backend** — a FastAPI app. It stores chat history, decides what context to include, calls the AI provider, and (later) runs tools.
3. **Database** — one SQLite file on this machine. Python can talk to SQLite without a separate database server.

The AI provider is swappable. The rest of the app will depend on one chat interface. The first adapter is **Ollama**, a local model server. OpenAI-compatible APIs and Anthropic can be added later as other adapters. Switching providers means changing settings and adding an adapter, not rewriting the chat screen.

### Data flow

1. You type a message in the browser.
2. The frontend sends it to the backend with the current conversation id.
3. The backend loads that conversation's recent messages and any **approved** memories from SQLite.
4. The backend calls the configured chat provider (Ollama by default).
5. If the model asks to use a tool, the backend runs that tool only if it is on an allowlist, then sends the tool result back to the model. No tools are registered yet.
6. The backend stores the user message and the assistant reply as chat history.
7. If something looks worth remembering, the backend saves it as **pending**. It becomes long-term memory only after you approve it. Rejected items stay out of future prompts.

### Planned database tables

These tables are designed, not created.

| Table | Purpose |
| --- | --- |
| `conversations` | One row per chat: id, title, created and updated times. |
| `messages` | Lines in a chat: conversation id, role (user or assistant), content, time. |
| `memories` | Facts proposed for long-term memory. Status is `pending`, `approved`, or `rejected`. Only `approved` rows can be added to later prompts. |
| `tasks` | Personal tasks: title, details, status, optional due time. |
| `documents` | Uploaded files such as PDFs: filename, processing status, summary. |
| `tool_invocations` | A short record that a tool ran (name, status, related message). This table will not store API keys or secret values. |

### Planned API routes

These paths are listed in `backend/app/api/routes.py`. There are no handlers yet.

| Method | Path | Purpose |
| --- | --- | --- |
| GET | `/api/health` | Check that the server is up. |
| POST | `/api/chat` | Send a message and receive the assistant reply. |
| GET | `/api/conversations` | List saved chats. |
| POST | `/api/conversations` | Start a chat. |
| GET | `/api/conversations/{conversation_id}/messages` | Load one chat's history. |
| GET | `/api/memories` | List memory suggestions and saved memories. |
| POST | `/api/memories/{memory_id}/approve` | Keep a memory and allow it in future prompts. |
| POST | `/api/memories/{memory_id}/reject` | Discard a memory suggestion. |
| GET | `/api/tasks` | List tasks. |
| POST | `/api/tasks` | Create a task. |
| POST | `/api/documents` | Upload a document for a later summary. |
| GET | `/api/tools` | List tools the backend is willing to run. |

## Folder structure

```
nova/
  README.md                 Project guide (this file)
  .gitignore                Tells Git to skip secrets, local databases, and dependencies
  .env.example              Sample settings, safe to commit, with empty optional keys
  .env                      Your local settings. Git ignores this file
  backend/
    requirements.txt        Future Python packages, commented out for now
    app/
      __init__.py           Marks the backend as a Python package
      main.py               Future FastAPI startup file
      config.py             Future loader for environment settings
      api/
        __init__.py         Route package marker
        routes.py           Written list of planned HTTP paths
      ai/
        __init__.py         Provider package marker
        provider.py         Notes for the swappable chat interface
      db/
        __init__.py         Database package marker
        schema.py           Written list of planned tables
      tools/
        __init__.py         Tool package marker
        registry.py         Notes for the future tool allowlist
  frontend/
    package.json            Empty React package manifest. No libraries installed
    index.html              Blank page with a mount point for React
    src/
      main.jsx              Future React startup file
      App.jsx               Future chat screen
      index.css             Future Tailwind stylesheet
```

## Prerequisites

Installed on this machine when the scaffold was created:

- Windows 10/11
- Python 3.12.10 (`python` on PATH). The `py` launcher also has 3.13 and 3.15; use 3.12 for Nova so library support stays predictable.
- Node.js 24 and npm 11
- Git
- Ollama 0.40 (default AI provider). A model such as `llama3.1` still needs to be pulled before chat can work, in a later phase.

SQLite is included with Python. You do not install a database server.

Nothing for Nova has been installed into a virtual environment or `node_modules` yet.

## Setup

This phase does not install packages and does not start a server. The steps below prepare the folder. Commands that install or run Nova belong to the next phase, after dependencies are added.

1. Open a terminal in `C:\Users\sama\nova`.
2. Local settings already exist in `.env`, copied from `.env.example`. If you clone this project elsewhere, copy the example yourself:

   ```powershell
   Copy-Item .env.example .env
   ```

3. Edit `.env` if you want a different Ollama model. Leave every API key blank unless you later choose a cloud provider.
4. When the first working slice is built, create a virtual environment with Python 3.12 and install the backend packages:

   ```powershell
   py -3.12 -m venv .venv
   .\.venv\Scripts\Activate.ps1
   python -m pip install -r backend\requirements.txt
   ```

   `backend\requirements.txt` is comments only today, so that install would do nothing useful until packages are listed.

5. Frontend libraries (React, Tailwind, and a dev server) will be added in the next phase. Do not run `npm install` yet; `frontend/package.json` has no dependencies.

## Environment variables

The backend is the only process that reads these. Set them in `.env`. Do not put real keys in `.env.example` or in the frontend.

| Variable | Role |
| --- | --- |
| `AI_PROVIDER` | Which adapter to use. Default: `ollama`. Planned values: `openai`, `anthropic`. |
| `OLLAMA_BASE_URL` | Local Ollama address. Default: `http://127.0.0.1:11434`. |
| `OLLAMA_MODEL` | Model name Ollama should run. Default placeholder: `llama3.1`. |
| `OPENAI_API_KEY` | Secret for a future OpenAI-compatible adapter. Leave empty for Ollama. |
| `OPENAI_BASE_URL` | Base URL for that adapter. |
| `OPENAI_MODEL` | Model name for that adapter. |
| `ANTHROPIC_API_KEY` | Secret for a future Anthropic adapter. Leave empty for Ollama. |
| `ANTHROPIC_MODEL` | Model name for that adapter. |
| `DATABASE_URL` | SQLite location. Default: `sqlite:///./nova.db`. The file is not created yet. |
| `BACKEND_HOST` | Bind address. Keep `127.0.0.1` so the API stays on this computer. |
| `BACKEND_PORT` | API port. Default: `8000`. |
| `CORS_ORIGINS` | Browser origin allowed to call the API. Default: the future Vite dev server at `http://127.0.0.1:5173`. |

## Security notes

- API keys and provider credentials live only in `.env` on the backend. The React app must never receive them.
- `.env` is listed in `.gitignore`. Commit `.env.example` only, with keys left blank.
- Do not print secrets in logs, error messages, or chat transcripts.
- The database file (`*.db`, `*.sqlite`, `*.sqlite3`) is gitignored. Chat history and approved memories are personal data.
- The API is meant to listen on localhost. Do not expose it to the network until there is an authentication story.
- Long-term memory is opt-in. A suggestion stays `pending` until you approve it. Rejected memories are not injected into later prompts.
- Tools will be an allowlist. The model cannot run arbitrary programs just by asking.
- Tool logs will record the tool name and status, not API keys or secret file contents.

## Roadmap

Each phase is a thin working slice. Later phases start only after you approve them.

0. **Scaffold (this step).** Folders, placeholders, `.gitignore`, `.env.example`, and this README. No features.
1. **Conversation.** FastAPI health check, a minimal React chat screen, and one round trip to local Ollama. No database yet.
2. **Chat history.** Create the conversations and messages tables and reload past chats.
3. **Memory with approval.** Save suggestions as pending and add them to context only after you approve.
4. **Tool calling.** Add the provider interface for tool requests and an empty allowlist the backend controls.
5. **Web search.** Register one search tool.
6. **Tasks.** Create and list tasks through the API and the chat screen.
7. **PDF reading.** Upload a PDF, extract text, and store a summary on the documents table.
8. **Task planning.** Let the model break a goal into tasks, still saved only through the task tools you approve.

## Current status

No application code is running. Placeholder files describe future work in comments. Git is initialized on the `main` branch. Nothing has been committed.
