from app.agents.intent_agent import classify_intent


def intent_node(state):

    intent = classify_intent(
        state["question"]
    )

    state["intent"] = intent

    return state
