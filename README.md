# ⚡ Modern AI Chat & Workflow Interface

[![CI](https://github.com/sohamdeokar101-coder/ai-chat-interface-python/actions/workflows/ci.yml/badge.svg)](https://github.com/sohamdeokar101-coder/ai-chat-interface-python/actions/workflows/ci.yml) ![Python](https://img.shields.io/badge/python-3.10%2B-blue) [![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)


[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-green.svg)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.32+-red.svg)](https://streamlit.io/)
[![PyTest](https://img.shields.io/badge/PyTest-Passed-brightgreen.svg)](https://docs.pytest.org/)

A responsive, high-performance web user interface for conversational AI models, built using **Python**, **Streamlit**, and **FastAPI**. This project features real-time Server-Sent Events (SSE) token streaming, markdown/code block formatting with single-click copy support, dynamic sidebar session history, and full parameter controls.

---

## 🏛️ System Architecture

```text
┌──────────────────────────────────────────────────────────────────────────┐
│                           STREAMLIT FRONTEND UI                          │
│  • User Chat Input & Message History Session State                       │
│  • Dynamic Parameter Controls (Temperature, System Prompt Sliders)       │
│  • Real-time Stream Token Rendering via `st.write_stream`                │
└────────────────────────────────────┬─────────────────────────────────────┘
                                     │ HTTP POST (SSE Stream Request)
                                     ▼
┌──────────────────────────────────────────────────────────────────────────┐
│                         FASTAPI SSE BACKEND API                          │
│  • Endpoint: `/api/chat/stream`                                          │
│  • Asynchronous Token Generator using `StreamingResponse`                │
│  • Content Type: `text/event-stream`                                     │
└────────────────────────────────────┬─────────────────────────────────────┘
                                     │ OpenAI Protocol Stream
                                     ▼
┌──────────────────────────────────────────────────────────────────────────┐
│                       LOCAL / CLOUD LLM ENGINE                           │
│  • Ollama / Qwen / Llama 3 / OpenAI Inference API                        │
└──────────────────────────────────────────────────────────────────────────┘

Key Features

Server-Sent Events (SSE) Token Streaming: Delivers token generation directly to the UI using FastAPI asynchronous streaming.

Interactive Controls & Session History: Manage chat sessions via the sidebar, create new conversations, and fine-tune temperature and system prompts.

Syntax Highlighting & Formatting: Markdown formatting for structured text, list items, and code blocks.

Dual Execution Orchestrator: Concurrent server execution managing backend API (port 8000) and frontend interface (port 8501).


Repository Layout
ai-chat-interface-python/
├── src/
│   ├── __init__.py
│   ├── api.py           # FastAPI server with SSE streaming endpoint
│   └── ui.py            # Streamlit responsive chat interface
├── tests/
│   ├── __init__.py
│   └── test_stream.py   # PyTest suite for SSE streaming states
├── main.py              # Master launch entrypoint for UI & API
├── requirements.txt     # Dependencies list
├── .env                 # Local environment configuration
├── .gitignore           # Version control exclusions
└── README.md            # Project documentation

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
2. Launch Interface & API Services

Execute main.py to start the backend streaming server and open the web interface:
python main.py

---

## 🧪 Development

```bash
cp .env.example .env   # then fill in your local settings (never commit .env)
pip install ruff pytest
ruff check .      # lint
ruff format .     # auto-format
pytest            # run the test suite
```

Every push and pull request runs the same checks in GitHub Actions (`.github/workflows/ci.yml`).

## 📄 License

Released under the [MIT License](LICENSE).
