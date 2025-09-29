
from langchain.schema import HumanMessage, SystemMessage
from llm import llm 


def calculator_node(state:dict):
    user_query = state["query"]
    """
    This function takes a user query, sends it to the LLM, 
    and returns the calculated result.
    """
    # Define a system message to instruct the model
    system_msg = SystemMessage(
        content="You are a helpful calculator. Perform exact arithmetic based on user's query."
    )
    # Define the user message with their query
    user_msg = HumanMessage(content=user_query)
    # Invoke the LLM
    response = llm([system_msg, user_msg])
    # Return the model's reply
    return {"rsult": response.content.strip()}



