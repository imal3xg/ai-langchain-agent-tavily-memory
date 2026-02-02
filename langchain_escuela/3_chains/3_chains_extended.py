from dotenv import load_dotenv
from langchain.prompts import ChatPromptTemplate
from langchain.schema.output_parser import StrOutputParser
from langchain.schema.runnable import RunnableLambda
from langchain_openai import ChatOpenAI
from pydantic import SecretStr
import os

# Cargar variables de entorno desde .env
load_dotenv()

# URL y API key desde variables de entorno
base_url = os.getenv("BASE_URL")
api_key = SecretStr(os.getenv("API_KEY"))

# Cabeceras personalizadas para Azure/OpenAI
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

# Plantilla de prompt multimensaje
prompt_template = ChatPromptTemplate.from_messages(
    [
        ("system", "Eres un comediante que cuenta chistes sobre {topic}."),
        ("human", "Cuéntame {joke_count} chistes."),
    ]
)

# Pasos adicionales de procesamiento usando RunnableLambda
uppercase_output = RunnableLambda(lambda x: x.upper())
count_words = RunnableLambda(lambda x: f"Cantidad de palabras: {len(x.split())}\n{x}")

# Crear la cadena combinada usando LCEL
chain = prompt_template | model | StrOutputParser() | uppercase_output | count_words

# Ejecutar la cadena
result = chain.invoke({"topic": "abogados", "joke_count": 3})

# Mostrar resultado
print(result)
