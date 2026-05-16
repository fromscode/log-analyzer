from langchain_core.tools import tool

from vector_store import main

@tool
def search_incident_history(query: str) -> str:
    """
        This tool takes takes an error and searches for past incidents of that error to get more context about the error and to be able to provide a better solution
    """
    print(f"Checking past history for {query}")
    return "\n\n".join([doc.page_content for doc in main().similarity_search(query, k=1)])

if __name__ == "__main__":
    print([doc.page_content for doc in main().similarity_search("502 Error", k=1)])
