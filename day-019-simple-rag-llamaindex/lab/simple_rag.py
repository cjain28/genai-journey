import os
from llama_index.core import Settings, SimpleDirectoryReader, VectorStoreIndex, StorageContext, load_index_from_storage
from llama_index.llms.google_genai import GoogleGenAI
from llama_index.embeddings.google_genai import GoogleGenAIEmbedding
from dotenv import load_dotenv

load_dotenv()

Settings.llm = GoogleGenAI(model="gemini-3.5-flash-lite", api_key=os.getenv("GEMINI_API_KEY"))
Settings.embed_model = GoogleGenAIEmbedding(model="gemini-embedding-001", api_key=os.getenv("GEMINI_API_KEY"))

docs = SimpleDirectoryReader("data").load_data()
if os.path.exists("storage"):
        index = load_index_from_storage(StorageContext.from_defaults(persist_dir="storage"))
else:
        index = VectorStoreIndex.from_documents(docs)
        index.storage_context.persist("storage")

engine = index.as_query_engine(similarity_top_k=2)
questions = [
    "How long do I have to return an item?",
    "What does E4012 mean?",
    "Do you sell gift cards?",
]
for q in questions:
        response = engine.query(q)
        print(f"Q: {q}")
        print(f"A: {response}")
        for n in response.source_nodes:
                print(f"source: {round(n.score, 2)}, {n.node.get_text()[:60]}")