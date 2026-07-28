# Como a entrega é avaliada

## As três etapas

**Verificação automática.** A entrega é conferida quanto ao formato e ao prazo, a sua
aplicação sobe a partir das imagens publicadas e as rotas da API são exercitadas contra a
[`SPEC.md`](../SPEC.md), incluindo casos de borda que a suíte pública do repositório não
cobre. Entrega que não sobe, ou que quebra requisito essencial, para aqui.

**Revisão do código-fonte.** O repositório indicado no `info.json` é lido e conferido contra
uma lista de requisitos.

**Entrevista técnica.** Um code review colaborativo do seu código e a apresentação da
aplicação funcionando. É onde a compreensão é medida de verdade.

## O que é avaliado

- Comportamento correto da API, incluindo os casos de borda: validação, concorrência,
  contrato de erro, paginação, filtros.
- Qualidade das correções e do código novo, seguindo o padrão que já existe no projeto.
- Leitura de requisito: as decisões que você precisou tomar e o registro delas no
  `DECISOES.md`.
- Testes escritos por você para o que implementou.
- As respostas às perguntas de compreensão e a sua explicação do próprio código.
- Coerência entre o que você declara sobre o uso de IA, o que entrega e o que explica.
- A interface web, na apresentação da entrevista.

O peso de cada uma dessas dimensões varia conforme a vaga para a qual você foi convidado.

## O que pesa mais do que parece

**O `DECISOES.md`.** A especificação foi escrita como uma especificação real: na maior parte
correta, mas com pontos omissos e possivelmente com alguma inconsistência. Isso faz parte do
desafio. O comportamento que queremos contratar é o de quem levanta a mão e diz "a spec não
define o que fazer aqui, decidi X porque Y", ou "a spec e o teste divergem neste ponto, segui
X porque Y".

Quem percebe e registra pontua cheio nessa dimensão. Quem faz o teste passar em silêncio, ou
segue a spec em silêncio e quebra o teste sem notar, pontua zero. Nos dois casos alguma coisa
foi lida sem atenção.

**Seguir o padrão que já existe.** O módulo de Planos está completo e correto de propósito.
Formato de erro, camadas, tratamento de exceção, nomenclatura: está tudo lá. Quem inventa um
padrão novo do zero para os endpoints novos não leu o código existente, e ler código
existente é metade do trabalho no time.

## O que não pesa

**O volume de uso de IA.** Nenhum ponto é descontado por usar IA, em nenhuma intensidade. A
única penalidade é a incoerência entre a declaração, a entrega e a entrevista.

**Suíte verde, sozinha.** Ela é o esperado, não o diferencial, porque fazer testes passarem é
justamente a tarefa em que ferramentas de IA são mais fortes. O diferencial está nos casos de
borda, nas decisões registradas e na conversa.

**Acabamento visual do frontend.** A verificação automática só confere que a interface sobe.
Design, animação e biblioteca de componentes não valem ponto. O que vale é funcionar e
conversar corretamente com a API.

**Escopo além do pedido.** Não há bônus por funcionalidade extra. Há bônus por qualidade no
que foi pedido.

## A apresentação na entrevista

Quem apresenta é você. Prepare o ambiente para subir a aplicação na sua máquina e mostrar a
interface funcionando.

Durante a apresentação o time vai pedir algumas ações ao vivo: cadastrar um beneficiário,
aplicar um filtro, provocar um erro de propósito, editar um registro. Não é pegadinha, é a
conversa que teríamos sobre qualquer funcionalidade que você entregasse já sendo do time.

Espere também explicar trechos do seu código e fazer uma modificação pequena ao vivo. Pode
usar IA se quiser. Inclusive queremos ver como você usa.

## Se você não terminar tudo

Entregue assim mesmo e registre no `README.md` o que ficou de fora e por quê. Entrega parcial
bem documentada e bem explicada vale mais que entrega completa que você não consegue
defender.

A entrevista não é caça ao erro. Falha reconhecida e bem discutida conta a favor. Se houver
defeito que você não encontrou, ele vai ser apresentado e a conversa vai ser sobre como você
o analisa na hora. Raciocinar em voz alta vale pontos, mesmo sem ter achado antes.
