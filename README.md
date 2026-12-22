# Plantão no laboratório

**Inteligência Artificial e Robótica · ReAct com LangChain e Gemini · 2 horas**

Um robô tem dois espaços de carga. O sensor ocupa os dois. A amostra precisa viajar com um suporte. Como organizar as entregas se o robô só descobre onde estão os materiais ao consultar o laboratório?

## Escolha seu caminho

- **Quero ver o robô funcionando.** Fique na branch `main` e siga [Instalar e executar](docs/instalacao.md). Com o ambiente pronto, rode `python main.py` dentro de `robo-laboratorio` e pressione Enter.
- **Quero construir o agente.** Comece pela [etapa 1](docs/instalacao.md) na branch `atividade`. Você vai completar duas ferramentas, conectar o Gemini ao laboratório e explicar como uma observação mudou uma decisão.

Você precisa de Python 3.12 e conhecimentos básicos de Python e busca. Os testes e o primeiro experimento funcionam sem chave. As missões usam a API do Gemini e podem gerar custos.

## Roteiro da aula

| Etapa | O que você vai fazer | Tempo |
|---|---|---:|
| [1. Instalação](docs/instalacao.md) | Preparar o ambiente e testar o simulador | 15 min |
| [2. Introdução](docs/introducao.md) | Comparar o aspirador da aiGymInsper com o robô | 15 min |
| [3. Conceitos](docs/conceitos.md) | Chamar uma ferramenta manualmente | 15 min |
| [4. Exercícios](docs/exercicios.md) | Implementar ferramentas e montar o agente | 40 min |
| [5. Experimentos](docs/experimentos.md) | Comparar duas missões e justificar os resultados | 35 min |

[Ver o código do laboratório](robo-laboratorio/) · [Consultar os critérios de entrega](docs/experimentos.md#o-que-entregar)

Dificuldades com a chave ou a API? Consulte o fim do [guia de instalação](docs/instalacao.md).
