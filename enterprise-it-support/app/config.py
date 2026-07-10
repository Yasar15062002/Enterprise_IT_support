from dotenv import load_dotenv
import os

load_dotenv()

OLLAMA_MODEL = os.getenv("OLLAMA_MODEL")

EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL")

VECTOR_DB = os.getenv("VECTOR_DB")

SECRET_KEY = os.getenv("SECRET_KEY")

ALGORITHM = os.getenv("ALGORITHM")