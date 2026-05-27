from rank_bm25 import BM25Okapi
from app.retrieval.retriever import search

documents = []

def bm25_search(query):

    tokenized_docs = [doc.split() for doc in documents]

    bm25 = BM25Okapi(tokenized_docs)

    scores = bm25.get_scores(query.split())

    return scores

def hybrid_search(query):

    vector_results = search(query)

    keyword_results = bm25_search(query)

    return {
        "vector": vector_results,
        "keyword": keyword_results
    }