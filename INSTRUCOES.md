# Instruções de entrega

## Prazo

7 dias corridos a partir da data do convite, até as 23:59:59 (horário de Brasília) do sétimo
dia. A data exata do seu prazo está no e-mail do convite.

O que conta é o último commit feito dentro do prazo no seu Pull Request. Um push depois do
prazo não invalida a entrega, ele apenas não é considerado. Entrega sem nenhum commit dentro
do prazo não é avaliada.

## O que você entrega

Um Pull Request neste repositório adicionando uma única pasta:

```
participantes/<seu-identificador>/
├── docker-compose.yml
├── info.json
└── README.md
```

Seu código-fonte não vai no Pull Request. Ele vive em um repositório público seu, cuja URL
você informa no `info.json`. O PR carrega só o necessário para subir e avaliar a sua
aplicação.

Nenhum PR é aprovado ou mesclado. Todos são analisados, desde que dentro do prazo.

### O identificador

Minúsculas, números e hífen, entre 3 e 39 caracteres, começando por letra ou número. É o
mesmo padrão de nome de usuário do GitHub. Use o identificador que a 4Tech enviou no convite.
Por exemplo: `maria-souza`.

### `docker-compose.yml`

Sobe a aplicação inteira (API, banco e interface web) sem nenhum passo manual:

```bash
docker compose up -d
```

Regras:

- A API precisa responder em `http://localhost:9999`.
- A interface web precisa responder em `http://localhost:4200`.
- Use `image:` apontando para imagens públicas no Docker Hub. `build:` não é aceito, porque a
  avaliação não compila o seu código, ela roda as imagens que você publicou.
- Sem `privileged`, sem `network_mode: host`.
- O banco vai junto no mesmo compose. Nada pode depender de um serviço externo à sua stack.
- A aplicação precisa criar o próprio schema e a carga inicial na subida.

Não há limite de CPU ou memória. Este não é um desafio de performance.

### `info.json`

```json
{
  "identificador": "maria-souza",
  "nome": "Maria Souza",
  "email": "maria.souza@exemplo.com",
  "repositorio_fonte": "https://github.com/mariasouza/desafio-4tech",
  "imagem_api": "mariasouza/desafio-4tech-api:1.0.0",
  "imagem_web": "mariasouza/desafio-4tech-web:1.0.0",
  "stack": ["dotnet-10", "postgres-17", "angular-20"]
}
```

Todos os campos são obrigatórios. O `repositorio_fonte` precisa ser um repositório público,
porque é por ele que o seu código é lido na avaliação. As tags de `imagem_api` e `imagem_web`
precisam ser exatamente as mesmas usadas no `docker-compose.yml`.

### `README.md`

Duas coisas:

1. Uma descrição breve da sua entrega: o que você corrigiu, o que implementou, o que ficou de
   fora e por quê.
2. As respostas às perguntas de compreensão de [`docs/PERGUNTAS.md`](docs/PERGUNTAS.md).

## O que fica no seu repositório

Código-fonte da API e da interface web, migrations e testes, mais dois arquivos:

- `DECISOES.md`, com os defeitos que você encontrou e como corrigiu, as decisões que precisou
  tomar por conta própria e qualquer inconsistência que tenha percebido.
- `USO-DE-IA.md`, com a sua declaração de uso de IA.

Os modelos dos dois estão em [`templates/`](templates/).

## Publicando as imagens

As imagens precisam rodar em `linux/amd64`. Se você usa um Mac com chip Apple, um
`docker build` comum gera `arm64` e a avaliação falha. Publique multi-arquitetura:

```bash
docker login

docker buildx build --platform linux/amd64,linux/arm64 \
  -t <seu-usuario>/desafio-4tech-api:1.0.0 --push ./caminho/da/api

docker buildx build --platform linux/amd64,linux/arm64 \
  -t <seu-usuario>/desafio-4tech-web:1.0.0 --push ./caminho/da/web
```

Confira que as duas imagens estão públicas e que o compose sobe em uma máquina limpa antes de
abrir o PR.

## Antes de abrir o PR

```bash
./verificar.sh participantes/<seu-identificador>
```

O script sobe o seu `docker-compose.yml`, espera as aplicações responderem e exercita as
rotas principais da API. Ele cobre o contrato básico, não tudo o que é avaliado. Passar nele
não garante aprovação, mas falhar nele significa que a entrega tem problema estrutural.

Rode também a suíte de testes do projeto:

```bash
cd base/backend-dotnet && dotnet test
```

## O que invalida a entrega

- PR fora do prazo
- PR que altera arquivos fora de `participantes/<seu-identificador>/`
- `docker-compose.yml` com `build:` em vez de `image:`
- Imagem privada ou inexistente no Docker Hub
- `repositorio_fonte` privado ou inacessível
- API que não sobe ou não responde em `http://localhost:9999`
- Interface web que não sobe ou não responde em `http://localhost:4200`
- `info.json` fora do formato acima
- Perguntas de compreensão não respondidas

## Dúvidas

Abra uma issue neste repositório. Dúvidas sobre o enunciado são respondidas publicamente e
valem para todos os candidatos. Não respondemos como implementar.
