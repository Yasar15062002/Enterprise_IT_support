from app.llm.ollama import get_llm
from app.prompts.intent_prompt import intent_prompt

llm = get_llm()


def classify_intent(question: str):

    prompt = intent_prompt.invoke(
        {
            "question": question
        }
    )

    response = llm.invoke(prompt)

    return response.content.strip()