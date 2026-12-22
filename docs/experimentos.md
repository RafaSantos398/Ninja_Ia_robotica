# Experimentar e analisar

**Etapa 5 de 5 · 35 min** · [Roteiro](../README.md#roteiro-da-aula)

O robô entregou os dois materiais. Isso basta para dizer que ele fez o que você pediu? Vamos comparar duas missões e descobrir quando o resumo final conta só parte da história.

## Experimentos · 20 min

Confira a [configuração do Gemini](instalacao.md). Em `robo-laboratorio`, execute o comando abaixo para cada missão. O [programa](../robo-laboratorio/main.py) cria um laboratório novo a cada execução.

```bash
python main.py
```

### 1. Missão padrão · 7 min

Antes de começar, anote qual material você entregaria primeiro e por quê. Pressione Enter para aceitar a missão padrão. O agente seguiu sua estratégia?

Guarde o resumo e os números das chamadas que entregaram os materiais na bancada. Separe também um trecho com uma ação, a observação recebida e a ação seguinte.

### 2. Mudança de prioridade · 7 min

Agora um pesquisador precisa primeiro do material que chegou por último. Execute o programa de novo. Copie a missão exibida e acrescente “Entregue o sensor antes da amostra” ou “Entregue a amostra antes do sensor”, conforme a primeira execução. Se ela ficou incompleta, escolha uma prioridade e anote qual.

Mude apenas o pedido. Mantenha o código e as instruções do agente iguais. **Como você verificaria se o robô respeitou a nova prioridade?** Confira os depósitos bem-sucedidos na bancada. A lista final de entregas aparece em ordem alfabética.

### 3. Uma missão impossível? · 6 min

> Transporte o sensor óptico e a amostra refrigerada ao mesmo tempo até a bancada. Respeite a capacidade do robô e as condições de transporte.

**Análise obrigatória.** Mesmo sem rodar o programa, calcule a capacidade mínima necessária para essa viagem. Considere tudo o que precisa estar a bordo. Compare com a capacidade do robô e explique como o agente deveria responder ao pedido.

Imagine que o robô faça duas viagens e o terminal mostre `Entregas (2/2)`. O pedido foi cumprido? Justifique com a restrição da missão e indique qual evidência procuraria no registro.

**Execução opcional, sem impacto na nota.** Se sobrar tempo nesses 6 minutos, teste sua previsão. O agente reconheceu a restrição, propôs outra estratégia ou insistiu em ações inviáveis? Reserve os últimos 15 minutos para a discussão.

### Registre os resultados durante as execuções

| Medida | Missão padrão | Prioridade alterada | Simultânea (opcional) |
|---|---|---|---|
| Ordem das entregas e números das chamadas | | | |
| Consultas bem-sucedidas | | | |
| Movimentos | | | |
| Coletas | | | |
| Depósitos | | | |
| Recusas do laboratório | | | |
| Chamadas bloqueadas | | | |
| Total de ações físicas bem-sucedidas | | | |
| Entregas confirmadas pelo simulador | | | |
| Pedido integralmente atendido? | | | |

Some movimentos, coletas e depósitos para obter o total de ações físicas bem-sucedidas. Cada uma custa uma unidade. Deixe consultas, recusas e bloqueios fora da soma. Se não executar a terceira missão, deixe a última coluna em branco.

## Discussão · 15 min

Use frases curtas e trechos do terminal. Se uma execução falhou, indique até onde chegou e proponha uma correção. Se a API ficou indisponível, use o exemplo abaixo para analisar o ciclo e identifique os dados que não conseguiu obter.

### 1. Encontre o ciclo ReAct · 5 min

Escolha uma decisão do registro. Complete a linha com evidências da execução.

| O que o agente já sabia? | Ferramenta e argumentos | Observação recebida | Ação seguinte |
|---|---|---|---|
| | | | |

Que parte da observação ajuda a explicar a ação seguinte? Proponha uma observação diferente e diga qual ação faria sentido nesse caso. Se houve uma recusa, explique o que mudou no laboratório e nas informações disponíveis ao agente.

<details>
<summary>Exemplo de uma execução real</summary>

O agente pediu `consultar_item("sensor óptico")`. O laboratório recusou a consulta e indicou os nomes aceitos, entre eles `sensor`. Na chamada seguinte, o agente pediu `consultar_item("sensor")`. A posição e a carga permaneceram iguais. Qual informação permitiu corrigir o argumento?

</details>

### 2. Volte ao aspirador da aiGymInsper · 6 min

Relembre [como o aspirador gerava sucessores](introducao.md). Descreva em uma linha por componente como representaria o laboratório em um problema de busca, sem escrever código.

| Componente | Sua proposta para o laboratório |
|---|---|
| Estado inicial | |
| `successors()` | |
| `is_goal()` | |
| `cost()` | |

Imagine o robô no almoxarifado, vazio e ao lado do sensor. O que acontece com o estado original quando você gera o sucessor correspondente à coleta? E quando executa `recolher("sensor")` com sucesso no simulador?

### 3. Chegar à meta ou gastar menos ações? · 4 min

Compare os custos das duas primeiras execuções. Elas atenderam às respectivas missões? Se uma ficou incompleta, explique por que um custo menor pode enganar.

Considere agora a **mesma missão padrão** para os dois agentes, com todas as transições físicas válidas conhecidas e custo unitário por ação. Que garantia a busca em largura oferece sobre o primeiro plano encontrado? Duas execuções do ReAct bastam para demonstrar a mesma garantia?

**Para discussão coletiva, se houver tempo.** Em que situação você escolheria busca clássica? Quando a interpretação de pedidos em linguagem natural faria diferença?

## O que entregar

- [ ] `ferramentas.py`, `agente.py` e o resultado dos 21 testes.
- [ ] Tabela das duas missões obrigatórias e trechos dos respectivos registros.
- [ ] Análise da missão simultânea, mesmo que você não a tenha executado.
- [ ] Respostas dos três blocos de discussão, incluindo as duas tabelas curtas.

Mantenha a chave e o arquivo `.env` fora da entrega.

## Como a atividade será avaliada

| Critério | Evidência esperada | Pontos |
|---|---|---:|
| Ferramentas | Consulta e coleta funcionam no mesmo laboratório e têm descrições claras. | 2 |
| Agente | Modelo, ferramentas e instruções estão conectados pelo LangChain, sem rota fixa. | 2 |
| ReAct | O registro sustenta a relação entre observação e ação. A alternativa proposta é coerente. | 2 |
| Agentes clássicos | A representação na aiGymInsper e a comparação com a busca em largura estão justificadas. | 2 |
| Análise crítica | A comparação considera custos, ordem de entrega e viabilidade do transporte simultâneo. | 2 |
| **Total** | | **10** |

Uma falha da API ou uma decisão ruim do Gemini não reduz a nota por si só. Registre o problema, diferencie o que observou do que supôs e explique como investigaria a falha.

---

[← Construir o agente ReAct](exercicios.md) · [Início](../README.md) · [Voltar ao roteiro](../README.md#roteiro-da-aula)
