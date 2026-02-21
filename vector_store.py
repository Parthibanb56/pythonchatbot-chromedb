# vector_store.py
import os
import pandas as pd
from sentence_transformers import SentenceTransformer
import chromadb
from config import CSV_PATH, EMBEDDING_MODEL_NAME, EMBEDDING_CACHE_DIR

# ---------- Initialize in-memory ChromaDB (Windows-friendly) ----------
client = chromadb.Client()
COLLECTION_NAME = "policy_data"

# Create or load collection
existing_collections = [c.name for c in client.list_collections()]
if COLLECTION_NAME in existing_collections:
    collection = client.get_collection(COLLECTION_NAME)
    print(f"Loaded collection '{COLLECTION_NAME}'")
else:
    collection = client.create_collection(COLLECTION_NAME)
    print(f"Created collection '{COLLECTION_NAME}'")

# ---------- Load CSV ----------
if not os.path.exists(CSV_PATH):
    raise FileNotFoundError(f"CSV file not found at {CSV_PATH}")
df = pd.read_csv(CSV_PATH)
print(f"Loaded CSV with {len(df)} rows")

# ---------- Load SentenceTransformers embedding model (offline caching) ----------
os.makedirs(EMBEDDING_CACHE_DIR, exist_ok=True)
embedder = SentenceTransformer(EMBEDDING_MODEL_NAME, cache_folder=EMBEDDING_CACHE_DIR)
print(f"Embedding model loaded and cached at '{EMBEDDING_CACHE_DIR}'")

# ---------- Add CSV rows to collection ----------
for idx, row in df.iterrows():
    text = " | ".join([f"{col}: {row[col]}" for col in df.columns])
    vector = embedder.encode(text).tolist()
    collection.add(
        ids=[str(idx)],
        embeddings=[vector],
        documents=[text],
        metadatas=[row.to_dict()]
    )

print(f"Added {len(df)} rows to collection '{COLLECTION_NAME}' (in-memory)")