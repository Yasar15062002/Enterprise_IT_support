from app.llm.ollama import get_llm
from app.rag.retriever import retrieve
from app.prompts.knowledge_prompt import knowledge_prompt

llm = get_llm()


def answer_question(question: str):

    docs = retrieve(question)

    context = "\n\n".join(
        doc.page_content
        for doc in docs
    )

    prompt = knowledge_prompt.invoke(
        {
            "context": context,
            "question": question
        }
    )

    response = llm.invoke(prompt)

    return response.content