from langchain.schema import HumanMessage, SystemMessage
from llm import llm  # Import the llm instance from llm.py

def intentclas_node(state:dict):
    user_query = state["query"]
    """
    This function takes a user query, sends it to the LLM, 
    and returns the classified intent.
    """
    system_msg = SystemMessage(
        content="You are an intent classification model. Classify the user's intent into one of the following categories: 'calculate', 'translate'."
    )
    user_msg = HumanMessage(content=user_query)
    response = llm.invoke([system_msg, user_msg])
    intent = response.content.strip().lower()
    return {"intent": intent, "query": user_query}


    
