import os
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch

from langchain_core.messages import HumanMessage, AIMessage
from langchain.agents import create_react_agent, AgentExecutor
from langchain import hub


# Cargar .env
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

if not OPENAI_API_KEY:
    raise RuntimeError("Falta OPENAI_API_KEY en el .env")
if not TAVILY_API_KEY:
    raise RuntimeError("Falta TAVILY_API_KEY en el .env")


# LLM + Tool
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

tavily_tool = TavilySearch(max_results=5)
tools = [tavily_tool]


# Prompt ReAct oficial
# Este prompt ya incluye el formato ReAct correcto
prompt = hub.pull("hwchase17/react")


# Agente + Executor
agent = create_react_agent(llm, tools, prompt)

agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=False,
    handle_parsing_errors=True,
    max_iterations=6,
)


# Memoria simple: lista history
chat_history = []


def run_turn(user_text: str) -> str:
    """1 turno: pasa input al agente + guarda memoria en lista."""

    history_text = ""
    for m in chat_history:
        if isinstance(m, HumanMessage):
            history_text += f"User: {m.content}\n"
        else:
            history_text += f"Agent: {m.content}\n"

    # Inyectamos history al input para que el agente tenga contexto
    full_input = (
        f"Contexto de conversación previa:\n{history_text}\n"
        f"Pregunta actual: {user_text}"
    )

    result = agent_executor.invoke({"input": full_input})
    answer = result["output"]

    # Guardar memoria
    chat_history.append(HumanMessage(content=user_text))
    chat_history.append(AIMessage(content=answer))

    # Limitar memoria a los últimos 3 turnos (6 mensajes)
    if len(chat_history) > 6:
        chat_history[:] = chat_history[-6:]

    return answer

# ----------------------------
if __name__ == "__main__":
    print("Agente Tavily + Memoria (escribe 'salir' para terminar)\n")

    while True:
        user_text = input("User: ").strip()
        if user_text.lower() in ("salir", "exit", "quit"):
            break

        answer = run_turn(user_text)
        print(f"\nAgent: {answer}\n")
