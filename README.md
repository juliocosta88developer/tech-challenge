# Desafio Técnico 4Tech

A 4Tech constrói sistemas para diversos setores. Trabalhamos com integrações críticas, dados
sensíveis e aplicações que precisam funcionar em produção, não em demo.

Este desafio se parece com o trabalho real do time. Você não vai criar um CRUD do zero, vai
pegar um código que já existe, entender, corrigir e evoluir.

## O que você recebe

Uma API .NET 10 parcialmente construída. O módulo de Planos está completo e funcionando, e
serve de referência do padrão da casa. O módulo de Beneficiários está incompleto e tem
defeitos reais. Junto vêm uma especificação e uma suíte de testes que começa parcialmente
vermelha.

## O que você faz

1. Corrige os defeitos do código existente.
2. Implementa o que falta na API, seguindo a [`SPEC.md`](SPEC.md).
3. Escreve testes para o que criar.
4. Constrói a interface web descrita em [`SPEC-FRONTEND.md`](SPEC-FRONTEND.md).
5. Publica as imagens no Docker Hub e abre um Pull Request com a sua entrega.

## Por onde começar

| Documento | Para quê |
| --- | --- |
| [`SPEC.md`](SPEC.md) | a especificação da API |
| [`SPEC-FRONTEND.md`](SPEC-FRONTEND.md) | a especificação da interface web |
| [`INSTRUCOES.md`](INSTRUCOES.md) | as regras de entrega, prazo e formato do PR |
| [`docs/COMO-ENTREGAR.md`](docs/COMO-ENTREGAR.md) | o passo a passo, do clone ao Pull Request |
| [`docs/PERGUNTAS.md`](docs/PERGUNTAS.md) | as perguntas que você responde no README da entrega |
| [`docs/CRITERIOS.md`](docs/CRITERIOS.md) | como a entrega é avaliada |
| [`docs/FAQ.md`](docs/FAQ.md) | dúvidas frequentes |
| [`base/backend-dotnet/`](base/backend-dotnet/) | o código base da API |
| [`base/frontend-angular/`](base/frontend-angular/) | o código base da interface web |

Para subir o código base agora, API, banco e interface web juntos:

```bash
cd base
docker compose up --build
curl http://localhost:9999/health
```

## Sobre o uso de IA

Você pode usar IA à vontade, na intensidade que quiser, sem nenhuma penalização. Usar é
bem-vindo. Entender o que foi gerado é obrigatório.

A única penalidade relacionada a IA é a incoerência entre o que você declara, o que entrega e
o que explica na entrevista. Declarar que não usou e depois não conseguir explicar o próprio
código é o cenário que reprova. Usar IA de forma intensa e explicar tudo com segurança, não.

Você declara o uso em `USO-DE-IA.md`, no seu repositório. A ideia é orientar a conversa da
entrevista, não gerar burocracia.

## Como você é avaliado

A entrega passa por uma verificação automática, em que a aplicação sobe e as rotas da API são
exercitadas, e por uma revisão do código-fonte. Quem passa nas duas é convidado para a
entrevista técnica, onde você apresenta a aplicação funcionando e fazemos um code review
colaborativo do seu código, como se você já fosse do time.

Fazer os testes passarem é a tarefa em que ferramentas de IA são melhores no mundo. Por isso
a suíte verde é o esperado, não o diferencial. O diferencial aparece no `DECISOES.md` e na
conversa.

Detalhes em [`docs/CRITERIOS.md`](docs/CRITERIOS.md).
