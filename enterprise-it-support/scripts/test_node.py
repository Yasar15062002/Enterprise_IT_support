from app.graph.intent_node import intent_node

state = {
    "question":"Reset my password"
}

print(
    intent_node(state)
)
