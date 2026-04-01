from langchain_ollama import ChatOllama

def get_llm():
    return ChatOllama(
        model="tinyllama",
        temperature=0.7
    )