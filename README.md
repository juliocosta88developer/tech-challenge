# Desafio Técnico 4Tech — Backend

Repositório do desafio técnico para a vaga de **Pessoa Desenvolvedora Júnior — Backend .NET**.

A 4Tech constrói sistemas para o setor de saúde: integrações críticas, dados sensíveis e
aplicações que precisam funcionar em produção, não em demo. Este desafio se parece com o
trabalho real do time — você não vai criar um CRUD do zero, vai pegar um código existente,
entender, corrigir e evoluir.

## O que você recebe

Uma API .NET 10 parcialmente construída. O módulo de **Planos** está completo e funcionando,
e serve de referência do padrão da casa. O módulo de **Beneficiários** está incompleto e tem
defeitos reais. Junto vêm uma especificação e uma suíte de testes que começa parcialmente
vermelha.

## O que você faz

1. Corrige os defeitos do código existente.
2. Implementa o que falta, seguindo a [`SPEC.md`](SPEC.md).
3. Escreve testes para o que criar.
4. Publica a imagem no Docker Hub e abre um Pull Request com a sua entrega.

## Por onde começar

| Documento | Para quê |
| --- | --- |
| [`SPEC.md`](SPEC.md) | a especificação: o que a API precisa fazer |
| [`INSTRUCOES.md`](INSTRUCOES.md) | as regras de entrega, prazo e formato do PR |
| [`docs/COMO-ENTREGAR.md`](docs/COMO-ENTREGAR.md) | o passo a passo, do clone ao Pull Request |
| [`docs/PERGUNTAS.md`](docs/PERGUNTAS.md) | as perguntas que você responde no README da entrega |
| [`docs/CRITERIOS.md`](docs/CRITERIOS.md) | o que é avaliado e com que peso |
| [`docs/FAQ.md`](docs/FAQ.md) | dúvidas frequentes |
| [`base/backend-dotnet/`](base/backend-dotnet/) | o código base |

Para rodar o projeto agora:

```bash
cd base/backend-dotnet
docker compose up --build
curl http://localhost:9999/health
```

## Sobre o uso de IA

**Você pode usar IA à vontade, na intensidade que quiser, sem nenhuma penalização.** Usar é
bem-vindo; entender o que foi gerado é obrigatório.

A única penalidade relacionada a IA é a **incoerência** entre o que você declara, o que
entrega e o que explica na entrevista. Declarar que não usou e não conseguir explicar o
próprio código é o cenário que reprova — usar IA de forma intensa e explicar tudo com
segurança, não.

Você declara o uso em `USO-DE-IA.md`, no seu repositório. O objetivo é orientar a conversa da
entrevista, não gerar burocracia.

## Como você é avaliado

A entrega passa por verificação automática (a aplicação sobe e as rotas são exercitadas) e
por uma revisão do código-fonte. Quem passa nos dois é convidado para a entrevista técnica,
que é um code review colaborativo do **seu** código — como se você já fosse do time.

Fazer os testes passarem é a tarefa em que ferramentas de IA são melhores no mundo. Por isso
a suíte verde é o esperado, não o diferencial. O diferencial aparece no `DECISOES.md` e na
conversa.

Detalhes em [`docs/CRITERIOS.md`](docs/CRITERIOS.md).
