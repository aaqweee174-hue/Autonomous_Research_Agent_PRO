import streamlit as st
from modules.agent_core import run_agent
from modules.retriever import load_documents, build_faiss_index
from modules.confidence_score import confidence
from modules.file_loader import upload_file_to_docs  # NEW: file upload feature

st.set_page_config(page_title="Autonomous Research Agent PRO", layout="wide")
st.title("Autonomous Research Agent PRO")

# -----------------------------
# 1️⃣ Upload Knowledge File
# -----------------------------
uploaded_file = st.file_uploader("Upload Knowledge File (.txt)", type=["txt"])

if uploaded_file:
    file_text = uploaded_file.read().decode("utf-8")
    st.success(f"File '{uploaded_file.name}' uploaded successfully!")
    # Add uploaded text to documents list
    docs = upload_file_to_docs(file_text, uploaded_file.name)
else:
    # Load existing documents
    docs = load_documents()

# -----------------------------
# 2️⃣ Build FAISS Index
# -----------------------------
faiss_index, docs = build_faiss_index(docs)

# -----------------------------
# 3️⃣ Ask Research Question
# -----------------------------
query = st.text_input("Ask research question:")

if st.button("Research") and query:
    # Run Agent
    answer, local_sources, web_sources = run_agent(query, docs, faiss_index)

    # -----------------------------
    # 4️⃣ Display Answer
    # -----------------------------
    st.subheader("Answer")
    st.write(answer)

    st.subheader("Local Sources")
    if local_sources:
        for doc in local_sources:
            st.write(f"📄 {doc[:200]}...")
    else:
        st.write("No local sources found.")

    st.subheader("Web Sources")
    if web_sources:
        for doc in web_sources:
            st.write(f"🌐 {doc[:200]}...")
    else:
        st.write("Web sources not available (API required).")

    st.subheader("Confidence Score")
    st.write(confidence())