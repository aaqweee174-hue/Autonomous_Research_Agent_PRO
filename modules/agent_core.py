from modules.hybrid_search import hybrid_search
from modules.llm_engine import generate_answer

def run_agent(query, docs, faiss_index):

    local_docs = hybrid_search(query, docs, faiss_index)

    context = "\n".join(local_docs)

    answer = generate_answer(query, context)

    return answer, local_docs, []