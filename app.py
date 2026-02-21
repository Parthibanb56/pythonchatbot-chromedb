# app.py
import streamlit as st
from chatbot_engine import chatbot

# ---------- Page setup ----------
st.set_page_config(page_title="Policy AI Chatbot", page_icon="🤖", layout="wide")
st.title("🤖 Policy AI Chatbot")
st.write("Ask any question about policy issuance. The chatbot will answer based on your CSV data.")

# ---------- Initialize chat history ----------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ---------- Chat input ----------
user_input = st.chat_input("Type your question here...")

if user_input:
    # Add user message to chat history
    st.session_state.chat_history.append(("You", user_input))
    
    # Get chatbot response
    response = chatbot(user_input)
    
    # Add bot response to chat history
    st.session_state.chat_history.append(("Bot", response))

# ---------- Display chat history ----------
for sender, message in st.session_state.chat_history:
    with st.chat_message("user" if sender == "You" else "assistant"):
        st.markdown(message)