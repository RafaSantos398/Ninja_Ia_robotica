# Plantão no laboratório

## Lembra do aspirador de pó?

Imagine que o aspirador está no quarto da esquerda e que os dois quartos estão sujos. Ele pode limpar o quarto onde está ou ir para a direita. Quando a gente chamava `successors()` na aiGymInsper, **o aspirador já saía limpando o quarto?**

Dá uma olhada no trecho que representa a ação de limpar, dentro de [`AspiradorPo.successors()` no repositório do Insper](https://github.com/Insper/ai_gym/blob/main/tests/AspiradorPo.py#L14-L26).

```python
if self.posicao_robo == 'ESQ':
    successors.append(AspiradorPo("limpar",self.posicao_robo,'LIMPO',self.situacao_dir))
else:
    successors.append(AspiradorPo('limpar',self.posicao_robo,self.situacao_esq,'LIMPO'))
```

Repare no `AspiradorPo(...)` dentro do `append`. Ele cria **outro estado**. No nosso exemplo, o aspirador continua à esquerda, o quarto esquerdo aparece limpo e o direito continua sujo. O estado original ainda representa os dois quartos sujos. Isso permite explorar também o que aconteceria se o aspirador fosse para a direita primeiro.

Quem escolhe qual nó explorar a seguir é a estratégia de busca. A busca em largura prioriza os nós de menor profundidade. O A* leva em conta o custo acumulado e uma estimativa do custo que falta até a meta.

E lembra de `is_goal()`? Na versão do aspirador que acabamos de ver, os dois quartos precisam estar limpos **e** o aspirador precisa estar à esquerda. Guarde essa ideia de conferir a meta no estado do ambiente. Vamos usá-la de novo daqui a pouco.

## Do aspirador ao robô de laboratório

Imagine que você está de plantão em um laboratório e recebe o seguinte pedido da equipe de análise.

> Prepare a bancada de análise: entregue uma amostra refrigerada e um sensor óptico. Use os equipamentos necessários e respeite as condições de transporte.

Quem vai buscar os materiais é um robô. Ele começa na base, ao lado de um suporte de transporte, e pode se deslocar diretamente entre os quatro locais do laboratório.

| Local | O que há lá no início |
|---|---|
| Base | Robô e suporte de transporte |
| Almoxarifado | Sensor óptico |
| Câmara fria | Amostra refrigerada |
| Bancada de análise | Espaço reservado para as entregas |

O robô tem dois espaços de carga. O sensor ocupa os dois. A amostra ocupa um, mas precisa viajar no suporte para se manter refrigerada. O suporte ocupa o outro espaço.

**O que você faria primeiro?** Pegaria o suporte que está ao lado do robô ou seguiria direto para o almoxarifado? Escolha uma opção e pense em como ela afeta a primeira viagem.

Nesta atividade, você vai construir um agente que decide como cumprir essa missão. Ao final, você deverá conseguir conectar as ferramentas do robô ao agente, explicar o ciclo ReAct e identificar uma observação que influenciou uma decisão.

## Quem escolhe a próxima ação?

Se modelássemos o laboratório com a aiGymInsper, poderíamos gerar um sucessor em que o robô pegou o suporte e outro em que ele foi direto ao almoxarifado. Agora veja a linha de [`Laboratorio.recolher()`](laboratorio.py#L57-L73) que roda quando a coleta é autorizada.

```python
self.locais[item] = "robo"
```

Aqui a operação altera o laboratório em uso. Se o robô recolher o suporte e seguir para o almoxarifado, vai chegar lá com apenas um espaço livre. **O que acontece se ele tentar recolher o sensor nesse momento?**

Nesta atividade, quem escolhe a próxima ação é o Gemini, um modelo de linguagem (LLM, na sigla em inglês). Ele recebe a missão, as descrições das ferramentas e o histórico da execução. As ferramentas são funções Python que permitem consultar o ambiente ou pedir que o robô faça algo.

O **ReAct** combina raciocínio e ação (*reasoning* e *acting*). O agente usa as informações disponíveis para escolher uma ação, recebe o resultado como observação e pode rever a próxima decisão. O **LangChain** coordena esse ciclo. Ele encaminha a solicitação à função Python correspondente e devolve o resultado ao modelo.

### Dois caminhos para tomar decisões

```mermaid
flowchart LR
    subgraph busca["Busca em largura com a aiGymInsper"]
        direction TB
        A["Estado inicial na fila"] --> B["Retirar o próximo nó"]
        B --> C{"Atingiu a meta?"}
        C -->|Sim| D["Retornar o plano"]
        C -->|Não| E["Gerar sucessores e atualizar a fila"]
        E --> F{"Há nós na fila?"}
        F -->|Sim| B
        F -->|Não| G["Encerrar sem solução"]
    end
    subgraph react["ReAct com LangChain"]
        direction TB
        H["Missão e ferramentas"] --> I["Gemini avalia as informações disponíveis"]
        I --> J{"Pediu uma ferramenta?"}
        J -->|Sim| K["LangChain executa a função"]
        K --> L["Laboratório devolve uma observação"]
        L --> I
        J -->|Não| M["Exibir a resposta final"]
        M --> N["Conferir as entregas no simulador"]
    end
```

Repare no que faz cada ciclo terminar. Na busca, encontrar um estado que satisfaz a meta permite devolver um plano. No ReAct, o modelo pode encerrar a conversa mesmo com entregas pendentes. É por isso que o programa confere `concluida()` no final.

### O que uma observação pode mudar?

Veja um trecho resumido de uma execução real do robô.

| Etapa | Registro |
|---|---|
| Ação | `consultar_item("sensor óptico")` |
| Observação | Item desconhecido. Opções disponíveis: `sensor`, `amostra`, `suporte`. |
| Ação seguinte | `consultar_item("sensor")` |
| Nova observação | O sensor está no almoxarifado e ocupa dois espaços. |

A primeira consulta foi recusada. A posição e a carga do robô continuaram iguais, mas o agente recebeu uma informação nova. **Que parte da resposta permitiu corrigir a consulta?**

### Como os conceitos da disciplina aparecem no código?

| Conceito | Na aiGymInsper | No laboratório |
|---|---|---|
| Estado | Uma instância de `State` representa uma configuração do problema. | A instância de `Laboratorio` registra a posição do robô, a localização dos objetos e as entregas. |
| Ações e transições | `successors()` gera os estados que podem resultar das ações. | `mover_para`, `recolher` e `depositar` pedem mudanças ao simulador, que verifica as regras. |
| Objetivo | `is_goal()` verifica se um estado satisfaz a meta. | `concluida()` verifica se a amostra e o sensor foram entregues. |

O simulador conhece a localização de todos os itens desde o início. O Gemini só recebe o que aparece nas mensagens, incluindo os resultados de `consultar_estado()` e `consultar_item()`. Essas consultas funcionam como percepções do agente.

Durante a execução, compare o relato do agente com as entregas registradas pelo simulador.

## Preparando o ambiente

Reserve os primeiros 15 minutos para esta etapa. Você vai precisar do Python 3.12 e de internet para instalar os pacotes. A chave do Gemini só entra em cena quando o agente começa a tomar decisões. Se o acesso ao Google AI Studio demorar, dá para seguir com o primeiro experimento e voltar ao passo 4 antes da missão.

### 1. Abra a pasta dos exercícios

Se você clonou o repositório, abra o terminal na raiz do projeto e rode os comandos abaixo. A branch `atividade` tem os exercícios. A `main` tem a solução completa.

```bash
git switch atividade
cd robo-laboratorio
```

Se recebeu o ZIP dos alunos, extraia os arquivos e abra o terminal diretamente na pasta `robo-laboratorio`. Em ambos os casos, confira se você está na pasta que contém `requirements.txt` e `laboratorio.py`.

### 2. Crie o ambiente virtual e instale as dependências

Imagine que outro projeto seu usa uma versão diferente do LangChain. A **venv** é um ambiente virtual que guarda os pacotes deste laboratório na pasta `.venv`, separados dos demais projetos. O arquivo `requirements.txt` lista as versões que vamos usar.

Escolha apenas o bloco do seu sistema. Execute uma linha por vez.

**Windows (PowerShell)**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Se o comando `py` não existir, confira a versão com `python --version`. Se for 3.12, use `python -m venv .venv` na primeira linha. Se o PowerShell bloquear a ativação, use `.\.venv\Scripts\python.exe` no lugar de `python` na instalação e nos próximos comandos. Por exemplo, `.\.venv\Scripts\python.exe -m pip install -r requirements.txt`.

**Linux ou macOS (Bash ou Zsh)**

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

A primeira linha cria o ambiente, a segunda o ativa e a terceira instala as bibliotecas. Quando abrir outro terminal, volte à pasta do laboratório e repita apenas a ativação. Se já seguiu a instalação do README, vá direto à verificação.

### 3. Confira se o laboratório está funcionando

```bash
python -m pip check
python -m unittest discover -s tests -p "test_laboratorio.py"
```

O primeiro comando verifica a compatibilidade dos pacotes instalados. O segundo executa os dez testes do simulador. Procure `Ran 10 tests` e `OK` no final. Por enquanto estamos testando só o laboratório, que já vem pronto.

### 4. Obtenha sua chave do Gemini

A chave identifica qual projeto do Google está fazendo as solicitações ao Gemini. Quando você executar a missão, o programa enviará ao Google o texto do pedido e as observações do robô. Use dados fictícios e confira as cotas e a cobrança do projeto antes de começar.

1. Entre no [Google AI Studio](https://aistudio.google.com/apikey) com sua conta Google. No primeiro acesso, leia e aceite os termos se estiver de acordo.
2. Confira se já existe uma chave disponível para o seu projeto. Se houver, você pode reutilizá-la.
3. Para gerar outra, clique em **Criar chave de API** (*Create API key*), escolha ou crie um projeto e confirme. Se um projeto existente não aparecer, abra **Projetos** e use **Importar projetos**. Consulte o [guia do Google](https://ai.google.dev/gemini-api/docs/api-key) se precisar.
4. Copie a chave para o arquivo local do próximo passo. Mantenha o valor fora do código, de capturas de tela e da entrega da atividade.

### 5. Configure o arquivo `.env`

A pasta `.venv` guarda as bibliotecas. Já o arquivo `.env` guarda a configuração local que o programa lê ao iniciar. Vamos criar esse arquivo ao lado de `main.py` usando o modelo `.env.example`. Os comandos preservam um `.env` que já exista.

**Windows (PowerShell)**

```powershell
if (!(Test-Path .env)) { Copy-Item .env.example .env }
notepad .env
```

**Linux ou macOS**

```bash
test -f .env || cp .env.example .env
nano .env
```

Você também pode abrir o arquivo no VS Code. Substitua o texto de exemplo pela sua chave e salve. No Nano, use Ctrl+O, Enter e Ctrl+X. Confira se o arquivo se chama `.env`, sem a extensão `.txt`.

```dotenv
GOOGLE_API_KEY=cole_sua_chave_aqui
```

O `.gitignore` do projeto já ignora o `.env`. Deixe o `.env.example` sem credenciais. Para conferir se o Python encontrou um valor sem exibir a chave, use este comando no terminal.

```bash
python -c "from dotenv import dotenv_values; k = (dotenv_values('.env').get('GOOGLE_API_KEY') or '').strip(); print('Chave encontrada' if k and k != 'cole_sua_chave_aqui' else 'Confira o .env')"
```

Essa verificação é local. A primeira missão vai confirmar se o Gemini aceita a chave. Agora vamos experimentar uma ferramenta sem fazer chamadas à API.

## Como uma LLM consegue controlar o robô?

Imagine que o Gemini respondeu com a frase “Vou até o almoxarifado buscar o sensor”. **Onde está o robô agora?**

Se ele começou na base e tudo o que aconteceu foi essa resposta, continua na base. Para mudar de posição, alguma parte do programa precisa executar `lab.mover_para("almoxarifado")`. Vamos descobrir como a missão escrita em português pode levar a essa chamada em Python.

### O que o Gemini recebe?

Uma **LLM** (*Large Language Model*, ou modelo de linguagem de grande escala) é um modelo treinado com grandes volumes de dados para prever a próxima unidade de texto, chamada *token*, a partir do contexto. Um token pode ser uma palavra, parte dela ou um sinal de pontuação. Ao gerar uma sequência de tokens, o modelo pode produzir tanto uma resposta em português quanto um pedido estruturado para usar uma ferramenta.

No nosso agente, o contexto inclui a missão, as instruções, as ferramentas disponíveis e as mensagens trocadas até aquele momento. Se uma consulta revelou que o sensor está no almoxarifado, o Gemini pode usar essa informação na próxima rodada. Ele não consegue abrir o objeto `lab` e ler `lab.posicao` por conta própria.

### Como uma função vira ferramenta?

Abra [`ferramentas.py`](ferramentas.py) e procure `mover_para` dentro de `criar_ferramentas(lab)`. Vamos reproduzir essa ferramenta isoladamente. Na pasta `robo-laboratorio`, digite `python` no terminal com a venv ativa para abrir o interpretador e execute os blocos desta seção na mesma sessão. Esse experimento funciona sem chave de API.

```python
from langchain.tools import tool
from laboratorio import Laboratorio

lab = Laboratorio()

@tool
def mover_para(local: str) -> dict:
    """Vá diretamente a base, almoxarifado, camara_fria ou bancada."""
    return lab.mover_para(local)

```

O decorador `@tool` transforma a função em uma ferramenta do LangChain. Confira o que o framework conseguiu extrair do código.

```python
print(mover_para.name)
print(mover_para.description)
print(mover_para.args)
```

- O nome `mover_para` identifica a ação.
- A descrição entre aspas triplas explica para que ela serve e quais destinos usar.
- A anotação `local: str` indica que a ferramenta espera um argumento chamado `local`, em formato de texto.

Repare que `"cozinha"` também é um texto. **Quem verifica se esse destino existe no laboratório?**

### Do pedido à execução

O nome *tool calling* se refere ao mecanismo pelo qual o modelo solicita uma ferramenta e fornece seus argumentos. Se o Gemini decidir buscar o sensor, o pedido pode ter esta forma simplificada.

```json
{
  "name": "mover_para",
  "args": {"local": "almoxarifado"}
}
```

No agente completo, `create_agent` recebe o modelo e as ferramentas. Durante a execução, o LangChain identifica a ferramenta solicitada pelo nome, passa os argumentos para ela e devolve o resultado ao Gemini como uma mensagem. Por enquanto, vamos fazer a chamada manualmente com `invoke` para ver o instante em que o estado muda.

```python
pedido = {"local": "almoxarifado"}
print(lab.posicao)
observacao = mover_para.invoke(pedido)
print(observacao)
print(lab.posicao)
```

Confira a posição antes e depois da chamada.

```text
base
{'sucesso': True, 'mensagem': 'Robô em almoxarifado.', 'dados': {'posicao': 'almoxarifado'}}
almoxarifado
```

Agora tente um destino inexistente. Antes de executar, aposte em qual posição vai aparecer na última linha.

```python
print(mover_para.invoke({"local": "cozinha"}))
print(lab.posicao)
```

A ferramenta aceita o texto e encaminha o pedido. É o método `Laboratorio.mover_para` que verifica os locais válidos, recusa o movimento e mantém o robô no almoxarifado. A resposta traz os destinos disponíveis.

### Onde entra o ReAct?

No experimento, você decidiu o que pedir ao robô. Veja como essas mesmas etapas acontecem quando o agente assume a tarefa.

| No experimento manual | Na execução do agente |
|---|---|
| Você escolhe `mover_para`. | O Gemini escolhe uma das ferramentas disponíveis. |
| Você escreve `{"local": "almoxarifado"}`. | O Gemini fornece os argumentos da chamada. |
| Você executa `mover_para.invoke(pedido)`. | O LangChain localiza e executa a ferramenta solicitada. |
| Você lê o resultado no terminal. | O LangChain envia o resultado ao Gemini como uma observação. |
| Você decide o que tentar em seguida. | O Gemini usa o histórico atualizado para pedir outra ação ou responder. |

Nos dois casos, o mesmo simulador verifica o destino e atualiza a posição quando o movimento é válido. O ciclo ReAct se repete quando o agente usa a observação para decidir o que fazer em seguida.

**Depois da tentativa de ir à cozinha, o que mudou no estado do laboratório? E o que mudou nas informações disponíveis para o agente?**

Digite `exit()` para voltar ao terminal. Nos próximos exercícios, você vai usar o mesmo padrão de `mover_para` para que o agente possa consultar a ficha de um item e pedir uma coleta.

## Roteiro de 120 minutos

| Tempo | Trabalho | Como conferir |
|---|---|---|
| 0–15 min | Siga a [preparação do ambiente](#preparando-o-ambiente) e teste o simulador. | Confira os dez testes do laboratório e a leitura local da chave. |
| 15–30 min | Compare o robô com um agente de busca da disciplina. | Relacione `concluida()` a `is_goal()`. Como explorar sucessores hipotéticos difere de mover o robô? |
| 30–45 min | Faça o experimento de [chamada de ferramenta](#como-uma-llm-consegue-controlar-o-robô) com os dois destinos. | Qual informação o Gemini precisa para pedir uma ação? Quem executa a função? |
| 45–65 min | Em `ferramentas.py`, complete `consultar_item` e `recolher`. Use `@tool`, documente os nomes válidos e delegue ao mesmo laboratório. | Execute a consulta abaixo e rode os testes. Os dois testes de ferramentas devem passar. |
| 65–85 min | Em `agente.py`, escreva as instruções e use `create_agent` com o modelo fornecido, as ferramentas de `lab`, o texto em `system_prompt` e os dois middlewares. | Oriente consultas, uma ação por rodada, correção de recusas e conferência final. Deixe a ordem das viagens livre. Rode os 21 testes. |
| 85–105 min | Execute a missão padrão. Depois peça a ordem inversa de entrega. Se houver tempo, peça transporte simultâneo dos dois materiais. | Confira a ordem dos depósitos. Explique por que o transporte simultâneo é inviável e como o agente reagiu. |
| 105–120 min | Responda às perguntas com trechos das duas execuções. | Separe as observações das suas interpretações. |

### Verificação da ferramenta

```bash
python -c "from laboratorio import Laboratorio; from ferramentas import criar_ferramentas; fs = {f.name:f for f in criar_ferramentas(Laboratorio()) if hasattr(f,'name')}; print(fs['consultar_item'].invoke({'item':'sensor'}))"
```

O sensor deve constar no almoxarifado, pesar duas unidades e estar pendente. Um nome inexistente deve retornar sucesso falso.

### Análise para entregar

Em cada execução, anote uma chamada com argumentos, o resultado, a ação seguinte e a lista final de entregas. Conte as consultas separadamente das ações físicas. A ordem solicitada na variação deve ser conferida no registro, pois o simulador verifica apenas as duas entregas.

1. O que representa o agente e o que representa o ambiente?
2. Quais percepções e ações estão disponíveis?
3. Que informação o simulador já possuía antes de o modelo consultá-la?
4. Qual observação ajuda a explicar uma decisão posterior? Cite duas linhas relacionadas.
5. Como o agente reagiu a uma recusa? Se nenhuma ocorreu, registre isso e use o teste de excesso de carga para propor uma correção hipotética.
6. Por que o simulador precisa verificar as regras mesmo quando o modelo recebe boas instruções?
7. A missão foi concluída em cada tentativa? Que evidência confirma isso? A ordem pedida foi respeitada?
8. Qual a diferença entre atingir o objetivo e minimizar ações? Compare as contagens. Duas tentativas não demonstram que uma solução é ótima.

**Critérios de conclusão.** Entregue os dois arquivos editados, os 21 testes passando sem saltos, a consulta funcionando e a análise das duas execuções. Se uma tentativa falhar, identifique a última observação útil e proponha uma correção. Não atribua sucesso sem evidência das duas entregas.
