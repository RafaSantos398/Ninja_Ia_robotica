# Plantão no laboratório · Respostas

**Nome:** ____________________  **Turma:** __________

Preencha durante os [experimentos](docs/experimentos.md). Use frases curtas e só os trechos necessários do terminal. Nunca inclua sua chave de API. Se uma execução falhar, marque os dados indisponíveis e explique a falha no fim.

## 1. Implementação

Resultado final dos testes (copie as últimas linhas da suíte):

```text

```

## 2. Missões

Qual material você entregaria primeiro e por quê?

Qual prioridade você pediu na segunda missão?

| Medida | Padrão | Nova prioridade | Simultânea (opcional) |
|---|---|---|---|
| Ordem das entregas e nº das chamadas | | | |
| Consultas bem-sucedidas | | | |
| Movimentos | | | |
| Coletas | | | |
| Depósitos | | | |
| Recusas | | | |
| Bloqueios | | | |
| Custo físico (movimentos + coletas + depósitos) | | | |
| Entregas confirmadas pelo simulador | | | |
| Pedido integralmente atendido? | | | |

Cole os trechos que comprovam o resultado, incluindo os depósitos na bancada.

**Missão padrão**

```text

```

**Prioridade alterada**

```text

```

## 3. Transporte simultâneo · análise obrigatória

- Capacidade mínima, cálculo e comparação com a capacidade atual:
- Como o agente deveria responder?
- Duas viagens e duas entregas atendem ao pedido? Que evidência mostra isso?
- Se executou a missão opcional, sua previsão se confirmou?

## 4. Uma decisão do agente

Use um dos registros acima. Se usou o exemplo do roteiro por indisponibilidade da API, indique isso.

| Informação anterior | Ferramenta e argumentos | Observação | Próxima ação |
|---|---|---|---|
| | | | |

- O que ajuda a explicar a próxima ação? Se houve recusa, o que mudou no estado e nas informações disponíveis?
- Que outra observação mudaria a decisão? O que faria sentido tentar nesse caso?

## 5. De volta à aiGymInsper

| Componente | Como representar o laboratório em uma busca? |
|---|---|
| Estado inicial | |
| `successors()` | |
| `is_goal()` | |
| `cost()` | |

O que acontece com o estado original ao gerar o sucessor da coleta e ao executar a coleta no simulador?

## 6. Objetivo e custo

- Qual missão custou menos? Considere se os pedidos foram atendidos e se os custos são comparáveis.
- Com a mesma meta, transições conhecidas e custo unitário, o que a busca em largura garante? O que duas execuções do ReAct permitem concluir?

**Se houve falha**, descreva o último resultado observado, a hipótese para o problema e o próximo teste que faria.

[Conferir a entrega e a rubrica](docs/experimentos.md#o-que-entregar)
