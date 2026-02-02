from dotenv import load_dotenv
from langchain.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from pydantic import SecretStr
import os

# Cargar variables de entorno desde .env
load_dotenv()

# Obtener credenciales y endpoint desde .env
base_url = os.getenv("BASE_URL")
api_key = SecretStr(os.getenv("API_KEY"))

# Cabeceras personalizadas (no cambiar)
custom_headers = {
    "origin": "research",
    "origin-detail": "Escuela2026",
    "provider": "AzureOpenAI",
}

# Inicializar el modelo de chat
model = ChatOpenAI(
    api_key=api_key,
    model="gpt-5-chat-nextai",
    base_url=base_url,
    default_headers=custom_headers,
)

# ============================
# PARTE 1: Prompt desde plantilla
# ============================

print("----- Prompt desde plantilla -----")

template = "Cuéntame un chiste sobre {topic}."
prompt_template = ChatPromptTemplate.from_template(template)

prompt = prompt_template.invoke({"topic": "gatos"})
result = model.invoke(prompt)
print(result.content)

# ============================
# PARTE 2: Plantilla con múltiples variables
# ============================

print("\n----- Prompt con múltiples variables -----\n")

template_multiple = """Eres un asistente útil.
Humano: Cuéntame una historia {adjective} corta sobre un(a) {animal}.
Asistente:"""

prompt_multiple = ChatPromptTemplate.from_template(template_multiple)
prompt = prompt_multiple.invoke({"adjective": "graciosa", "animal": "panda"})

result = model.invoke(prompt)
print(result.content)

# ============================
# PARTE 3: Prompt con mensajes System/Human usando tuplas
# ============================

print("\n----- Prompt con mensajes System y Human (tuplas) -----\n")

messages = [
    ("system", "Eres un comediante que cuenta chistes sobre {topic}."),
    ("human", "Cuéntame {joke_count} chistes."),
]

prompt_template = ChatPromptTemplate.from_messages(messages)
prompt = prompt_template.invoke({"topic": "abogados", "joke_count": 3})

result = model.invoke(prompt)
print(result.content)
