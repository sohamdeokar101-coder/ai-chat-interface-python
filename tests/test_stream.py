import pytest
from fastapi.testclient import TestClient
from src.api import app

client = TestClient(app)

def test_chat_stream_endpoint():
    payload = {
        "messages": [{"role": "user", "content": "Say Hello"}],
        "system_prompt": "You are a helpful assistant.",
        "temperature": 0.5
    }
    response = client.post("/api/chat/stream", json=payload)
    assert response.status_code == 200
    assert "text/event-stream" in response.headers["content-type"]