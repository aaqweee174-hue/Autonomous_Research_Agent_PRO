# modules/file_loader.py
def upload_file_to_docs(text: str, filename: str):
    """
    Converts uploaded text file into documents for FAISS RAG.
    Returns list of dicts: [{'content': ..., 'source': filename}]
    """
    return [{"content": text, "source": filename}]