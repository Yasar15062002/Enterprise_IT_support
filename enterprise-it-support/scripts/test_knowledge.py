from app.agents.knowledge_agent import answer_question

while True:

    question = input("\nQuestion: ")

    if question.lower() == "exit":
        break

    print("\nAnswer:\n")

    print(answer_question(question))