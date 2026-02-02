from dotenv import load_dotenv
from langchain import hub
from langchain.agents import (
    AgentExecutor,
    create_react_agent,
)
from langchain_core.tools import Tool
from langchain_openai import ChatOpenAI
from pydantic import SecretStr

# Cargar variables de entorno desde el archivo .env
load_dotenv()


# Función simple que devuelve la hora actual
def get_current_time(*args, **kwargs):
    """Devuelve la hora actual en formato H:MM AM/PM."""
    import datetime  # Importamos datetime para obtener la hora actual

    now = datetime.datetime.now()  # Obtenemos la hora actual
    return now.strftime("%I:%M %p")  # Formato H:MM AM/PM


# Lista de herramientas disponibles para el agente
tools = [
    Tool(
        name="Time",  # Nombre de la herramienta
        func=get_current_time,  # Función que ejecuta la herramienta
        description="Útil cuando necesites saber la hora actual",  # Descripción
    ),
]

# Cargar prompt ReAct desde LangChain Hub
# ReAct = Razonamiento + Acción
# https://smith.langchain.com/hub/hwchase17/react
prompt = hub.pull("hwchase17/react")
print(f"Agent prompt: {prompt}")

# Inicializar modelo ChatOpenAI
import os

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

# Crear agente ReAct usando create_react_agent
agent = create_react_agent(
    llm=llm,
    tools=tools,
    prompt=prompt,
    stop_sequence=True,
)

# Crear un ejecutor del agente con herramientas
agent_executor = AgentExecutor.from_agent_and_tools(
    agent=agent,
    tools=tools,
    verbose=True,
)

# Ejecutar el agente con una pregunta de prueba
response = agent_executor.invoke({"input": "¿Qué hora es?"})

# Mostrar la respuesta del agente
print("response:", response)
