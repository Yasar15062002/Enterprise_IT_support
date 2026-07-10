from app.rag.rag_chain import ask_rag

while True:

    question = input("\nQuestion: ")

    if question.lower()=="exit":
        break

    answer = ask_rag(question)

    print("\nAnswer:\n")

    print(answer)