from langchain.schema import HumanMessage, SystemMessage
from llm import llm  # Import the llm instance from llm.py
def translator_node(state:dict):
    """
    This function takes a user query, sends it to the LLM, 
    and returns the translated result result.
    """
    user_query = state["query"]
    
    # Define a system message to instruct the model
    system_msg = SystemMessage(
        content="You are a helpful translator. Perform exact translation in hinglish or based on user's query ."
    )
    
    # Define the user message with their query
    user_msg = HumanMessage(content=user_query)
    
    # Invoke the LLM
    response = llm.invoke([system_msg, user_msg])
    
    # Return the model's reply
    return {"rsult": response.content.strip()}


