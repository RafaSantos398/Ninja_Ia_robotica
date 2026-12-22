from langchain.agents import create_agent
from langchain.agents.middleware import wrap_tool_call
from langchain.messages import ToolMessage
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


@wrap_tool_call
def uma_por_vez(request, handler):
    """Recusa o lote inteiro antes que qualquer ferramenta altere o robô."""
    ultima = request.state["messages"][-1]
    if len(ultima.tool_calls) > 1:
        return ToolMessage(
            content="Lote recusado. Envie uma única ação e aguarde a observação.",
            tool_call_id=request.tool_call["id"],
            name=request.tool_call["name"],
            status="error",
        )
    return handler(request)


def criar_agente(lab):
    modelo = ChatOpenAI(
        model="gpt-4.1-mini", temperature=0, timeout=40, max_retries=1,
        model_kwargs={"parallel_tool_calls": False},
    )
    ferramentas = criar_ferramentas(lab)
    return create_agent(
        modelo, tools=ferramentas, system_prompt=INSTRUCOES, middleware=[uma_por_vez]
    )
