from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from dotenv import load_dotenv

from sre_tools import search_incident_history

load_dotenv()

def run_investigation(issue: str):
    llm = ChatGoogleGenerativeAI(model='gemini-3.1-flash-lite')
    
    tools = [search_incident_history]
    
    agent_executor = create_agent(llm, tools)
    
    print(f"Investigating Issue: {issue} ----]n")
    
    result = agent_executor.invoke({
        'messages': [{"role": "user", "content": f"You are a senior SRE engineer. Investigate this issue and provide an action plan: {issue}"}]
    })
    
    return result["messages"][-1].content[0]['text']

if __name__ == "__main__":
    print(run_investigation("Payment Gateway is throwing a 504 error on db-replica-04"))
