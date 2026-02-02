import os
from dotenv import load_dotenv
from langchain.prompts import ChatPromptTemplate
from langchain.schema.runnable import RunnableLambda, RunnableSequence
from langchain_openai import ChatOpenAI
from pydantic import SecretStr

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

# Crear pasos individuales de la cadena
format_prompt = RunnableLambda(lambda x: prompt_template.format_prompt(**x)) # RunnableLambda envuelve una funcion normal para que pueda entrar en una chain
invoke_model = RunnableLambda(lambda x: model.invoke(x.to_messages()))
parse_output = RunnableLambda(lambda x: x.content)

# Encadenar los pasos en una secuencia (equivalente a LCEL)
chain = RunnableSequence(first=format_prompt, middle=[invoke_model], last=parse_output)

# Ejecutar la cadena
response = chain.invoke({"topic": "abogados", "joke_count": 3})

# Mostrar resultado
print(response)
