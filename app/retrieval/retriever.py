from app.retrieval.vectorstore import collection

def search(query, n_results=5):

    results = collection.query(
        query_texts=[query],
        n_results=n_results
    )

    return results