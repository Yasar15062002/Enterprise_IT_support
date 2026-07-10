from langchain_ollama import ChatOllama

from app.config import OLLAMA_MODEL

llm = ChatOllama(
    model=OLLAMA_MODEL,
    temperature=0
)

def get_llm():
    return llm
