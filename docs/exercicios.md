# Construir o agente ReAct

**Etapa 4 de 5 · 40 min** · [Roteiro](../README.md#roteiro-da-aula)

Trabalhe na branch `atividade` ou no ZIP dos alunos. Abra a pasta `robo-laboratorio`. Você só vai editar [ferramentas.py](../robo-laboratorio/ferramentas.py) e [agente.py](../robo-laboratorio/agente.py). Os testes usam respostas controladas do Gemini e funcionam sem chave.

## 1. Onde está o sensor? · 10 min

Em `ferramentas.py`, localize o `TODO 1`. Implemente `consultar_item` para que o agente possa descobrir a localização, o peso e as regras de transporte de um objeto.

- Use `@tool` e mantenha a assinatura tipada.
- Escreva uma descrição que ajude o modelo a saber quando consultar a ficha e quais nomes usar.
- Devolva a resposta do laboratório, inclusive quando o item for desconhecido.

<details>
<summary>Dica para começar</summary>

Compare com `mover_para`. Onde está a descrição que o LangChain fornece ao modelo? Qual método de `lab` já sabe consultar a ficha?

</details>

Rode apenas o teste desta ferramenta.

```bash
python -m unittest discover -s tests -p "test_agente.py" -k test_consultar_item
```

Você deve ver um teste passando. Ele compara a ferramenta com o simulador para os três objetos e um nome inexistente.

## 2. Como pegar um objeto? · 10 min

No `TODO 2`, transforme `recolher` em uma ferramenta. Descreva o que ela faz e encaminhe o pedido para o laboratório que recebeu em `criar_ferramentas(lab)`. As regras de capacidade, localização e transporte já estão em [laboratorio.py](../robo-laboratorio/laboratorio.py).

<details>
<summary>A coleta funcionou, mas o inventário continua vazio?</summary>

Se você criar outro `Laboratorio()` dentro da ferramenta, o robô que recolheu o sensor será diferente daquele que consultou o estado. Verifique se todas as ferramentas usam o mesmo `lab`.

</details>

```bash
python -m unittest discover -s tests -p "test_agente.py" -k TestFerramentas
```

Os dois testes devem passar. O segundo usa as cinco ferramentas para consultar, buscar e entregar o sensor.

## 3. Quem decide a próxima ação? · 20 min

Abra `agente.py`. A função `criar_modelo()` já configura o Gemini 3.5 Flash-Lite, que aceita chamadas de ferramentas. Complete os três pontos marcados.

1. **TODO 3a.** Escreva `INSTRUCOES`. Oriente o agente a consultar o ambiente, pedir uma ação de cada vez, usar as observações, corrigir recusas e conferir as entregas antes de responder. Deixe a ordem das viagens em aberto.
2. **TODO 3b.** Obtenha as cinco ferramentas para o laboratório desta missão.
3. **TODO 3c.** Substitua a exceção pelo retorno de [`create_agent`](https://docs.langchain.com/oss/python/langchain/agents). Conecte o modelo, as ferramentas, as instruções e as proteções fornecidas.

<details>
<summary>Quais argumentos devo passar?</summary>

Passe `modelo` primeiro. Use `tools` para as ferramentas, `system_prompt` para as instruções e `middleware` para `protecoes`. O arquivo [middleware.py](../robo-laboratorio/middleware.py) recupera chamadas interrompidas e impede ações simultâneas.

</details>

## Confira antes de usar a API

```bash
python -m unittest discover -s tests -v
```

Procure **21 testes passando, sem testes ignorados**. Se aparecer `skipped`, confira se `INSTRUCOES` foi preenchida. A suíte verifica a integração. A próxima etapa mostra como o Gemini interpreta o que você escreveu.

---

[← Como uma LLM usa ferramentas](conceitos.md) · [Início](../README.md) · [Experimentar e analisar →](experimentos.md)
