from rank_bm25 import BM25Okapi
import numpy as np
from modules.embeddings import get_embedding

def hybrid_search(query, docs, faiss_index, top_k=5):

    tokenized_docs = [doc.split(" ") for doc in docs]
    bm25 = BM25Okapi(tokenized_docs)

    bm25_scores = bm25.get_scores(query.split(" "))

    query_vec = np.array([get_embedding(query)]).astype("float32")
    D,I = faiss_index.search(query_vec, top_k)

    results = []

    for i in I[0]:
        results.append(docs[i])

    return results