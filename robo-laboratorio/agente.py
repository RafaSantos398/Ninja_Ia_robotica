from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

from ferramentas import criar_ferramentas

LIMITE = 48  # Passos do grafo, incluindo decisões e execução das ferramentas.
# TODO 3a: oriente consultas, decisões, recusas e confirmação do objetivo.
INSTRUCOES = ""


def criar_agente(lab):
    modelo = ChatOpenAI(model="gpt-4.1-mini", temperature=0, timeout=40, max_retries=1)
    # TODO 3b: use criar_ferramentas com o laboratório desta missão.
    ferramentas = []
    if not ferramentas or not INSTRUCOES.strip():
        raise NotImplementedError("Complete o TODO 3 antes de executar a missão.")
    return create_agent(modelo, tools=ferramentas, system_prompt=INSTRUCOES)
