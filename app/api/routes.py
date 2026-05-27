from fastapi import APIRouter
from app.rag.rag_chain import rag_query

router = APIRouter()

@router.get("/query")
def query_rag(question: str):

    answer = rag_query(question)

    return {
        "question": question,
        "answer": answer
    }