from langgraph.graph import StateGraph, END
from nodes.intentclas import intentclas_node
from nodes.calculator import calculator_node
from nodes.translate import translator_node

graph = StateGraph(dict)

graph.add_node("intent_classifier",intentclas_node)
graph.add_node("calculator", calculator_node)
graph.add_node("translator", translator_node)

graph.set_entry_point("intent_classifier")

graph.add_conditional_edges(
    "intent_classifier",
    lambda state: state["intent"],  
    {
        "calculate": "calculator",
        "translate": "translator"
    },
)

graph.add_edge("calculator", END)
graph.add_edge("translator", END)

graph = graph.compile()