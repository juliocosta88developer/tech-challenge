# Como a entrega é avaliada

## As três etapas

**1. Verificação automática.** A entrega é conferida quanto ao formato e ao prazo, a sua
aplicação sobe a partir da imagem publicada e as rotas são exercitadas contra a
[`SPEC.md`](../SPEC.md) — incluindo casos de borda que a suíte pública do repositório não
cobre. Entrega que não sobe, ou que quebra requisito essencial, para aqui.

**2. Revisão do código-fonte.** O repositório indicado no `info.json` é lido e conferido
contra uma lista de requisitos. Entregas abaixo de **90% dos requisitos atendidos** não
seguem para a entrevista.

**3. Entrevista técnica.** Um code review colaborativo do seu código, como se você já fosse
do time. É onde a compreensão é medida de verdade.

## O peso de cada dimensão

| Dimensão | Peso |
| --- | --- |
| Verificação automática: suíte verde e comportamento correto nos casos de borda | 30 |
| Qualidade das correções e do código novo | 20 |
| Leitura de requisito: decisões tomadas e registradas no `DECISOES.md` | 15 |
| Perguntas de compreensão | 15 |
| Testes escritos por você | 10 |
| Processo com IA: declaração coerente com a entrega e com a entrevista | 5 |
| Documentação | 5 |

## O que pesa mais do que parece

**O `DECISOES.md`.** A especificação foi escrita como uma especificação real: majoritariamente
correta, mas com pontos omissos e possivelmente com alguma inconsistência. Isso não é
descuido, é parte do desafio. O comportamento que queremos contratar é o de quem levanta a
mão: *"a spec não diz o que fazer aqui, decidi X porque Y"*, ou *"a spec e o teste divergem
neste ponto, segui X porque Y"*.

Quem percebe e registra pontua cheio nessa dimensão. Quem faz o teste passar em silêncio, ou
segue a spec em silêncio e quebra o teste sem notar, pontua zero — nos dois casos alguma
coisa foi lida sem atenção.

**Seguir o padrão que já existe.** O módulo de Planos está completo e correto de propósito.
Formato de erro, camadas, tratamento de exceção, nomenclatura: está tudo lá. Quem inventa um
padrão novo do zero para os endpoints novos não leu o código existente — e ler código
existente é metade do trabalho no time.

## O que não pesa

**O volume de uso de IA.** Nenhum ponto é descontado por usar IA, em nenhuma intensidade. A
única penalidade é a incoerência entre a declaração, a entrega e a entrevista.

**Suíte verde, sozinha.** Ela é o esperado, não o diferencial — fazer testes passarem é
justamente a tarefa em que ferramentas de IA são mais fortes. O diferencial está nos casos de
borda, nas decisões registradas e na conversa.

**Escopo entregue além do pedido.** Não há bônus por funcionalidade extra. Há bônus por
qualidade no que foi pedido.

## Se você não terminar tudo

Entregue assim mesmo, e registre no `README.md` o que ficou de fora e por quê. Entrega
parcial bem documentada e bem explicada vale mais do que entrega completa que você não
consegue defender.

## Na entrevista

Não é caça ao erro. Falha reconhecida e bem discutida conta a favor. Se houver defeito que
você não encontrou, ele vai ser apresentado e a conversa vai ser sobre como você o analisa na
hora — raciocinar em voz alta vale pontos, mesmo sem ter achado antes.

Espere: rodar a aplicação na sua máquina, explicar trechos do seu código, e fazer uma
modificação pequena ao vivo (pode usar IA, se quiser — inclusive queremos ver como você usa).
