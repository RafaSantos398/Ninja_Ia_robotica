import re
from math import ceil
from time import sleep

import httpx
import httpx2
from google.genai.errors import APIError
from langchain.agents import create_agent
from langchain.agents.middleware import wrap_model_call, wrap_tool_call
from langchain.messages import ToolMessage
from langchain_google_genai import ChatGoogleGenerativeAI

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


ESPERAS = (3, 6, 12)


def espera_por_cota(erro):
    """Respeita o prazo do Gemini sem insistir em cotas diárias ou zeradas."""
    detalhes = str(erro.details)
    if re.search(r"PerDay|per day|limit: 0\b", detalhes, re.I):
        return None
    prazo = re.search(r"(?:retryDelay\D{1,8}|retry in )(\d+(?:\.\d+)?)s", detalhes, re.I)
    if prazo:
        return ceil(float(prazo[1])) + 1
    return 61 if re.search(r"PerMinute|per minute", detalhes, re.I) else None


@wrap_model_call
def recuperar_gemini(request, handler):
    """Repete só a decisão pendente, mantendo o histórico e o laboratório."""
    for tentativa in range(len(ESPERAS) + 1):
        try:
            return handler(request)
        except Exception as erro:
            # O LangChain pode encapsular o erro original do SDK do Google.
            causa = erro.__cause__ if isinstance(erro.__cause__, APIError) else erro
            minimo = 0
            if isinstance(causa, APIError) and causa.code == 429:
                minimo = espera_por_cota(causa)
                if minimo is None or minimo > 90:
                    print("Gemini (429): verifique a cota no Google AI Studio antes de tentar novamente.")
                    raise
                motivo = "limite temporário 429"
            elif isinstance(causa, APIError) and causa.code in (500, 502, 503, 504):
                motivo = f"HTTP {causa.code}"
            elif isinstance(causa, (httpx.TimeoutException, httpx.NetworkError,
                                    httpx2.TimeoutException, httpx2.NetworkError)):
                motivo = "falha de conexão ou tempo esgotado"
            else:
                raise
            if tentativa == len(ESPERAS):
                print(f"Gemini indisponível ({motivo}). Tentativas esgotadas.")
                raise
            espera = max(minimo, ESPERAS[tentativa])
            print(f"Gemini ({motivo}). Nova tentativa em {espera}s.", flush=True)
            sleep(espera)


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
    # Uma tentativa no SDK para evitar multiplicar as repetições do middleware.
    modelo = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite", vertexai=False, timeout=40, max_retries=1,
    )
    ferramentas = criar_ferramentas(lab)
    return create_agent(
        modelo, tools=ferramentas, system_prompt=INSTRUCOES, middleware=[recuperar_gemini, uma_por_vez]
    )
