from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from langchain_core.prompts import PromptTemplate

from get_weather import get_weather
from sre_tools import search_incident_history

from sys import argv

from dotenv import load_dotenv

def agent(query: str):
    load_dotenv()
    
    template = """
        You are an AI agent with two capabilites:
        1. Decoding Site Reliablity issues using a database of server incidents history and your personal experience
        2. Finding weather
        
        If the user requests anything outside the scope of these two capabilities, simply answer that you cannot entertain that request.
        User query: {query}
    """
    
    tools = [search_incident_history, get_weather]
    llm = ChatGoogleGenerativeAI(model='gemini-3.1-flash-lite')
    agent = create_agent(llm, tools)
    
    result = agent.invoke({
        "messages": [PromptTemplate(input_variables=["query"], template=template).format(query=query)]
    })
    
    return result["messages"][-1].content[0]['text']


if __name__ == "__main__":
    print(agent(" ".join(argv[1:])))
    