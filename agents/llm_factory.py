import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

def get_chat_model():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("GROQ_API_KEY is missing. Add it to your .env file.")
    model_name = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
    return ChatGroq(model=model_name, temperature=0, api_key=api_key)
