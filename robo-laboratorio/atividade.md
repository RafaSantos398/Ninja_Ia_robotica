# Plantão no laboratório

A equipe de análise aguarda dois materiais. O robô começa na base, com dois espaços livres. Ele se move diretamente entre a base, o almoxarifado, a câmara fria e a bancada de análise. O suporte representa a refrigeração durante o transporte.

> Prepare a bancada de análise: entregue uma amostra refrigerada e um sensor óptico. Use os equipamentos necessários e respeite as condições de transporte.

Ao final, você deverá conectar ferramentas, explicar o ciclo ReAct e justificar uma decisão observável com evidências do simulador.

## Da percepção à ação

ReAct é um padrão de interação. O modelo interpreta a missão e as observações disponíveis, escolhe uma ação com argumentos e recebe uma nova observação. O LangChain é o framework que coordena essa repetição. Quando o modelo responde sem pedir ferramentas, o ciclo termina. O programa também pode interrompê-lo por limite ou erro. Não há treinamento por reforço.

O agente combina o modelo, as instruções e as ferramentas. O ambiente é o laboratório em Python. Consultas são formas de percepção. Mover, recolher e depositar alteram o ambiente quando válidos. O modelo conhece o que aparece nas mensagens, sem acesso direto aos atributos do laboratório. O registro mostra ações e resultados, sem revelar raciocínio privado.

Por exemplo, se a ficha indicar peso 2 e o estado mostrar apenas um espaço livre, que ação você reconsideraria? Uma recusa também é uma observação. Ela informa o que impede a operação e preserva o estado anterior.

## Roteiro de 120 minutos

| Tempo | Trabalho | Como conferir |
|---|---|---|
| 0–15 min | Siga o README e rode os dois comandos sem chave. Localize o estado inicial e as falhas esperadas. | Explique a diferença entre posição do robô e localização de um item. |
| 15–35 min | Complete apenas `cabe` em laboratorio.py. Considere carga atual, peso adicional e capacidade. | Rode a suíte. O limite exato deve ser aceito e o excesso recusado. |
| 35–55 min | Implemente `consultar_item` em ferramentas.py. Use o decorador, a assinatura tipada e uma descrição com os nomes aceitos. Delegue a consulta ao laboratório. | Execute a verificação abaixo para sensor e depois para um nome inexistente. |
| 55–80 min | Em agente.py, registre as cinco ferramentas da mesma instância e escreva as instruções. Oriente a consultar dados, agir uma vez por rodada, adaptar-se a recusas e conferir entregas antes de relatar. | Revise se as instruções deixam o modelo escolher a ordem das viagens. |
| 80–105 min | Execute a missão padrão e depois repita acrescentando “Entregue o sensor antes da amostra”. Se essa já foi a ordem, peça a ordem inversa. | Compare a ordem dos depósitos e as entregas finais. |
| 105–120 min | Responda às perguntas com trechos dos dois registros. | Separe o que foi observado das suas interpretações. |

### Verificação da ferramenta

```bash
python -c "from laboratorio import Laboratorio; from ferramentas import criar_ferramentas; fs = {f.name:f for f in criar_ferramentas(Laboratorio())}; print(fs['consultar_item'].invoke({'item':'sensor'}))"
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

**Critérios de conclusão.** Entregue os três arquivos editados, os dez testes passando, a consulta funcionando e a análise das duas execuções. Se uma tentativa falhar, identifique a última observação útil e proponha uma correção. Não atribua sucesso sem evidência das duas entregas.
