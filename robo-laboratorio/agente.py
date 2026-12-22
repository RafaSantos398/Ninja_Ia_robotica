from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

from ferramentas import criar_ferramentas

LIMITE = 48  # Passos do grafo, incluindo decisões e execução das ferramentas.
INSTRUCOES = """
Você controla o robô do laboratório. Consulte o estado e as fichas dos itens
para descobrir localização, peso e condições. Organize as viagens conforme
a missão e a capacidade. Faça uma chamada por vez e use cada resultado
para decidir. Se houver recusa, corrija a causa antes de repetir.
Só contam entregas na bancada. Confira o estado antes de encerrar.
Responda em português com um relato breve das entregas e pendências
observadas, sem expor raciocínio interno. Se a missão for inviável, informe.
"""


def criar_agente(lab):
    modelo = ChatOpenAI(model="gpt-4.1-mini", temperature=0, timeout=40, max_retries=1)
    ferramentas = criar_ferramentas(lab)
    return create_agent(modelo, tools=ferramentas, system_prompt=INSTRUCOES)
