# Realtime AI Backend  
### WebSockets + Supabase + LLM Streaming

## Overview

This project implements a **high-performance, asynchronous realtime AI backend** that simulates a live conversational session.  
It demonstrates **bi-directional WebSocket communication**, **token-level LLM streaming**, **persistent session storage using Supabase**, and **post-session automation**.

The system is designed to be **low-latency**, **stateful**, and **production-ready**, focusing on backend architecture rather than UI.

---

## Key Features

- 🔁 Realtime bi-directional communication using **WebSockets**
- ⚡ Token-by-token **LLM streaming** (ChatGPT-like typing experience)
- 🧠 Stateful multi-turn conversations per session
- 🗄️ Persistent storage using **Supabase PostgreSQL**
- 🧾 Granular event logging (user messages & AI responses)
- 🧠 Post-session **LLM-generated conversation summary**
- 🧪 Simple frontend for testing (not UI-focused)

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | FastAPI (async) |
| Realtime | WebSockets |
| LLM | Groq (OpenAI-compatible API) |
| Database | Supabase (PostgreSQL) |
| Frontend | HTML + JavaScript |
| Language | Python 3.10+ |

> **Note:** Groq is used for development to avoid OpenAI quota limitations.  
> The architecture is fully OpenAI-compatible and can switch providers without code changes.

---

## Project Structure

```
realtime-ai-backend/
│
├── app/
│   ├── main.py
│   ├── websocket.py
│   ├── llm.py
│   ├── summary.py
│   └── db.py
│
├── frontend/
│   └── index.html
│
├── requirements.txt
├── README.md
└── .env
```

---

## Database Schema (Supabase)

### `sessions` table

```sql
create table sessions (
    session_id uuid primary key,
    user_id text,
    start_time timestamptz,
    end_time timestamptz,
    duration_seconds integer,
    summary text
);
```

### `session_events` table

```sql
create table session_events (
    id bigint generated always as identity primary key,
    session_id uuid references sessions(session_id),
    event_type text,
    content text,
    created_at timestamptz default now()
);
```

---

## Setup Instructions

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd realtime-ai-backend
```

### 2. Create Virtual Environment
```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Environment Variables (`.env`)
```env
SUPABASE_URL=your_supabase_project_url
SUPABASE_KEY=your_supabase_service_role_key
GROQ_API_KEY=your_groq_api_key
```

---

## Running the Server

```bash
uvicorn app.main:app --reload
```

---

## Testing the WebSocket

1. Open `frontend/index.html`
2. Type a message and click **Send**
3. Watch the AI response **stream live**
4. Close the browser tab to end the session

---

## Post-Session Processing

When a WebSocket connection closes:
- Session end time and duration are stored
- Conversation history is summarized using the LLM
- Summary is persisted in Supabase

---

## Assignment Compliance

✔ Realtime WebSockets  
✔ Token streaming  
✔ Supabase persistence  
✔ Post-session automation  
✔ Simple frontend  

---

## Author

Rahul Gurbani
