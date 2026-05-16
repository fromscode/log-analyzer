from langchain_core.tools import tool

@tool
def search_incident_history(query: str) -> str:
    """
        This function takes an input query and searches a db for past incidents of similar SRE incidents and possible solutions
    """
    
    return "Historical fix found: When db-replica-04 fails with 504, you must restart the redis-cache."