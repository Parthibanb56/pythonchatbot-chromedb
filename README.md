# Policy AI Chatbot

This is a **local chatbot for policy issuance data** using:

- **ChromaDB** → stores CSV rows as embeddings for semantic search
- **Ollama** → local LLM for generating answers
- **Streamlit** → web-based chat interface
- **Pandas** → CSV handling
- **Sentence Transformers** → embeddings for user queries

---

## **Project Structure**
policy-ai-chatbot/
│
├── data/
│ └── policy_issuance.csv # Your CSV table
├── app.py # Streamlit frontend
├── chatbot_engine.py # Core chatbot logic
├── vector_store.py # ChromaDB setup & query
├── llm_query.py # Calls Ollama LLM
├── formatter.py # Formats response
├── config.py # Model & CSV path configuration
├── requirements.txt # Python dependencies
└── README.md