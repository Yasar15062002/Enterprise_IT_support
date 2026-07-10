from dotenv import load_dotenv
import os

load_dotenv()

print("OLLAMA_MODEL =", os.getenv("OLLAMA_MODEL"))
print("EMBEDDING_MODEL =", os.getenv("EMBEDDING_MODEL"))