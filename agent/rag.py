class RAGEngine:
    def __init__(self, embeddings, vector_store):
        self.embeddings = embeddings
        self.vs = vector_store

    def retrieve(self, query: str, top_k=3):
        qvec = self.embeddings.embed(query)
        docs = self.vs.search(qvec, k=top_k)
        return "\n".join(docs)
