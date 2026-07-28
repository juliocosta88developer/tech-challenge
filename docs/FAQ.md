# Dúvidas frequentes

### Posso usar IA?

Sim, à vontade e na intensidade que quiser, sem nenhuma penalização. A única coisa que
reprova é a incoerência: declarar que não usou e não conseguir explicar o próprio código.
Declare o uso em `USO-DE-IA.md`.

### Preciso fazer fork deste repositório?

Não. Você cria um repositório público seu com o código, e abre um PR aqui contendo apenas a
pasta `participantes/<seu-identificador>/`. O passo a passo está em
[`COMO-ENTREGAR.md`](COMO-ENTREGAR.md).

### Por que meu código-fonte não vai no PR?

Porque a avaliação sobe as imagens que você publicou no Docker Hub e lê o código no seu
repositório. O PR carrega só o necessário para isso.

### Posso trocar a stack? Usar outro banco, outro framework, outra linguagem?

Não. O desafio é trabalhar em código existente, então a API é .NET 10 com PostgreSQL e a
interface é Angular. Reescrever em outra stack não é o exercício.

### Posso mudar a estrutura de pastas, trocar bibliotecas, refatorar o módulo de Planos?

Pode, desde que a `SPEC.md` continue sendo cumprida e você registre o porquê no
`DECISOES.md`. Mas cuidado: o módulo de Planos é a referência do padrão da casa. Refatorá-lo
sem motivo claro sinaliza que você não percebeu que ele era o modelo a seguir.

### Achei um ponto em que a especificação não diz o que fazer. E agora?

Decida, siga em frente e registre a decisão no `DECISOES.md`. Isso é proposital e vale
pontos, porque especificações reais são assim.

### A especificação e o teste parecem discordar. Qual eu sigo?

Qualquer um dos dois. O que importa é perceber e registrar: "a spec diz X, o teste espera Y,
segui Z porque...". Escolher em silêncio, qualquer que seja o lado, é o que não pontua.

### Preciso deixar todos os testes verdes?

É o esperado. Se algum ficar vermelho, explique no `README.md` da entrega por que ficou.

### Posso adicionar testes? Posso mudar os que já existem?

Adicionar, sim, e é avaliado. Mudar um teste existente, pode, se tiver motivo, e o motivo
precisa estar no `DECISOES.md`. Apagar teste para a suíte ficar verde é o oposto do que
queremos ver.

### O frontend precisa ficar bonito?

Não. A verificação automática só confere que ele sobe e responde na porta 4200. Design não
vale ponto. O que vale é funcionar, conversar corretamente com a API e você conseguir
apresentá-lo e modificá-lo ao vivo na entrevista.

### Posso usar biblioteca de componentes no frontend? Angular Material, PrimeNG?

Pode. Nenhuma é exigida e nenhuma é proibida.

### Posso entregar só o backend?

Não. A interface web faz parte da entrega e é você quem apresenta ela na entrevista. Se ela
não subir, isso aparece na verificação automática.

### O `docker compose` da entrega pode ser o mesmo do desenvolvimento?

Não. O de desenvolvimento usa `build:`, que compila o código local. O da entrega precisa usar
`image:` apontando para as suas imagens públicas no Docker Hub.

### Minha imagem não sobe na avaliação, mas funciona aqui. Por quê?

Provavelmente arquitetura. Mac com chip Apple gera `arm64` por padrão e a avaliação roda em
`linux/amd64`. Publique multi-arquitetura com
`docker buildx --platform linux/amd64,linux/arm64`.

### Posso usar portas diferentes de 9999 e 4200?

Não. A verificação automática bate em `http://localhost:9999` para a API e
`http://localhost:4200` para a interface.

### Posso entregar depois do prazo?

Não. Entrega sem nenhum commit dentro do prazo não é avaliada. Push depois do prazo não
invalida o que você já tinha, só não é considerado.

### Não terminei tudo. Entrego assim mesmo?

Sim. Registre no `README.md` o que ficou de fora e por quê. Entrega parcial bem explicada
vale mais que entrega completa que você não consegue defender.

### Meu PR vai ser aprovado?

Nenhum PR é aprovado ou mesclado, nem os melhores. Todos são analisados, desde que dentro do
prazo, e o retorno vem por e-mail.

### Onde tiro dúvidas sobre o enunciado?

Abra uma issue aqui. Dúvidas sobre o enunciado são respondidas publicamente. Não respondemos
como implementar.
