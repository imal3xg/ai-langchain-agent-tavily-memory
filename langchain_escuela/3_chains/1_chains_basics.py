import os
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI
from pydantic import SecretStr

# Cargar variables de entorno desde .env
load_dotenv()

base_url = os.getenv("BASE_URL")
api_key = SecretStr(os.getenv("API_KEY"))

# Cabeceras personalizadas para Azure/OpenAI compatible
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

# Prompt multimensaje con placeholders
prompt_template = ChatPromptTemplate.from_messages(
    [
        ("system", "Eres un comediante que cuenta chistes sobre {topic}."),
        ("human", "Cuéntame {joke_count} chistes."),
    ]
) 
# [
#   SystemMessage(...),
#   HumanMessage(...)
# ]

# Cadena (pipeline) usando LCEL: Prompt → Modelo → Parser de texto
chain = prompt_template | model | StrOutputParser()
# chain = prompt_template | model 

# Ejecutar la cadena
result = chain.invoke({"topic": "abogados", "joke_count": 3})

print(result)
