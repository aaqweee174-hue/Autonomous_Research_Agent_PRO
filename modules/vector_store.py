import faiss
import pickle
import numpy as np

def save_index(index, docs):

    faiss.write_index(index, "vector_store/faiss_index")

    with open("vector_store/docs.pkl","wb") as f:
        pickle.dump(docs,f)


def load_index():

    index = faiss.read_index("vector_store/faiss_index")

    with open("vector_store/docs.pkl","rb") as f:
        docs = pickle.load(f)

    return index, docs