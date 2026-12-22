from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI

from ferramentas import criar_ferramentas
from middleware import recuperar_gemini, uma_por_vez

LIMITE = 48  # Passos do grafo, incluindo decisões e execução das ferramentas.
# TODO 3a: Defina como o agente deve conduzir a missão.
INSTRUCOES = ""


def criar_modelo():
    # O middleware controla as repetições. O SDK tenta apenas uma vez.
    return ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite", vertexai=False, timeout=40, max_retries=1,
    )


def criar_agente(lab):
    modelo = criar_modelo()
    protecoes = [recuperar_gemini, uma_por_vez]

    # TODO 3b: Disponibilize as ferramentas desta missão.
    ferramentas = []

    # TODO 3c: Devolva o agente pronto para receber a missão.
    raise NotImplementedError("Complete a montagem do agente.")
