import os
os.environ["TRANSFORMERS_OFFLINE"] = "1"

import hashlib
import requests
import numpy as np
from fastapi import FastAPI, HTTPException
from sentence_transformers import SentenceTransformer

app = FastAPI()

ENDEE_URL = "http://localhost:8080"

try:
    model = SentenceTransformer("all-MiniLM-L6-v2")
    print("Model loaded")
except Exception as e:
    print("Model load error:", e)
    model = None

documents = []

@app.post("/add_document")
def add_document(text: str, index: str = "docs"):

    if model is None:
        raise HTTPException(500, "Embedding model not loaded")

    try:
        vector = model.encode(text).tolist()
    except Exception as e:
        raise HTTPException(500, f"Embedding error: {e}")

    doc_id = hashlib.md5(text.encode()).hexdigest()

    payload = {
        "index": index,
        "vectors": [
            {"id": doc_id, "values": vector}
        ]
    }

    try:
        requests.post(
            f"{ENDEE_URL}/api/v1/vector/upsert",
            json=payload,
            timeout=10
        )
    except:
        raise HTTPException(500, "Cannot connect to Endee")

    documents.append({
        "id": doc_id,
        "text": text,
        "vector": np.array(vector)
    })

    return {"status": "added", "id": doc_id}


@app.get("/search")
def search(query: str, top_k: int = 3):

    if len(documents) == 0:
        raise HTTPException(400, "No documents added")

    q_vec = model.encode(query)

    scores = []

    for doc in documents:
        sim = float(np.dot(q_vec, doc["vector"]) /
                    (np.linalg.norm(q_vec) * np.linalg.norm(doc["vector"])))
        scores.append((sim, doc))

    scores.sort(reverse=True)

    results = []
    for sim, doc in scores[:top_k]:
        results.append({
            "id": doc["id"],
            "score": round(sim, 4),
            "text": doc["text"]
        })

    return {
        "query": query,
        "results": results
    }


@app.get("/")
def root():
    return {
        "message": "Hybrid Semantic Search with Endee",
        "documents_loaded": len(documents)
    }
