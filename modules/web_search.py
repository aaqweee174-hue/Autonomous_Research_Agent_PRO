from tavily import TavilyClient
import os
from dotenv import load_dotenv

load_dotenv()

client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

def search_web(query):

    results = client.search(
        query=query,
        search_depth="advanced",
        max_results=5
    )

    docs = []

    for r in results["results"]:
        docs.append(r["content"])

    return docs