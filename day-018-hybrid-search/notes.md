## T24 Dense vs sparse and hybrid
- Sparse (BM25, TF-IDF): matches exact words; good for codes and names (E4012), misses paraphrases.
- Dense (embeddings): matches meaning; "refund" finds "money back", can miss exact codes.
- Hybrid: run both, then merge the two ranked lists.
- RRF: score = sum of 1/(k + rank) per list, k = 60, rank starts at 1.
- Merge ranks, not raw scores: BM25 is unbounded, cosine is -1 to 1, so the scales differ.

## T25 Text and image embeddings
- A joint embedding space (CLIP) puts text and images on one map, trained on matching text-image pairs.
- Text-to-image search: embed the query, then find the nearest image vectors by cosine similarity.
- Vectors from two unrelated models cannot be compared, because each has its own space.
- Multimodal RAG: retrieve images or diagrams as well as text, then give them to the model.
- Same pipeline as text RAG: index, embed the query, retrieve nearest, generate.