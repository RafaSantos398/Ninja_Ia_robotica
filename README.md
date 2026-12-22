# Plantão no laboratório

**Inteligência Artificial e Robótica · Insper**

Atividade prática por [RafaSantos398](https://github.com/RafaSantos398) · 2 horas, incluindo 10 minutos de margem

Um sensor ocupa os dois espaços de carga do robô. A amostra precisa viajar com um suporte. Como decidir o que buscar primeiro? Você vai conectar um laboratório em Python ao Gemini com LangChain, observar o ciclo ReAct e comparar as decisões do agente com a busca em largura da aiGymInsper.

## Por onde começar?

**Você está na versão dos alunos.** Comece pela [instalação](docs/instalacao.md) e use [respostas.md](respostas.md) durante a aula. Para ver a referência, consulte a [branch main](https://github.com/RafaSantos398/Ninja_Ia_robotica/tree/main).

## Roteiro da aula

Você vai editar apenas [ferramentas.py](robo-laboratorio/ferramentas.py) e [agente.py](robo-laboratorio/agente.py). Os testes e o primeiro experimento funcionam sem chave.

| Etapa | O que você vai fazer | Tempo |
|---|---|---:|
| [1. Instalação](docs/instalacao.md) | Preparar o ambiente e testar o simulador | 15 min |
| [2. Introdução](docs/introducao.md) | Revisitar o aspirador e conhecer a missão | 10 min |
| [3. Conceitos](docs/conceitos.md) | Chamar uma ferramenta manualmente | 15 min |
| [4. Exercícios](docs/exercicios.md) | Construir o agente e passar nos 21 testes | 35 min |
| [5. Experimentos](docs/experimentos.md) | Comparar duas missões e justificar os resultados | 35 min |
| Margem | Resolver imprevistos de instalação ou API | 10 min |
| **Total** | **110 minutos de atividade + 10 de margem** | **120 min** |

[O que entregar e como será avaliado](docs/experimentos.md#o-que-entregar)

<details>
<summary>Como executar a solução completa depois dos exercícios</summary>

Salve seu trabalho antes de trocar de branch. Se estiver usando o ZIP dos alunos, abra o ZIP da solução em outra pasta.

## Execução rápida da solução

Se ainda não tem o projeto, [clone o repositório](docs/instalacao.md) e entre na pasta `Ninja_Ia_robotica`.

Use a branch `main`, Python 3.12 e uma [chave do Gemini](https://aistudio.google.com/apikey). A partir da raiz do repositório, escolha o seu sistema. Se já instalou as dependências e configurou a chave, rode apenas o último comando dentro de `robo-laboratorio`.

<details>
<summary><strong>Windows · PowerShell</strong></summary>

```powershell
cd robo-laboratorio
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
if (!(Test-Path .env)) { Copy-Item .env.example .env }
notepad .env
```

Preencha `GOOGLE_API_KEY=`, salve e inicie o agente.

```powershell
.\.venv\Scripts\python.exe main.py
```

</details>

<details>
<summary><strong>Linux ou macOS</strong></summary>

```bash
cd robo-laboratorio
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
test -f .env || cp .env.example .env
```

Abra `.env` no editor, preencha `GOOGLE_API_KEY=`, salve e inicie o agente.

```bash
.venv/bin/python main.py
```

</details>

Pressione **Enter** para aceitar a missão. Confira os depósitos e procure `Entregas (2/2)` no resumo. As chamadas ao Gemini podem gerar custos. Não compartilhe a chave. [Ajuda com Python, instalação e API](docs/instalacao.md).

</details>
