# Ejercicio: Agente con Tool Tavily y Memoria

## Objetivo

Crear un **agente ReAct** que utilice una **herramienta externa (Tavily)** para obtener información en tiempo real y pueda **recordar la conversación anterior** mediante una memoria simple basada en lista. Además, podrán añadir funcionalidades complementarias como clasificación de resultados o ejecución paralela de tareas.

---

## Requerimientos del ejercicio

### 1. Crear un agente con Tool Tavily
- Implementar un agente ReAct que use la **Tool de Tavily** para responder consultas del usuario.
- El agente debe decidir cuándo usar la Tool y devolver la información obtenida (o responder sin usarla).
- Usar un **prompt funcional** que guíe al agente en razonamiento y acción (o deja del default).

---

### 2. Agregar memoria simple
- Crear una **lista en Python** llamada `history` para almacenar:
  - La pregunta del usuario
  - La respuesta del agente
- Pasar el contenido de `history` al prompt en cada nueva consulta para que el agente tenga contexto.
- Formato recomendado para el contexto:

```
User: <pregunta del usuario>
Agent: <respuesta del agente>
```

---

### 3. Clasificación de resultados (opcional)
- Añadir lógica para **clasificar las respuestas obtenidas** de la Tool.
  - Ejemplo: separar resultados en categorías como “precio”, “características”, “opiniones”.
- Esta clasificación puede hacerse con **branching condicional** usando `RunnableBranch` o simples condicionales en Python.

---

### 4. Ejecución paralela (opcional)
- Ejecutar múltiples consultas al mismo tiempo o diferentes análisis sobre la información obtenida.
- Esto puede implementarse con `RunnableParallel` o con threads básicos de Python.
- Combinar los resultados en un **resumen coherente** para presentar al usuario.

---

### 5. Presentación final
- Probar el agente con **2-3 consultas de ejemplo**.
- Mostrar cómo el agente **usa la Tool** y cómo **recuerda la conversación** gracias a la lista `history`.
- Si implementaron clasificación o paralelismo, mostrar también cómo funciona.
- Preparar una **demostración clara y concisa** del flujo de información.

---

## Recomendaciones
- Mantener la memoria limitada a unas pocas interacciones para no saturar el prompt.
- Comentar el código para explicar el flujo de información.
- Organizar el código en **bloques claros**: definición de Tool, agente, memoria, ejecución y pruebas.

---

## Bonus (para quienes terminen rápido)
- Añadir varias Tools al agente.