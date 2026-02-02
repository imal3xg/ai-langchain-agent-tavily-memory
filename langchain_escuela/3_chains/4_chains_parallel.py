from dotenv import load_dotenv
from langchain.prompts import ChatPromptTemplate
from langchain.schema.output_parser import StrOutputParser
from langchain.schema.runnable import RunnableParallel, RunnableLambda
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

# Plantilla de prompt principal
prompt_template = ChatPromptTemplate.from_messages(
    [
        ("system", "Eres un experto en reseñas de productos."),
        ("human", "Lista las principales características del producto {product_name}."),
    ]
)

# Función para analizar ventajas
def analyze_pros(features):
    pros_template = ChatPromptTemplate.from_messages(
        [
            ("system", "Eres un experto en reseñas de productos."),
            ("human", "Dadas estas características: {features}, lista las ventajas de estas características."),
        ]
    )
    return pros_template.format_prompt(features=features)

# Función para analizar desventajas
def analyze_cons(features):
    cons_template = ChatPromptTemplate.from_messages(
        [
            ("system", "Eres un experto en reseñas de productos."),
            ("human", "Dadas estas características: {features}, lista las desventajas de estas características."),
        ]
    )
    return cons_template.format_prompt(features=features)

# Combinar ventajas y desventajas en una reseña final
def combine_pros_cons(pros, cons):
    return f"Ventajas:\n{pros}\n\nDesventajas:\n{cons}"

# Crear ramas para ventajas y desventajas
pros_branch_chain = RunnableLambda(lambda x: analyze_pros(x)) | model | StrOutputParser()
cons_branch_chain = RunnableLambda(lambda x: analyze_cons(x)) | model | StrOutputParser()

# Crear la cadena combinada usando LCEL
chain = (
    prompt_template
    | model
    | StrOutputParser()
    | RunnableParallel(branches={"pros": pros_branch_chain, "cons": cons_branch_chain})
    | RunnableLambda(lambda x: combine_pros_cons(x["branches"]["pros"], x["branches"]["cons"]))
)

# Ejecutar la cadena
result = chain.invoke({"product_name": "MacBook Pro"})

# Mostrar resultado
print(result)



"""
DIAGRAMA GENERAL DE LA CHAIN CON PARALLEL
=======================================

Entrada:
--------
{"product_name": "MacBook Pro"}

Flujo:
------

(dict)
  |
  v
┌──────────────────────────────┐
│ ChatPromptTemplate           │
│ "Lista las características"  │
└──────────────────────────────┘
  |
  v
(ChatPromptValue)
  |
  v
┌──────────────────────────────┐
│ ChatOpenAI (model)           │
│ Genera características       │
└──────────────────────────────┘
  |
  v
(AIMessage)
  |
  v
┌──────────────────────────────┐
│ StrOutputParser              │
│ Extrae texto plano           │
└──────────────────────────────┘
  |
  v
(str = "features del producto")
  |
  v
┌──────────────────────────────────────────────────────┐
│ RunnableParallel                                     │
│                                                      │
│        MISMA ENTRADA A VARIAS RAMAS                   │
│                                                      │
│        ┌───────────────┐    ┌───────────────┐       │
│        │ rama PROS     │    │ rama CONS     │       │
│        │               │    │               │       │
│        │ features ---> │    │ features ---> │       │
│        │ LLM           │    │ LLM           │       │
│        │ ventajas      │    │ desventajas   │       │
│        └───────────────┘    └───────────────┘       │
│                                                      │
└──────────────────────────────────────────────────────┘
  |
  v
{
  "branches": {
      "pros": "<texto ventajas>",
      "cons": "<texto desventajas>"
  }
}
  |
  v
┌──────────────────────────────┐
│ combine_pros_cons             │
│ Une pros + cons               │
└──────────────────────────────┘
  |
  v
(str final)
"""