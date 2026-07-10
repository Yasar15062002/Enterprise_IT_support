from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

from app.config import EMBEDDING_MODEL

import os

pdf_path = "data/docs/Enterprise_IT_Support_Knowledge_Base.pdf"

print("Current Folder:", os.getcwd())
print("PDF Exists:", os.path.exists(pdf_path))

loader = PyPDFLoader("data/docs/Enterprise_IT_Support_Knowledge_Base.pdf")
docs = loader.load()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = splitter.split_documents(docs)

embeddings = HuggingFaceEmbeddings(
    model_name=EMBEDDING_MODEL
)

db = FAISS.from_documents(
    chunks,
    embeddings
)

db.save_local("data/vectorstore")

print("✅ Vector store created successfully!")