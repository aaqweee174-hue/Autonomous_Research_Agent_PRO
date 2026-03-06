import faiss
import os
import numpy as np
from modules.embeddings import get_embedding

def load_documents():

    docs = []
    path = "data/documents"

    for file in os.listdir(path):
        with open(os.path.join(path,file),"r",encoding="utf-8") as f:
            docs.append(f.read())

    return docs


def build_faiss_index(docs):

    vectors = []

    for d in docs:
        vectors.append(get_embedding(d))

    vectors = np.array(vectors).astype("float32")

    index = faiss.IndexFlatL2(len(vectors[0]))
    index.add(vectors)

    return index, docs