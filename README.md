Semantic Search Engine using FastAPI & Endee
Project Overview

Traditional search systems depend on keyword matching and fail to understand the actual meaning of user queries. If a user searches using different words with the same meaning, relevant results are often missed.

This project implements an AI-powered semantic search engine that understands the meaning of text using sentence embeddings. Instead of matching keywords, the system converts text into vectors and retrieves documents based on semantic similarity.

The system is built using FastAPI, Sentence Transformers, and the Endee vector database.

🤔Problem Statement

Build a system that:

Understands the semantic meaning of text

Stores large volumes of text efficiently

Retrieves relevant documents even if wording is different

Provides fast and accurate search results

🟰Solution

We design a backend service that:

Converts text into numerical embeddings

Stores embeddings inside a vector database

Converts user queries into embeddings

Finds closest vectors using similarity search

Returns the most relevant documents

🧠 System Design / Technical Approach
Architecture
User
 │
 ▼
FastAPI Backend
 │
 ├── Sentence Transformer Model
 │
 ▼
Endee Vector Database
 │
 ▼
Similarity Search
 │
 ▼
Search Results

Workflow
Add Document
Text → Embedding → Store in Endee

Search
Query → Embedding → Compare with stored vectors → Top results

Embedding Model

We use:

sentence-transformers/all-MiniLM-L6-v2


Produces 384-dimensional vectors

Lightweight and fast

Captures semantic meaning

🧩 How Endee is Used

Endee acts as the vector database in this system.

It is responsible for:

Creating vector indexes

Storing embeddings

Performing similarity search

Returning nearest vectors

Endee APIs Used
Purpose	Endpoint
Create index	/api/v1/index/create
Insert vector	/api/v1/vector/upsert
Search vectors	/api/v1/vector/search

The FastAPI backend communicates with Endee using HTTP requests.

🛠️ Technology Stack

Python

FastAPI

Uvicorn

Sentence Transformers

Endee

Docker

Requests Library

📁 Project Structure
Semantic-Search-Endee/
 ├── backend/
 │   └── app.py
 ├── docker-compose.yml
 └── README.md

⚙️ Setup Instructions
1. Install Prerequisites

Python 3.10+

Docker Desktop

Git

2. Clone Repository
git clone https://github.com/YShashikanth/Semantic-Search-Endee.git
cd Semantic-Search-Endee

3. Start Endee Server
docker compose up -d


Verify:

docker ps

4. Create Virtual Environment
cd backend
python -m venv venv
venv\Scripts\activate

5. Install Dependencies
pip install fastapi uvicorn sentence-transformers requests numpy

6. Download Embedding Model (One Time)
python

from sentence_transformers import SentenceTransformer
SentenceTransformer("all-MiniLM-L6-v2")
exit()

7. Run Backend Server
python -m uvicorn app:app --reload

8. Open API Documentation

Open browser:

http://127.0.0.1:8000/docs

▶️ Using the API
Add Document
POST /add_document
text = AI will change the future

Search
GET /search
query = AI
top_k = 3

📊 Sample Output
{
  "query": "AI",
  "results": [
    {
      "id": "56fdc0aa65ecd51d653def56730d58fb",
      "score": 0.62,
      "text": "AI will change the future"
    }
  ]
}

🌟 Key Features

Semantic search (meaning-based)

Fast response time

Scalable vector storage

REST API interface

🔮 Future Enhancements

Frontend UI

PDF / Document upload

Chatbot using retrieved documents

User authentication

Cloud deployment

👩‍💻 Author

Yerukala Shashikanth
B.Tech Computer Science Engineering