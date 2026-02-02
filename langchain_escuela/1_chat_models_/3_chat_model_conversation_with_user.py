import os
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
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

# Historial de chat
chat_history = []  # Se usa una lista para almacenar los mensajes

# Mensaje de sistema inicial (opcional)
system_message = SystemMessage(content="Eres un asistente de IA útil.")
chat_history.append(system_message)  # Agregar mensaje de sistema al historial

# Bucle de chat
while True:
    query = input("Tú: ")
    if query.lower() == "exit":
        break
    chat_history.append(HumanMessage(content=query))  # Agregar mensaje del usuario

    # Obtener respuesta del AI usando el historial completo
    resultado = llm.invoke(chat_history)
    respuesta = resultado.content
    chat_history.append(AIMessage(content=respuesta))  # Agregar mensaje del AI

    print(f"AI: {respuesta}")
    print(f"Historial actual: {chat_history}")

# Mostrar historial completo al final
print("---- Historial de mensajes ----")
print(chat_history)
