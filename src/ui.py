import json
import requests
import streamlit as st

st.set_page_config(
    page_title="Modern AI Chat Interface",
    page_icon="💬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize Session State Variables
if "messages" not in st.session_state:
    st.session_state.messages = []

if "session_history" not in st.session_state:
    st.session_state.session_history = {}

# --- SIDEBAR: HISTORY MANAGEMENT & PARAMETERS ---
with st.sidebar:
    st.title("💬 Conversation Controls")
    
    # Model parameters
    st.subheader("Model Parameters")
    temperature = st.slider("Temperature", min_value=0.0, max_value=1.0, value=0.7, step=0.05)
    system_prompt = st.text_area(
        "System Prompt",
        value="You are an expert AI software engineering assistant. Provide concise answers with clean code blocks.",
        height=100
    )
    
    st.divider()
    
    # Action Controls
    if st.button("➕ New Conversation", use_container_width=True):
        if st.session_state.messages:
            summary = st.session_state.messages[0]["content"][:30] + "..."
            st.session_state.session_history[summary] = list(st.session_state.messages)
        st.session_state.messages = []
        st.rerun()

    if st.session_state.session_history:
        st.subheader("Saved Conversations")
        for topic, history in list(st.session_state.session_history.items()):
            if st.button(f"📜 {topic}", key=topic, use_container_width=True):
                st.session_state.messages = list(history)
                st.rerun()

# --- MAIN CHAT INTERFACE ---
st.title("⚡ AI Chat & Workflow Interface")
st.caption("Powered by Streamlit, FastAPI, and Local Ollama / OpenAI Models")

# Render Existing Message History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User Message Input Hook
if user_input := st.chat_input("Ask a question or request code..."):
    # Render and store user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Stream Response Placeholder
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""

        # Prepare payload for FastAPI Backend
        payload = {
            "messages": st.session_state.messages,
            "system_prompt": system_prompt,
            "temperature": temperature
        }

        try:
            # Connect to backend SSE endpoint
            api_url = "http://127.0.0.1:8000/api/chat/stream"
            with requests.post(api_url, json=payload, stream=True) as response:
                for line in response.iter_lines():
                    if line:
                        decoded_line = line.decode('utf-8')
                        if decoded_line.startswith("data: "):
                            data_json = json.loads(decoded_line[6:])
                            if "content" in data_json:
                                full_response += data_json["content"]
                                # Stream tokens in real time into chat UI
                                message_placeholder.markdown(full_response + "▌")
                            elif "error" in data_json:
                                full_response = f"⚠️ Error: {data_json['error']}"

            # Finalize response display
            message_placeholder.markdown(full_response)
            st.session_state.messages.append({"role": "assistant", "content": full_response})

        except Exception as e:
            st.error(f"Failed to connect to streaming backend: {str(e)}")