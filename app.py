import streamlit as st

from modules.agent import run_agent
from modules.retriever import load_documents, build_faiss_index
from modules.confidence_score import confidence

st.title("Autonomous Research Agent PRO")

docs = load_documents()
faiss_index, docs = build_faiss_index(docs)

query = st.text_input("Ask research question")

if st.button("Research"):

    answer, local, web = run_agent(query, docs, faiss_index)

    st.subheader("Answer")
    st.write(answer)

    st.subheader("Local Sources")

    for d in local:
        st.write(d[:200])

    st.subheader("Web Sources")

    for d in web:
        st.write(d[:200])

    st.subheader("Confidence Score")
    st.write(confidence())