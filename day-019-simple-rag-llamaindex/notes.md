## T26 Simple RAG with LlamaIndex
- Load files: SimpleDirectoryReader("data").load_data().
- Index: VectorStoreIndex.from_documents() chunks, embeds and stores.
- Query: as_query_engine(similarity_top_k=N) retrieves N chunks, then the LLM answers.
- Persist the index to disk; do not re-embed every run.
- Check response.source_nodes to see what was retrieved.

## T26 Simple RAG with LlamaIndex
Shape: load -> index -> query -> check sources.
- Load: SimpleDirectoryReader("data").load_data() gives Document objects.
- Index: VectorStoreIndex.from_documents() chunks into nodes, embeds and stores.
- Persist: index.storage_context.persist("storage"); reload with load_index_from_storage. No re-embedding.
- Query: as_query_engine(similarity_top_k=2) retrieves 2 chunks, the LLM answers from them.
- Check response.source_nodes (text + score) to debug and cite. Settings.llm and Settings.embed_model are global.
- Changing the embedding model means deleting storage/ and re-indexing.
- Relative paths depend on where you run the script (fixed with os.path.dirname(__file__)).