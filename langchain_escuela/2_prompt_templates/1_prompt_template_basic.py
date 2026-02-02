# Documentación de Plantillas de Prompt:
#   https://python.langchain.com/v0.2/docs/concepts/#prompt-templates

from langchain.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage

# # PARTE 1: Crear un ChatPromptTemplate usando una cadena de plantilla
template = "Cuéntame un chiste sobre {topic}."
prompt_template = ChatPromptTemplate.from_template(template) # Convierte a humanmessage

print("----- Prompt desde Plantilla -----")
print(f'prompt: {prompt_template}')
prompt = prompt_template.invoke({"topic": "gatos"})
print(prompt)

# # PARTE 2: Prompt con Múltiples Marcadores
# template_multiple = """Eres un asistente útil.
# Human: Cuéntame una historia {adjective} sobre un {animal}.
# Assistant:"""
# prompt_multiple = ChatPromptTemplate.from_template(template_multiple)
# prompt = prompt_multiple.invoke({"adjective": "divertida", "animal": "panda"})
# print("\n----- Prompt con Múltiples Marcadores -----\n")
# print(prompt)


# PARTE 3: Prompt con Mensajes de Sistema y Humano (Usando Tuplas)
# messages = [
#     ("system", "Eres un comediante que cuenta chistes sobre {topic}."),
#     ("human", "Cuéntame {joke_count} chistes."),
# ]
# prompt_template = ChatPromptTemplate.from_messages(messages)
# prompt = prompt_template.invoke({"topic": "abogados", "joke_count": 3})
# print("\n----- Prompt con Mensajes de Sistema y Humano (Tupla) -----\n")
# print(prompt)

# # Información extra sobre la Parte 3.
# # Esto funciona:
# messages = [
#     ("system", "Eres un comediante que cuenta chistes sobre {topic}."),
#     ("human","Cuentame {joke_count} chistes")
# ]
# prompt_template = ChatPromptTemplate.from_messages(messages) # ChatPromptTemplate.from_messages() Interpreta tuplas y convierte en ChatMessages
# prompt = prompt_template.invoke({"topic": "abogados", "joke_count": 3})
# print("\n----- Prompt con Mensajes de Sistema y Humano (Tupla) -----\n")
# print(prompt)

# Esto NO funciona:
# messages = [
#     ("system", "Eres un comediante que cuenta chistes sobre {topic}."),
#     HumanMessage(content="Cuéntame {joke_count} chistes."),
# ]
# prompt_template = ChatPromptTemplate.from_messages(messages)
# prompt = prompt_template.invoke({"topic": "abogados", "joke_count": 3})
# print("\n----- Prompt con Mensajes de Sistema y Humano (Tupla) -----\n")
# print(prompt)
