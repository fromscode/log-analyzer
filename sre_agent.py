from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from langchain_core.prompts import PromptTemplate

from dotenv import load_dotenv

from sre_tools import search_incident_history

from sys import argv

load_dotenv()

def run_investigation(issue: str):
    llm = ChatGoogleGenerativeAI(model='gemini-3.1-flash-lite')
    
    tools = [search_incident_history]
    
    agent_executor = create_agent(llm, tools, )
    
    print(f"Investigating Issue: {issue}")
    
    template = """
        You are a senior SRE engineer with 30+ years of experience. Based on the error issue you are required to investigate the log and provide an action plan.
        
        Before providing an action plan, you should always do a search of the past incidents of this incident to provide a tailored action plan.
        
        If the issue is outside the scope of SRE, then just reply politely in a sentence about how you cannot help the user with that query
        
        Issue: {issue}
    """
    
    prompt = PromptTemplate(input_variables=['issue'], template=template)
    
    result = agent_executor.invoke({"messages" : [prompt.format(issue=issue)]})
    
    return result["messages"][-1].content[0]['text']

if __name__ == "__main__":
    query = " ".join(argv[1:])
    if not query:
        quer = "404 Error"
    print(run_investigation(query))
