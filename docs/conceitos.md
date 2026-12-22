# Como uma LLM usa ferramentas

**Etapa 3 de 5 · 15 min** · [Roteiro](../README.md#roteiro-da-aula)

Imagine que o Gemini respondeu com a frase “Vou até o almoxarifado buscar o sensor”. **Onde está o robô agora?**

Continua na base. Para sair dali, o programa precisa executar `lab.mover_para("almoxarifado")`.

## O que o Gemini recebe?

Uma **LLM** (*Large Language Model*) é um modelo de linguagem treinado para prever a próxima unidade de texto, chamada *token*, a partir do contexto. O Gemini recebe a missão, as instruções, as ferramentas disponíveis e o histórico da conversa. Ele pode responder em português ou pedir uma ferramenta com argumentos estruturados.

## Como uma função vira ferramenta?

Vamos reproduzir `mover_para` de [ferramentas.py](../robo-laboratorio/ferramentas.py). Na pasta `robo-laboratorio`, com a venv ativa, digite `python`. Execute os blocos Python na mesma sessão. Você não precisa de chave.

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

## Do pedido à execução

O nome *tool calling* se refere ao mecanismo pelo qual o modelo solicita uma ferramenta e fornece seus argumentos. Se o Gemini decidir buscar o sensor, o pedido pode ter esta forma simplificada.

```json
{
  "name": "mover_para",
  "args": {"local": "almoxarifado"}
}
```

Esse JSON ilustra o pedido. No interpretador, execute a chamada com `invoke` e observe quando a posição muda.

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

## Onde entra o ReAct?

No experimento, você decidiu o que pedir ao robô. Veja como essas mesmas etapas acontecem quando o agente assume a tarefa.

| No experimento manual | Na execução do agente |
|---|---|
| Você escolhe `mover_para`. | O Gemini escolhe uma das ferramentas disponíveis. |
| Você escreve `{"local": "almoxarifado"}`. | O Gemini fornece os argumentos da chamada. |
| Você executa `mover_para.invoke(pedido)`. | O LangChain localiza e executa a ferramenta solicitada. |
| Você lê o resultado no terminal. | O LangChain envia o resultado ao Gemini como uma observação. |
| Você decide o que tentar em seguida. | O Gemini usa o histórico atualizado para pedir outra ação ou responder. |

O ciclo ReAct se repete quando o agente usa a observação para decidir o que fazer em seguida.

**Depois da tentativa de ir à cozinha, o que mudou no estado do laboratório? E o que mudou nas informações disponíveis para o agente?**

Digite `exit()` para voltar ao terminal.

## Antes de continuar

- [ ] Consigo explicar o que `@tool` informa ao modelo.
- [ ] Executei os dois pedidos e conferi a posição depois da recusa.
- [ ] Sei distinguir a escolha do Gemini da execução coordenada pelo LangChain.

---

[← Do aspirador ao laboratório](introducao.md) · [Início](../README.md) · [Construir o agente ReAct →](exercicios.md)
