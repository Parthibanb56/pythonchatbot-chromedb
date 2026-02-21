# chatbot_engine.py
from llm_query import query_policy_bot

def chatbot(question: str) -> str:
    """
    Interface for Streamlit chatbot.
    """
    return query_policy_bot(question)