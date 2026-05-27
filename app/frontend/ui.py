import streamlit as st
from app.rag.rag_chain import rag_query

st.title("Placement Intelligence RAG")

query = st.text_input(
    "Ask your question"
)

if query:

    response = rag_query(query)

    st.write(response)