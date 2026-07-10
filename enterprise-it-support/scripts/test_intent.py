from app.agents.intent_agent import classify_intent

while True:

    question = input("\nQuestion: ")

    if question.lower() == "exit":
        break

    print("\nIntent:")

    print(classify_intent(question))
    