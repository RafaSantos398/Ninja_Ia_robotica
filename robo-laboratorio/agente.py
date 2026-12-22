from langchain.agents import create_agent
from langchain.agents.middleware import wrap_tool_call
from langchain.messages import ToolMessage
from langchain_openai import ChatOpenAI

from ferramentas import criar_ferramentas

LIMITE = 48  # Passos do grafo, incluindo decisões e execução das ferramentas.
# TODO 3a: oriente consultas, decisões, recusas e confirmação do objetivo.
INSTRUCOES = ""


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
    # TODO 3b: use criar_ferramentas com o laboratório desta missão.
    ferramentas = []
    if not ferramentas or not INSTRUCOES.strip():
        raise NotImplementedError("Complete o TODO 3 antes de executar a missão.")
    return create_agent(
        modelo, tools=ferramentas, system_prompt=INSTRUCOES, middleware=[uma_por_vez]
    )
