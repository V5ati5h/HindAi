import faiss
import numpy as np

class VectorStore:
    def __init__(self, dim=384): # Default to 384 for MiniLM
        self.index = faiss.IndexFlatL2(dim)
        self.docs = []

    def add(self, vectors, texts):
        # Ensure vectors are numpy array of float32
        if not isinstance(vectors, np.ndarray):
            vectors = np.array(vectors).astype("float32")
        else:
            vectors = vectors.astype("float32")
            
        self.index.add(vectors)
        self.docs.extend(texts)

    def search(self, vector, k=3):
        distances, idx = self.index.search(np.array([vector]).astype("float32"), k)
        # Handle cases where we have fewer docs than k or index returns -1
        results = []
        for i in idx[0]:
            if i != -1 and i < len(self.docs):
                results.append(self.docs[i])
        return results
