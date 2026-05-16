from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.runnables import RunnableLambda

from dotenv import load_dotenv

from NormalizedLog import NormalizedLog
from triage_incident import triage_incident


def main():
    log = "[14/May/2026:10:14:26 +0000] FATAL: Connection to database node db-replica-04 failed in PaymentGateway. Connection timed out after 5000ms. Retrying... failed. Error 504. System halting."
    
    
    load_dotenv()
    
    parser = PydanticOutputParser(pydantic_object=NormalizedLog) 
    format_instructions = parser.get_format_instructions()

    template = """
        You are a senior site reliability engineer. Analyze the below given error log and your output should conform to the format_description specified below.
        
        Log: {log}
        
        Format Instruction: {format_instructions}
    """
    
    prompt = PromptTemplate(
        input_variables=["log", "format_instructions"],
        template=template
    )
    
    llm = ChatGoogleGenerativeAI(
        model='gemini-3.1-flash-lite'
    )
    
    triage = RunnableLambda(triage_incident)
    
    chain =(
        prompt
        | llm
        | parser
        | triage
    )
    
    result = chain.invoke({
        "log": log,
        "format_instructions": format_instructions
    })
    
    print(result)
    
    
if __name__ == "__main__":
    main()