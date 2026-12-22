# Do aspirador ao laboratório

**Etapa 2 de 5 · 10 min** · [Roteiro](../README.md#roteiro-da-aula)

## Lembra do aspirador de pó?

O aspirador está à esquerda e os dois quartos estão sujos. Quando a gente chamava `successors()` na aiGymInsper, **o aspirador já saía limpando o quarto?**

Dá uma olhada no trecho que representa a ação de limpar, dentro de [`AspiradorPo.successors()` no repositório do Insper](https://github.com/Insper/ai_gym/blob/main/tests/AspiradorPo.py#L14-L26).

```python
if self.posicao_robo == 'ESQ':
    successors.append(AspiradorPo("limpar",self.posicao_robo,'LIMPO',self.situacao_dir))
else:
    successors.append(AspiradorPo('limpar',self.posicao_robo,self.situacao_esq,'LIMPO'))
```

Repare no `AspiradorPo(...)` dentro do `append`. Ele cria **outro estado** com o quarto esquerdo limpo. O original continua com os dois quartos sujos, então ainda dá para explorar a alternativa de ir à direita primeiro.

A busca em largura expande primeiro os nós de menor profundidade. O A* considera o custo acumulado e uma estimativa do custo restante.

Lembra de `is_goal()`? Nesse exemplo, a meta exige os dois quartos limpos e o aspirador à esquerda.

## Do aspirador ao robô de laboratório

Agora é sua vez de assumir o plantão. A equipe de análise faz um pedido.

> Prepare a bancada de análise: entregue uma amostra refrigerada e um sensor óptico. Use os equipamentos necessários e respeite as condições de transporte.

O robô pode ir diretamente de qualquer um dos quatro locais a outro.

| Local | O que há lá no início |
|---|---|
| Base | Robô e suporte de transporte |
| Almoxarifado | Sensor óptico |
| Câmara fria | Amostra refrigerada |
| Bancada de análise | Espaço reservado para as entregas |

O robô tem dois espaços de carga. O sensor ocupa os dois. A amostra ocupa um, mas precisa viajar no suporte para se manter refrigerada. O suporte ocupa o outro espaço.

**Você pegaria o suporte agora ou iria direto ao almoxarifado?**

## Quem escolhe a próxima ação?

A busca poderia explorar as duas opções. Veja o que acontece ao executar uma coleta válida em [`Laboratorio.recolher()`](../robo-laboratorio/laboratorio.py#L57-L73).

```python
self.locais[item] = "robo"
```

A coleta altera o estado atual. **Se você pegar o suporte, ainda cabe o sensor?**

Aqui o Gemini escolhe uma ferramenta, uma função Python que permite consultar ou alterar o ambiente.

O [**ReAct**](https://react-lm.github.io/) combina raciocínio e ação. O **LangChain** executa a ferramenta solicitada e devolve o resultado ao modelo. Essa observação pode mudar a próxima decisão.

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

O Gemini pode encerrar a conversa com entregas pendentes. Qual método verifica se a missão deu certo?

### Como os conceitos da disciplina aparecem no código?

| Conceito | Na aiGymInsper | No laboratório |
|---|---|---|
| Estado | Uma instância de `State` representa uma configuração do problema. | A instância de `Laboratorio` registra a posição do robô, a localização dos objetos e as entregas. |
| Ações e transições | `successors()` gera os estados que podem resultar das ações. | `mover_para`, `recolher` e `depositar` pedem mudanças ao simulador, que verifica as regras. |
| Objetivo | `is_goal()` verifica se um estado satisfaz a meta. | `concluida()` verifica se a amostra e o sensor foram entregues. |

O simulador sabe onde estão os itens. O Gemini descobre isso por meio das consultas, que funcionam como percepções.

Na próxima etapa você vai fazer uma dessas chamadas manualmente.

## Antes de continuar

- [ ] Sei por que o sensor e a amostra exigem viagens separadas.
- [ ] Consigo explicar a diferença entre gerar um sucessor e executar uma coleta.
- [ ] Identifiquei como o simulador verifica o objetivo.

---

[← Instalar e executar](instalacao.md) · [Início](../README.md) · [Como uma LLM usa ferramentas →](conceitos.md)
