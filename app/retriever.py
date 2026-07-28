from app.vector_store import vector_store


class Retriever:

    def __init__(self, k: int = 8):
        self.k = k

    def retrieve(self, query: str):
        """
        Returns documents along with similarity scores.
        """
        return vector_store.similarity_search_with_score(
            query=query,
            k=self.k
        )


# Create a global retriever instance
retriever = Retriever(k=8)


def retrieve_documents(query: str):
    """
    Helper function used by LangGraph.
    """
    return retriever.retrieve(query)