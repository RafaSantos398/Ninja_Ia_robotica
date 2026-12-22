# Robô de laboratório • ReAct em duas horas

Um robô precisa abastecer uma bancada sem violar as condições de transporte. O objetivo é conectar ferramentas a um agente e explicar uma decisão com base no registro de execução. Leia [a atividade](atividade.md) antes de começar.

A branch `main` contém o projeto completo. Para fazer os exercícios, use `git switch atividade`. No Git, salve seu trabalho antes de trocar de branch. Os comandos abaixo partem de `robo-laboratorio`.

## Preparação

Use Python 3.12 (testado com CPython 3.12.16), terminal e internet para instalar os pacotes. No PowerShell, com o inicializador Python instalado, execute uma vez

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
if (!(Test-Path .env)) { Copy-Item .env.example .env }
```

No Linux ou macOS, use

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
test -f .env || cp .env.example .env
```

Nos comandos seguintes, no Windows substitua `python` por `.\.venv\Scripts\python.exe` ou ative o ambiente com `.\.venv\Scripts\Activate.ps1`.

## Primeiro contato sem chave

```bash
python -m unittest discover -s tests -v
python -c "from laboratorio import Laboratorio; print(Laboratorio().consultar_estado())"
```

Na `main`, os 21 testes devem passar. No início da `atividade`, dois testes apontam as ferramentas pendentes e nove aguardam as instruções do agente. Confira a base, a carga zero e a lista vazia de entregas.

## Missão com modelo

Na versão completa ou após os exercícios, edite o arquivo local `.env` e preencha `GOOGLE_API_KEY=` com sua [chave de API](https://aistudio.google.com/apikey). Não compartilhe esse arquivo. Cada rodada do modelo pode gerar custos. Confira o acesso e a cota do modelo no Google AI Studio. A variável GEMINI_API_KEY também é aceita. O texto da missão e as observações são enviados ao Google Gemini. Use apenas dados fictícios.

```bash
python main.py
```

Pressione Enter para aceitar a missão padrão ou escreva uma variação. Cada execução começa do zero. Exemplo ilustrativo de uma consulta possível

```text
Ação: consultar_item {"item": "sensor"}
Observação: {"sucesso": true, "mensagem": "Ficha do item.", "dados": {"item": "sensor", "local": "almoxarifado", "peso": 2, "entregue": false, "transporte": "Sensor óptico. Pode ser depositado em qualquer local."}}
```

Compare a resposta com a última linha do simulador. Códigos de saída 0 (conclusão normal com entregas), 3 (resposta sem ambas as entregas), 2 (limite), 1 (erro) e 130 (interrupção manual).

## Como funciona

- `laboratorio.py` guarda o estado e valida cada operação. A posição de um item a bordo é `robo`. Inventário e carga são calculados a partir das localizações.
- `ferramentas.py` expõe cinco operações com descrições e argumentos tipados. As funções capturam o mesmo laboratório.
- `agente.py` usa [create_agent](https://docs.langchain.com/oss/python/langchain/agents) e [ChatGoogleGenerativeAI](https://docs.langchain.com/oss/python/integrations/chat/google_generative_ai). Escolhemos Gemini 3.5 Flash-Lite pelo suporte nativo a chamadas estruturadas de ferramentas. O limite de 48 passos do grafo inclui etapas do modelo e das ferramentas.
- `middleware.py` recupera chamadas temporariamente indisponíveis e bloqueia lotes de ações.
- `main.py` cria uma instância por missão, acompanha [atualizações do agente](https://docs.langchain.com/oss/python/langchain/streaming) e consulta o simulador para verificar o resultado.

## Se algo der errado

- Se `py` não existir, instale o Python 3.12 ou use o caminho do interpretador no lugar de `py -3.12`. Se o PowerShell bloquear a ativação, use diretamente o executável da pasta Scripts.
- Para ModuleNotFoundError, reinstale os requisitos com o mesmo Python usado para executar o programa.
- Para erros de autenticação, confira se o arquivo está ao lado de main.py, sem extensão .txt. Uma variável já exportada tem precedência. Confira também o acesso ao modelo.
- Para erros de cota (429), confira cota e saldo antes de repetir. Para falhas de conexão, verifique a rede. Para limite de passos, procure uma recusa repetida no registro e revise as instruções.
