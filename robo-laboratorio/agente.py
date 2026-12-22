from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI

from ferramentas import criar_ferramentas
from middleware import recuperar_gemini, uma_por_vez

LIMITE = 48  # Passos do grafo, incluindo decisões e execução das ferramentas.
# TODO 3a: oriente a consulta de informações, o uso das observações,
# a reação a recusas e a confirmação das entregas. Evite ditar uma rota.
INSTRUCOES = ""


def criar_modelo():
    # O middleware controla as repetições. O SDK tenta apenas uma vez.
    return ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite", vertexai=False, timeout=40, max_retries=1,
    )


def criar_agente(lab):
    modelo = criar_modelo()
    protecoes = [recuperar_gemini, uma_por_vez]

    # TODO 3b: obtenha as cinco ferramentas com criar_ferramentas(lab).
    ferramentas = []

    # TODO 3c: substitua a exceção pelo retorno de create_agent.
    # Passe modelo, tools, system_prompt e middleware. Use protecoes no middleware.
    raise NotImplementedError("Complete a montagem do agente.")
