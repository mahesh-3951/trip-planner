import faiss
import numpy as np
from rag.embedder import embed

dimension = 384
index = faiss.IndexFlatL2(dimension)
documents = []

def load_data():
    global documents
    docs = [
        "Goa has beaches like Baga, Anjuna, Calangute.",
        "Best time to visit Goa is November to February.",
        "Goa is famous for nightlife and water sports."
    ]
    vectors = embed(docs)
    index.add(np.array(vectors))
    documents.extend(docs)

def retrieve(query, k=3):
    query_vec = embed([query])
    D, I = index.search(np.array(query_vec), k)
    return [documents[i] for i in I[0]]