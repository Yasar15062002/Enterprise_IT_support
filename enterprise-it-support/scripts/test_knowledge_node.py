from app.graph.knowledge_node import knowledge_node

state = {
    "question": "How do I reset my password?",
    "intent": "PASSWORD_RESET",
    "answer": ""
}

result = knowledge_node(state)

print("\nFinal State\n")

print(result)