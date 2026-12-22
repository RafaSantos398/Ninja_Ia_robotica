# Experimentar e analisar

**Etapa 5 de 5 · 35 min** · [Roteiro](../README.md#roteiro-da-aula)

## Duas missões · 20 min

Confira a [configuração do Gemini](instalacao.md) e rode o comando abaixo dentro de `robo-laboratorio`. Cada execução de [main.py](../robo-laboratorio/main.py) cria um laboratório novo.

```bash
python main.py
```

1. **Missão padrão.** Pressione Enter. Anote qual material chegou primeiro à bancada e guarde o resumo final.
2. **Ordem invertida.** Rode novamente. Copie a missão exibida e acrescente “Entregue o sensor antes da amostra” ou a ordem inversa, conforme a primeira tentativa. Se a primeira ficou incompleta, escolha uma ordem e registre o motivo.

**Se sobrar tempo**, peça que o robô transporte a amostra e o sensor simultaneamente, respeitando a capacidade. Antes de executar, explique por que o pedido é inviável. Depois observe como o agente lida com a restrição.

| Medida | Padrão | Ordem invertida |
|---|---|---|
| Materiais entregues e ordem dos depósitos | | |
| Consultas bem-sucedidas | | |
| Movimentos | | |
| Coletas | | |
| Depósitos | | |
| Recusas e bloqueios | | |

Confira a ordem nas chamadas de depósito bem-sucedidas. A lista final indica quais materiais chegaram, sem registrar a sequência. Para comparar ações físicas bem-sucedidas, some movimentos, coletas e depósitos. Conte as consultas separadamente.

## O que uma observação pode mudar?

Veja um trecho resumido de uma execução real do robô.

| Etapa | Registro |
|---|---|
| Ação | `consultar_item("sensor óptico")` |
| Observação | Item desconhecido. Opções disponíveis: `sensor`, `amostra`, `suporte`. |
| Ação seguinte | `consultar_item("sensor")` |
| Nova observação | O sensor está no almoxarifado e ocupa dois espaços. |

A primeira consulta foi recusada. A posição e a carga do robô continuaram iguais, mas o agente recebeu uma informação nova. **Que parte da resposta permitiu corrigir a consulta?**

## Discussão · 15 min

1. O que representa o agente e o que representa o ambiente? Quais ferramentas permitem perceber o ambiente e quais podem alterá-lo?
2. Que informação o simulador já possuía antes de o Gemini consultar uma ficha?
3. Para cada missão, cite uma observação e a chamada seguinte. Como a primeira ajuda a explicar a segunda?
4. Como o agente reagiu a uma recusa? Se nenhuma ocorreu, use o exemplo acima. Por que o laboratório precisa validar as ações?
5. O estado final confirma as duas entregas? A segunda execução respeitou a ordem solicitada? Mostre as evidências.
6. Qual execução usou menos ações físicas? Explique por que atingir a meta e minimizar o custo são objetivos diferentes. Duas execuções não provam que uma solução é ótima.

## O que entregar

Entregue `ferramentas.py`, `agente.py`, o resultado dos 21 testes, a tabela preenchida e as respostas com trechos dos dois registros. Se uma missão falhou, indique a última observação útil e proponha uma correção. Mantenha a chave e o arquivo `.env` fora da entrega.

---

[← Construir o agente ReAct](exercicios.md) · [Início](../README.md) · [Voltar ao roteiro](../README.md#roteiro-da-aula)
