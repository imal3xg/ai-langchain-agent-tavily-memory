import os
from dotenv import load_dotenv
from langchain.prompts import ChatPromptTemplate
from langchain.schema.output_parser import StrOutputParser
from langchain.schema.runnable import RunnableBranch
from langchain_openai import ChatOpenAI
from pydantic import SecretStr

# Cargar variables de entorno desde .env
load_dotenv()

# Crear el modelo ChatOpenAI
base_url = os.getenv("BASE_URL")
api_key = SecretStr(os.getenv("API_KEY"))
custom_headers = {
    "origin": "research",
    "origin-detail": "Escuela2026",
    "provider": "AzureOpenAI",
}

model = ChatOpenAI(
    api_key=api_key,
    model="gpt-5-chat-nextai",
    base_url=base_url,
    default_headers=custom_headers,
)

# Definir templates de prompt para diferentes tipos de feedback
positive_feedback_template = ChatPromptTemplate.from_messages(
    [
        ("system", "Eres un asistente útil."),
        ("human", "Genera una nota de agradecimiento para este feedback positivo: {feedback}."),
    ]
)

negative_feedback_template = ChatPromptTemplate.from_messages(
    [
        ("system", "Eres un asistente útil."),
        ("human", "Genera una respuesta abordando este feedback negativo: {feedback}."),
    ]
)

neutral_feedback_template = ChatPromptTemplate.from_messages(
    [
        ("system", "Eres un asistente útil."),
        ("human", "Genera una solicitud de más detalles para este feedback neutral: {feedback}."),
    ]
)

escalate_feedback_template = ChatPromptTemplate.from_messages(
    [
        ("system", "Eres un asistente útil."),
        ("human", "Genera un mensaje para escalar este feedback a un agente humano: {feedback}."),
    ]
)

# Template para clasificar el feedback
classification_template = ChatPromptTemplate.from_messages(
    [
        ("system", "Eres un asistente útil."),
        ("human", "Clasifica el sentimiento de este feedback como positivo, negativo, neutral o escalar: {feedback}."),
    ]
)

# Definir las ramas para manejar cada tipo de feedback
branches = RunnableBranch(
    (
        lambda x: "positivo" in x,
        positive_feedback_template | model | StrOutputParser(),  # Cadena para feedback positivo
    ),
    (
        lambda x: "negativo" in x,
        negative_feedback_template | model | StrOutputParser(),  # Cadena para feedback negativo
    ),
    (
        lambda x: "neutral" in x,
        neutral_feedback_template | model | StrOutputParser(),  # Cadena para feedback neutral
    ),
    escalate_feedback_template | model | StrOutputParser()  # Cadena para escalar feedback
)

# Cadena de clasificación
classification_chain = classification_template | model | StrOutputParser()

# Combinar clasificación y generación de respuesta en una sola cadena
chain = classification_chain | branches

# Ejemplo de uso con un review
# Buen comentario - "El producto es excelente. Realmente disfruté usándolo y lo encontré muy útil."
# Mal comentario - "El producto es terrible. Se rompió después de solo un uso y la calidad es muy mala."
# Comentario neutral - "El producto está bien. Funciona como se espera, pero nada excepcional."
# Por defecto - "No estoy seguro sobre el producto todavía. ¿Puedes contarme más sobre sus características y beneficios?"
review = "El producto es terrible. Se rompió después de solo un uso y la calidad es muy mala."
result = chain.invoke({"feedback": review})

# Mostrar el resultado
print(result)
