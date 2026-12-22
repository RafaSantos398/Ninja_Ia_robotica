# Plantão no laboratório

## Introdução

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

**Antes de abrir o código, o que você faria primeiro?** Pegaria o suporte que está ao lado do robô ou seguiria direto para o almoxarifado? Escolha uma opção e pense em como ela afeta a primeira viagem.

Nesta atividade, você vai construir um agente que decide como cumprir essa missão. Ao final, você deverá conseguir conectar as ferramentas do robô ao agente, explicar o ciclo ReAct e identificar uma observação que influenciou uma decisão.

## Da busca com a aiGymInsper ao ReAct

Lembra de como a gente começava um problema de busca na disciplina? Antes de escolher entre busca em largura e A*, precisávamos definir como representar um estado, quais ações geravam novos estados e como reconhecer que a meta tinha sido alcançada.

Vamos aplicar essas mesmas perguntas ao robô. Suponha que ele esteja na base com o inventário vazio. Entre os estados que `successors()` poderia gerar na aiGymInsper, vamos considerar dois.

- Em um deles, o robô continua na base e carrega o suporte.
- Em outro, o robô está no almoxarifado com o inventário vazio.

O algoritmo de busca pode explorar as duas possibilidades sem mover o robô. Já no nosso laboratório, quando o agente executa `recolher("suporte")` com sucesso, o suporte passa a ocupar um espaço. Se o robô for buscar o sensor em seguida, vai precisar liberar esse espaço antes da coleta.

### Quem escolhe a próxima ação?

Na busca em largura, o algoritmo expande primeiro os nós de menor profundidade. No A*, o custo acumulado e uma estimativa do custo restante orientam a escolha. Aqui, um **modelo de linguagem** (LLM, na sigla em inglês), o Gemini, recebe a missão, as descrições das ferramentas e o histórico da execução. A cada rodada, ele pode solicitar uma ferramenta ou apresentar uma resposta final.

O **ReAct** combina raciocínio e ação (*reasoning* e *acting*). O agente usa as informações disponíveis para escolher uma ação, recebe o resultado como observação e pode rever sua próxima decisão. O **LangChain** é o framework que coordena esse ciclo. Ele encaminha a solicitação à função Python correspondente e devolve o resultado ao modelo.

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

Quando o modelo envia uma resposta final, o ciclo termina. Para saber se a missão deu certo, o programa ainda precisa consultar `concluida()`. Durante a execução, compare o relato do agente com as entregas registradas pelo simulador.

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
