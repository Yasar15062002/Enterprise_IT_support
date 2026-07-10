from langchain_core.prompts import ChatPromptTemplate

rag_prompt = ChatPromptTemplate.from_template(
"""
You are an Enterprise IT Support Assistant.

Answer ONLY from the given context.

If the answer is unavailable, say:

"I couldn't find this information in the company's knowledge base."

Context:

{context}

Question:

{question}
"""
)