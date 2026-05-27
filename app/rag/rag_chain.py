from app.retrieval.retriever import search
from app.rag.rag_pipeline import ask_llm
from app.rag.fallback import check_fallback

def rag_query(question):

    results = search(question)

    documents = results['documents'][0]

    if check_fallback(documents):
        return "I don't have enough information in the provided documents."

    context = "\n".join(documents)

    answer = ask_llm(
        context,
        question
    )

    return answer