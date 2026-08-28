import os
import json
import asyncio
from typing import List, Dict, Any
from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="AI Chat Interface SSE Backend Streamer")

class ChatMessage(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    messages: List[ChatMessage]
    system_prompt: str = "You are an expert software developer and technical assistant."
    temperature: float = 0.7

def get_openai_client():
    base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434/v1")
    return OpenAI(base_url=base_url, api_key="ollama")

async def generate_chat_stream(request: ChatRequest):
    """Generates SSE chunk stream from LLM endpoint."""
    client = get_openai_client()
    model_name = os.getenv("OLLAMA_MODEL", "qwen3-vl:4b")
    
    formatted_messages = [{"role": "system", "content": request.system_prompt}]
    for msg in request.messages:
        formatted_messages.append({"role": msg.role, "content": msg.content})

    try:
        response = client.chat.completions.create(
            model=model_name,
            messages=formatted_messages,
            temperature=request.temperature,
            stream=True
        )

        for chunk in response:
            if chunk.choices and chunk.choices[0].delta.content:
                text_content = chunk.choices[0].delta.content
                # Format as Server-Sent Event (SSE)
                yield f"data: {json.dumps({'content': text_content})}\n\n"
                await asyncio.sleep(0.01) # Yield execution loop for smooth UI rendering

    except Exception as e:
        yield f"data: {json.dumps({'error': str(e)})}\n\n"

@app.post("/api/chat/stream")
async def chat_stream_endpoint(request: ChatRequest):
    return StreamingResponse(
        generate_chat_stream(request),
        media_type="text/event-stream"
    )