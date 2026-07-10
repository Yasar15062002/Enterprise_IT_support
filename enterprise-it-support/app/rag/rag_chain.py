from app.llm.ollama import get_llm
from app.rag.retriever import retrieve
from app.prompts.rag_prompt import rag_prompt

llm = get_llm()


def ask_rag(question: str):

    docs = retrieve(question)

    context = "\n\n".join(
        doc.page_content
        for doc in docs
    )

    prompt = rag_prompt.invoke({
        "context": context,
        "question": question
    })

    response = llm.invoke(prompt)

    return response.content