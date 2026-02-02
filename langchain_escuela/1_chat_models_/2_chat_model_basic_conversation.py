import os
from dotenv import load_dotenv
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_openai import AzureChatOpenAI
from langchain_openai import ChatOpenAI
from pydantic import SecretStr

# Load environment variables from .env
load_dotenv()

base_url = os.getenv("BASE_URL")
api_key = SecretStr(os.getenv("API_KEY"))
custom_headers = {
        "origin": "research",
        "origin-detail": "Escuela2026",
        "provider": "AzureOpenAI",
    }

llm = ChatOpenAI(
    api_key=api_key,
    model="gpt-5-chat-nextai",
    base_url=base_url,
    default_headers=custom_headers,
)

# ChatMessages:
messages = [
    SystemMessage(content="Eres un asistente muy inteligente."),
    HumanMessage(content="Cual es la capital de España?"),
    AIMessage(content="La capital de España es Madrid."),
    HumanMessage(content="Y la de Portugal?"),
]

# Invocamos al llm con la lista de mensajes
result = llm.invoke(messages)
print('\n')
print(f"Respuesta a la conversación: {result.content}")
