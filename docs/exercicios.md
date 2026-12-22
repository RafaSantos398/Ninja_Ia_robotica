# Construir o agente ReAct

**Etapa 4 de 5 · 35 min** · [Roteiro](../README.md#roteiro-da-aula)

Use a branch `atividade` ou o ZIP dos alunos. Abra o terminal em `robo-laboratorio` com a venv ativa. Você só vai editar [ferramentas.py](../robo-laboratorio/ferramentas.py) e [agente.py](../robo-laboratorio/agente.py). Nesta etapa, tudo funciona sem chave de API.

## Como acompanhar seu progresso

Na versão de exercícios, alguns testes falham de propósito. A tabela vale para a suíte completa (`python -m unittest discover -s tests -v`). Os comandos de cada exercício verificam apenas a parte indicada.

| Ponto de verificação | Passam | Falham | Ignorados |
|---|---:|---:|---:|
| Antes de editar | 10 | 2 | 9 |
| Após a consulta (1) | 11 | 1 | 9 |
| Após a coleta (2) | 12 | 0 | 9 |
| Após montar o agente (3) | 21 | 0 | 0 |

Os nove testes do agente começam a rodar quando você preenche `INSTRUCOES`. Termine os três TODOs do exercício 3 antes de avaliar o resultado final.

## 1. Onde está o sensor? · 6 min

O robô consegue consultar a própria posição. Mas como ele vai descobrir onde está o sensor ou o que precisa levar para buscar a amostra?

No **TODO 1** de `ferramentas.py`, implemente a ferramenta `consultar_item`. Ela deve receber o nome de um objeto e devolver a ficha do laboratório. Se o nome for desconhecido, preserve a resposta de recusa. Escreva uma descrição que ajude o modelo a escolher a ferramenta e a fornecer um nome válido.

Ao consultar `sensor` no início da missão, você deve encontrar um objeto de peso 2, no almoxarifado, ainda pendente de entrega.

<details>
<summary>Dica 1 · Como o LangChain reconhece a ferramenta?</summary>

Volte ao [experimento com mover_para](conceitos.md). Observe o que aparece logo acima da função e onde fica a descrição que o modelo recebe.

</details>

<details>
<summary>Dica 2 · De onde vêm os dados?</summary>

Procure em [laboratorio.py](../robo-laboratorio/laboratorio.py) o método que já reúne a localização, o peso e as condições de transporte. Como acessar esse método a partir da ferramenta?

</details>

Salve o arquivo e rode o teste da consulta.

```bash
python -m unittest discover -s tests -p "test_agente.py" -k test_consultar_item
```

Um teste deve passar. Ele verifica os três objetos e um nome inexistente. **Mesmo com o teste passando, como uma descrição vaga poderia atrapalhar o Gemini?**

## 2. O sensor ainda cabe? · 9 min

A consulta do exercício anterior não movia objetos. No **TODO 2** de `ferramentas.py`, implemente `recolher` para que o agente possa alterar o inventário. Aproveite as regras de transporte que o simulador já verifica.

<details>
<summary>Dica 1 · Quem decide se a coleta é permitida?</summary>

Compare com a ferramenta de movimento. Onde o código verifica se o destino existe? Use a mesma divisão de responsabilidades para a coleta.

</details>

<details>
<summary>Dica 2 · A coleta deu certo, mas o inventário continua vazio?</summary>

Verifique se a coleta e a consulta acessam o mesmo laboratório. Criar outra instância dentro de uma ferramenta reinicia o estado para aquela operação.

</details>

Salve, digite `python` no terminal e execute os dois blocos na mesma sessão. Primeiro, pegue o suporte e vá até o almoxarifado.

```python
from laboratorio import Laboratorio
from ferramentas import criar_ferramentas

lab = Laboratorio()
ferramentas = {f.name: f for f in criar_ferramentas(lab)}
print(ferramentas["recolher"].invoke({"item": "suporte"}))
print(ferramentas["mover_para"].invoke({"local": "almoxarifado"}))
```

**Antes de continuar, você acha que o robô consegue pegar o sensor agora?** Confira sua previsão.

```python
antes = ferramentas["consultar_estado"].invoke({})
print(ferramentas["recolher"].invoke({"item": "sensor"}))
depois = ferramentas["consultar_estado"].invoke({})
print(antes["dados"])
print(depois["dados"])
```

Explique o motivo da recusa. A posição ou o inventário mudou? Qual ação permitiria recolher o sensor na próxima tentativa?

Digite `exit()` e rode os dois testes de ferramentas no terminal.

```bash
python -m unittest discover -s tests -p "test_agente.py" -k TestFerramentas
```

Os dois devem passar. O segundo usa as cinco ferramentas para buscar e entregar o sensor.

## 3. Quem decide a próxima ação? · 20 min

Até aqui, você escolheu as ações e leu as respostas. Agora abra `agente.py` para passar essas decisões ao Gemini. A função `criar_modelo()` já configura o modelo.

### 3.1. Defina o comportamento · 7 min

O *system prompt* orienta o agente durante toda a missão. No **TODO 3a**, escreva `INSTRUCOES` com suas palavras. Use estas perguntas para revisar o texto.

- Qual é o papel do agente e como ele descobre o que há no laboratório?
- Como ele pode agir uma vez por rodada e aproveitar cada observação?
- O que deve fazer depois de uma recusa como a do exercício 2?
- Como deve verificar a meta e relatar entregas ou pendências?

Se você escrever “pegue o suporte, vá à câmara fria, recolha a amostra”, já terá escolhido parte da rota. Deixe o agente decidir a ordem das viagens.

### 3.2. Conecte as ferramentas · 4 min

No **TODO 3b**, disponibilize as cinco ferramentas para o laboratório recebido por `criar_agente`. O que aconteceria se cada uma agisse sobre uma instância diferente?

<details>
<summary>Dica · Onde as ferramentas são reunidas?</summary>

Revise as importações de `agente.py`. Qual função você usou para obter as ferramentas no experimento anterior?

</details>

### 3.3. Monte o agente e teste · 9 min

No **TODO 3c**, substitua a exceção pelo agente que o LangChain deve devolver a [main.py](../robo-laboratorio/main.py). Consulte a [documentação de create_agent](https://docs.langchain.com/oss/python/langchain/agents) e identifique qual objeto corresponde a cada parâmetro.

| Parâmetro | Finalidade |
|---|---|
| `model` | Selecionar ações e produzir a resposta final |
| `tools` | Disponibilizar as operações do laboratório |
| `system_prompt` | Orientar o comportamento durante a missão |
| `middleware` | Recuperar chamadas interrompidas e impedir ações simultâneas |

<details>
<summary>Dica 1 · O que já está pronto?</summary>

Procure os objetos disponíveis dentro de `criar_agente` e a constante definida no TODO 3a. As proteções de [middleware.py](../robo-laboratorio/middleware.py) já estão agrupadas.

</details>

<details>
<summary>Dica 2 · Quem inicia a missão?</summary>

A função que você está completando deve devolver o agente configurado. O programa principal vai iniciar a execução e acompanhar as ferramentas.

</details>

```bash
python -m unittest discover -s tests -v
```

Confira se **os 21 testes passaram sem nenhum ignorado**. Se aparecer `skipped`, verifique se você preencheu `INSTRUCOES`. Os testes usam respostas controladas. Na próxima etapa você vai observar como o Gemini interpreta suas instruções.

## Antes de continuar

- [ ] As duas ferramentas usam o mesmo laboratório.
- [ ] Minhas instruções deixam o agente escolher a ordem das viagens.
- [ ] Guardei o resultado dos 21 testes e saí do interpretador Python.

---

[← Como uma LLM usa ferramentas](conceitos.md) · [Início](../README.md) · [Experimentar e analisar →](experimentos.md)
