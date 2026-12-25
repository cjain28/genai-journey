import os
from llama_index.core import Settings, SimpleDirectoryReader, VectorStoreIndex, StorageContext, load_index_from_storage
from llama_index.llms.google_genai import GoogleGenAI
from llama_index.embeddings.google_genai import GoogleGenAIEmbedding
from llama_index.core.postprocessor import SimilarityPostprocessor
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

def rewrite(q):
        prompt = f"Rewrite as one clear search query. Keep codes and numbers unchanged, return only the query \n\n{q}"
        return str(Settings.llm.complete(prompt)).strip()

engine = index.as_query_engine(
        similarity_top_k = 2,
        node_postprocessors = [SimilarityPostprocessor(similarity_cutoff=0.6)],
        )

def ask(q):
        query = rewrite(q)
        response=engine.query(query)
        if response.source_nodes:
                source = [(n.node.metadata["file_name"], n.score) for n in response.source_nodes]
                return f"Q: {query} - Source: {source} \n\nA: {response}\n\n"
        else:
                return f"Q: {query} \n\n A: I do not know\n\n"

questions = [
    "uh so how long for the money thing if I send stuff back",
    "E4012 is it for real right now?",
    "gift cards thing do they exists?",
    "Is shipping free for returned items?"
]
for q in questions:
        print(ask(q))