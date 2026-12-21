# Day 017: T23 Vector databases
## Install
- pip install faiss-cpu pinecone (faiss-cpu 1.16.1, pinecone 11.1.0), pinned in requirements.txt
- Pinecone key goes only in .env
## Lab: lab/faiss_check.py
- 3 vectors in a FAISS IndexFlatL2, query [1,0,0,0], k=2 gives ids [0 2], distances [0, 0.02]
- FAISS L2 returns a distance, so smaller is closer (cosine is the opposite)
- NumPy arrays must be float32 for FAISS
## T23 concepts (fill in after the lesson, 3 to 5 bullets in your own words)
