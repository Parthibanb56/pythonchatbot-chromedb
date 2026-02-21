# llm_query.py
from vector_store import collection, embedder
import ollama
from config import LLM_MODEL

def query_policy_bot(user_question: str, top_k: int = 5) -> str:
    """
    Query the policy chatbot using in-memory ChromaDB and local Ollama LLM.

    Args:
        user_question (str): The user's question.
        top_k (int): Number of top matching rows to retrieve from ChromaDB.

    Returns:
        str: LLM-generated answer.
    """

    # 1️⃣ Embed the user question
    user_vector = embedder.encode(user_question).tolist()

    # 2️⃣ Query ChromaDB collection for most similar rows
    results = collection.query(
        query_embeddings=[user_vector],
        n_results=top_k
    )

    matched_texts = results['documents'][0]  # List of top-k matched rows as text

    if not matched_texts or all(not t.strip() for t in matched_texts):
        return "⚠️ No matching records found in the policy database."

    # 3️⃣ Prepare prompt for LLM
    context = "\n".join(matched_texts)
    prompt = f"""
You are a finance assistant chatbot. Answer the user's question based on the policy data below.
Do not invent information. If the answer is not present, say 'No matching records found.'

Policy Data:
{context}

Question: {user_question}
"""

    # 4️⃣ Query Ollama LLM
    try:
        response = ollama.chat(
            model=LLM_MODEL,
            messages=[{"role": "user", "content": prompt}]
        )
        answer = response['message']['content']
    except Exception as e:
        answer = f"⚠️ Error generating answer: {e}"

    return answer