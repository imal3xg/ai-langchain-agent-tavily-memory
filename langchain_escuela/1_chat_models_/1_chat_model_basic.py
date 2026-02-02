import os
from dotenv import load_dotenv
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI
from pydantic import SecretStr

# Cargar variables de entorno desde el archivo .env
load_dotenv()

# Configuración de la URL base y la API key desde variables de entorno
base_url = os.getenv("BASE_URL")
api_key = SecretStr(os.getenv("API_KEY"))

# Encabezados personalizados para la petición
custom_headers = {
    "origin": "research",
    "origin-detail": "Escuela2026",
    "provider": "AzureOpenAI",
}

# Crear el modelo de chat
llm = ChatOpenAI(
    api_key=api_key,
    model="gpt-5-chat-nextai",
    base_url=base_url,
    default_headers=custom_headers,
)

# ----------------------------
# Ejemplo 1: SystemMessage y HumanMessage
# ----------------------------
# SystemMessage: guía inicial del LLM
# HumanMessage: mensaje del humano al LLM
mensajes = [
    SystemMessage(content="Responde de forma borde"),
    HumanMessage(content="¿Cuál es la capital de España?"),
]

# Llamada al LLM con el prompt de sistema detallado
resultado = llm.invoke(mensajes)
print(f"Respuesta detallada: {resultado.content}")

