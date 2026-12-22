import json
import os
from pathlib import Path

from dotenv import load_dotenv
from langgraph.errors import GraphRecursionError

from agente import LIMITE, criar_agente
from laboratorio import Laboratorio

MISSAO = ("Prepare a bancada de análise: entregue uma amostra refrigerada e um sensor óptico. "
          "Use os equipamentos necessários e respeite as condições de transporte.")


def executar(agente, missao):
    entrada = {"messages": [{"role": "user", "content": missao}]}
    for evento in agente.stream(entrada, config={"recursion_limit": LIMITE}, stream_mode="updates"):
        for bloco in evento.values():
            for msg in (bloco or {}).get("messages", []):
                if msg.type == "ai":
                    for chamada in msg.tool_calls:
                        print("Ação:", chamada["name"], json.dumps(chamada["args"], ensure_ascii=False))
                    if not msg.tool_calls:
                        print("Resposta final:", msg.text)
                elif msg.type == "tool":
                    print("Observação:", msg.content)


def main():
    load_dotenv(Path(__file__).with_name(".env"))
    lab = Laboratorio()
    print("Início:", lab.consultar_estado()["dados"])
    codigo = 1
    try:
        if not os.getenv("OPENAI_API_KEY", "").strip():
            print("Erro de configuração: preencha OPENAI_API_KEY no .env.")
        else:
            print("Missão padrão:", MISSAO)
            missao = input("Enter para aceitar ou digite outra missão: ").strip() or MISSAO
            executar(criar_agente(lab), missao)
            codigo = 0 if lab.concluida() else 3
    except GraphRecursionError:
        print("Interrupção por limite de passos.")
        codigo = 2
    except KeyboardInterrupt:
        print("Interrupção pelo usuário.")
        codigo = 130
    except Exception as erro:
        # Mensagens de provedores podem incluir dados de autenticação.
        print(f"Erro de execução ({type(erro).__name__}). Consulte o README.")
    finally:
        print("Estado final:", lab.consultar_estado()["dados"])
        print("Simulador:", "missão concluída." if lab.concluida() else "missão incompleta.")
    return codigo


if __name__ == "__main__":
    raise SystemExit(main())
