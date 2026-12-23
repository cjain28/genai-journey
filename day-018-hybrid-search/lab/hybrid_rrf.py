docs = {
    0: "refund policy for orders",
    1: "how to get money back",
    2: "error code E4012 on login",
    3: "shipping time and delivery",
    4: "reset your password",
}

# Fake dense (meaning) rankings, best first. Pretend an embedding model made them.
dense_rankings = {
    "refund": [0, 1, 3, 4, 2],
    "E4012":  [4, 2, 3, 0, 1],
}

def keyword_rank(query, docs):
        score = {}
        words = query.lower().split()
        for doc_id, text in docs.items():
                score[doc_id] = sum(1 for w in words if w in text.lower().split())
        return sorted(docs, key = lambda i: score[i], reverse=True)

def rrf(rank_lists, k=60):
        score = {}
        for lst in rank_lists:
                for rank, doc in enumerate(lst, start=1):
                        score[doc] = score.get(doc, 0) + 1 /(k + rank)
        return sorted(score, key=score.get, reverse=True)

def answer():
        for query in dense_rankings:
                sparse = keyword_rank(query, docs)
                dense = dense_rankings[query]
                merged = rrf([sparse, dense])

                print(f"{query} = sparse: {sparse}, Dense: {dense}, Merged: {merged}")

answer()

