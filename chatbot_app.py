import os
import requests
import streamlit as st

st.set_page_config(page_title="NLP Chatbot", page_icon="💬")
st.title("NLP Chatbot (FastAPI + Streamlit)")

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000/chat")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Ask something"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    try:
        res = requests.post(API_URL, json={"message": prompt}, timeout=10).json()
        bot_reply = f"{res['reply']} *(confidence: {res['confidence']})*"
    except Exception:
        bot_reply = "Backend API is unreachable. Make sure FastAPI is running."

    st.session_state.messages.append({"role": "assistant", "content": bot_reply})
    with st.chat_message("assistant"):
        st.markdown(bot_reply)