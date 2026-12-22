import json
import os
from collections import Counter
from pathlib import Path

from dotenv import load_dotenv
from langgraph.errors import GraphRecursionError

from agente import LIMITE, criar_agente
from laboratorio import Laboratorio

MISSAO = ("Prepare a bancada de análise: entregue uma amostra refrigerada e um sensor óptico. "
          "Use os equipamentos necessários e respeite as condições de transporte.")


def formatar(valor):
    if isinstance(valor, list):
        return ", ".join(map(str, valor)) or "nenhum"
    if isinstance(valor, bool):
        return "sim" if valor else "não"
    return str(valor).replace("_", " ")


def mostrar_estado(lab):
    print(f"Posição: {formatar(lab.posicao)} | Carga: {lab.ocupada}/{lab.capacidade}")
    print("Inventário:", formatar(lab.inventario))


def observar(msg, contagem):
    if msg.status == "error":
        contagem["erros"] += 1
        print("  [BLOQUEADA]", msg.content)
        return
    resposta = json.loads(msg.content)
    if resposta["sucesso"]:
        contagem[msg.name] += 1
        print("  [OK]", resposta["mensagem"])
    else:
        contagem["recusas"] += 1
        print("  [RECUSADA]", resposta["mensagem"])
    for campo, valor in resposta["dados"].items():
        print(f"    {campo.capitalize()}: {formatar(valor)}")


def executar(agente, missao, contagem):
    entrada = {"messages": [{"role": "user", "content": missao}]}
    for evento in agente.stream(entrada, config={"recursion_limit": LIMITE}, stream_mode="updates"):
        for bloco in evento.values():
            for msg in (bloco or {}).get("messages", []):
                if msg.type == "ai":
                    for chamada in msg.tool_calls:
                        contagem["pedidos"] += 1
                        args = ", ".join(f"{k}={v!r}" for k, v in chamada["args"].items())
                        print(f"\n[{contagem['pedidos']:02}] {chamada['name']}({args})")
                    if not msg.tool_calls:
                        print("\nResposta final:", msg.text)
                elif msg.type == "tool":
                    observar(msg, contagem)


def resumo(lab, contagem):
    print("\n========== RESULTADO DA MISSÃO ==========")
    mostrar_estado(lab)
    print(f"Entregas ({len(lab.entregues)}/2): {formatar(sorted(lab.entregues))}")
    consultas = contagem["consultar_estado"] + contagem["consultar_item"]
    print(f"Consultas bem-sucedidas: {consultas}")
    print(f"Movimentos: {contagem['mover_para']} | Coletas: {contagem['recolher']} "
          f"| Depósitos: {contagem['depositar']}")
    print(f"Recusas do laboratório: {contagem['recusas']} | Bloqueios: {contagem['erros']}")
    print("Total de chamadas solicitadas:", contagem["pedidos"])
    print("Simulador:", "missão concluída." if lab.concluida() else "missão incompleta.")


def main():
    load_dotenv(Path(__file__).with_name(".env"))
    lab = Laboratorio()
    contagem = Counter()
    print("========== ROBÔ DE LABORATÓRIO ==========")
    mostrar_estado(lab)
    codigo = 1
    try:
        if not any(os.getenv(k, "").strip() for k in ("GOOGLE_API_KEY", "GEMINI_API_KEY")):
            print("Erro de configuração: preencha GOOGLE_API_KEY no .env.")
        else:
            print("Missão padrão:", MISSAO)
            missao = input("Enter para aceitar ou digite outra missão: ").strip() or MISSAO
            executar(criar_agente(lab), missao, contagem)
            codigo = 0 if lab.concluida() else 3
    except GraphRecursionError:
        print("Interrupção por limite de passos.")
        codigo = 2
    except KeyboardInterrupt:
        print("Interrupção pelo usuário.")
        codigo = 130
    except NotImplementedError:
        print("Complete os exercícios de ferramentas e agente antes da missão.")
    except Exception as erro:
        # Mensagens de provedores podem incluir dados de autenticação.
        print(f"Erro de execução ({type(erro).__name__}). Consulte o README.")
    finally:
        resumo(lab, contagem)
    return codigo


if __name__ == "__main__":
    raise SystemExit(main())
