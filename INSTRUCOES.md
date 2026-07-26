# Instruções de entrega

## Prazo

**7 dias corridos a partir da data do convite**, até as 23:59:59 (horário de Brasília) do
sétimo dia. A data exata do seu prazo está no e-mail do convite.

O que conta é o **último commit feito dentro do prazo** no seu Pull Request. Um push depois
do prazo não invalida a entrega — ele apenas não é considerado. Entrega sem nenhum commit
dentro do prazo não é avaliada.

## O que você entrega

Um Pull Request neste repositório adicionando **uma única pasta**:

```
participantes/<seu-identificador>/
├── docker-compose.yml
├── info.json
└── README.md
```

Seu **código-fonte não vai no Pull Request**. Ele vive em um repositório público seu, cuja
URL você informa no `info.json`. O PR carrega só o necessário para subir e avaliar a sua
aplicação.

Nenhum PR é aprovado ou mesclado. Todos são analisados, desde que dentro do prazo.

### O identificador

Minúsculas, números e hífen, entre 3 e 39 caracteres, começando por letra ou número — o
mesmo padrão de nome de usuário do GitHub. Use o identificador que a 4Tech enviou no convite.
Exemplo: `maria-souza`.

### `docker-compose.yml`

Sobe a sua aplicação e o banco, sem nenhum passo manual:

```bash
docker compose up -d
```

Regras:

- A API precisa responder em **`http://localhost:9999`**.
- Use **`image:`** apontando para uma imagem pública no Docker Hub. **`build:` não é aceito**
  — a avaliação não compila o seu código, ela roda a imagem que você publicou.
- Sem `privileged`, sem `network_mode: host`.
- O banco vai junto no mesmo compose. Nada pode depender de um serviço externo à sua stack.
- A aplicação precisa criar o próprio schema e a carga inicial na subida.

Não há limite de CPU ou memória: isto não é um desafio de performance.

### `info.json`

```json
{
  "identificador": "maria-souza",
  "nome": "Maria Souza",
  "email": "maria.souza@exemplo.com",
  "trilha": "backend-junior",
  "repositorio_fonte": "https://github.com/mariasouza/desafio-4tech",
  "imagem_docker": "mariasouza/desafio-4tech-api:1.0.0",
  "stack": ["dotnet-10", "postgres-17"]
}
```

Todos os campos são obrigatórios. `repositorio_fonte` precisa ser um repositório **público**
— é por ele que o seu código é lido na avaliação. `imagem_docker` precisa ser a tag exata
usada no `docker-compose.yml`.

### `README.md`

Duas coisas:

1. Uma descrição breve da sua entrega: o que você corrigiu, o que implementou, o que ficou
   de fora e por quê.
2. As respostas às perguntas de compreensão de [`docs/PERGUNTAS.md`](docs/PERGUNTAS.md).

## O que fica no seu repositório

- Código-fonte, migrations e testes
- `DECISOES.md` — defeitos encontrados e como corrigiu, decisões que precisou tomar por
  conta própria, e qualquer inconsistência que tenha percebido
- `USO-DE-IA.md` — sua declaração de uso de IA

Os modelos dos dois arquivos estão em [`templates/`](templates/).

## Publicando a imagem

A imagem precisa rodar em `linux/amd64`. Se você usa um Mac com chip Apple, um `docker build`
comum gera `arm64` e a avaliação falha. Publique multi-arquitetura:

```bash
docker login
docker buildx build --platform linux/amd64,linux/arm64 \
  -t <seu-usuario>/desafio-4tech-api:1.0.0 --push .
```

Confira que a imagem está pública e que ela sobe em uma máquina limpa antes de abrir o PR.

## Antes de abrir o PR

```bash
./verificar.sh participantes/<seu-identificador>
```

O script sobe o seu `docker-compose.yml`, espera a aplicação responder e exercita as rotas
principais. Ele cobre o contrato básico, não tudo o que é avaliado — passar nele não garante
aprovação, mas falhar nele significa que a entrega tem problema estrutural.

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
- Aplicação que não sobe ou não responde em `http://localhost:9999`
- `info.json` fora do formato acima
- Perguntas de compreensão não respondidas

## Dúvidas

Abra uma issue neste repositório. Dúvidas sobre o enunciado são respondidas publicamente e
valem para todos os candidatos. Não respondemos como implementar.
