from langgraph.graph import StateGraph, END

from app.graph.state import AgentState

from app.graph.intent_node import intent_node
from app.graph.knowledge_node import knowledge_node
from app.graph.ticket_node import ticket_node


builder = StateGraph(AgentState)

builder.add_node("intent", intent_node)

builder.add_node("knowledge", knowledge_node)

builder.add_node("ticket", ticket_node)

builder.set_entry_point("intent")

builder.add_edge(
    "intent",
    "knowledge"
)


def router(state):

    if "couldn't find" in state["answer"].lower():

        return "ticket"

    return END


builder.add_conditional_edges(

    "knowledge",

    router,

    {
        "ticket": "ticket",

        END: END
    }

)

builder.add_edge(
    "ticket",
    END
)

graph = builder.compile()