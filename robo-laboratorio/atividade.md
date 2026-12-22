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
| 0–15 min | Use a branch `atividade`, siga o README e execute os testes sem chave. | Os dez testes do laboratório passam. Localize os dois exercícios de ferramentas que falham. |
| 15–30 min | Compare o robô com um agente de busca da disciplina. | Relacione `concluida()` a `is_goal()`. Como explorar sucessores hipotéticos difere de mover o robô? |
| 30–45 min | Leia `consultar_estado` e `mover_para`. Observe o decorador, os tipos e a descrição. | Qual informação o Gemini precisa para pedir uma ação? Quem executa a função? |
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
