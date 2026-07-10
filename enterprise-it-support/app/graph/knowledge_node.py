from app.agents.knowledge_agent import answer_question

def knowledge_node(state):

    answer = answer_question(state["question"])

    state["answer"] = answer

    return state