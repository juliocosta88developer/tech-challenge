# Como entregar, passo a passo

As regras completas estão em [`INSTRUCOES.md`](../INSTRUCOES.md). Aqui é o roteiro prático.

## 1. Clone e rode

```bash
git clone https://github.com/4Tech-Digital-Solutions/tech-challenge.git
cd tech-challenge/base
docker compose up --build
```

Confira que a API respondeu e abra a interface:

```bash
curl http://localhost:9999/health
curl http://localhost:9999/planos
open http://localhost:4200
```

## 2. Veja o estado da suíte

```bash
cd backend-dotnet && dotnet test
```

Parte passa, parte falha. As falhas são o seu mapa: algumas apontam defeito no código
existente, outras apontam funcionalidade que ainda não existe. Nem todo defeito tem teste
vermelho apontando. Alguns só aparecem lendo a [`SPEC.md`](../SPEC.md) e o código.

## 3. Crie o seu repositório

O desafio não usa fork. Crie um repositório público seu e leve o conteúdo de `base/`
para lá:

```bash
cd ../..                       # raiz do clone
mkdir ~/desafio-4tech
cp -r base/backend-dotnet ~/desafio-4tech/api
cp -r base/frontend-angular ~/desafio-4tech/web
cp base/docker-compose.yml ~/desafio-4tech/
cd ~/desafio-4tech
git init -b main
git add .
git commit -m "Ponto de partida do desafio"
git remote add origin https://github.com/<seu-usuario>/desafio-4tech.git
git push -u origin main
```

Ajuste os caminhos de `build:` no `docker-compose.yml` para as pastas novas.

Trabalhe com commits pequenos e mensagens que expliquem o porquê. O histórico é lido na
avaliação e vira assunto de entrevista.

## 4. Faça o trabalho na API

Corrija os defeitos, implemente o que falta seguindo a `SPEC.md`, escreva testes para o que
criar e deixe `dotnet test` verde.

Enquanto trabalha, vá preenchendo o `DECISOES.md`. É bem mais fácil registrar na hora do que
reconstruir de memória no último dia. Os modelos de `DECISOES.md` e `USO-DE-IA.md` estão em
[`../templates/`](../templates/).

## 5. Termine a interface web

Siga a [`SPEC-FRONTEND.md`](../SPEC-FRONTEND.md). A listagem de Planos já vem funcionando e
serve de referência do padrão. O que falta é a parte de Beneficiários: listagem com filtros
combináveis e paginação, mais o formulário de cadastro e edição.

## 6. Publique as imagens

```bash
docker login

docker buildx build --platform linux/amd64,linux/arm64 \
  -t <seu-usuario>/desafio-4tech-api:1.0.0 --push ./api

docker buildx build --platform linux/amd64,linux/arm64 \
  -t <seu-usuario>/desafio-4tech-web:1.0.0 --push ./web
```

Confirme que as duas ficaram públicas na sua conta do Docker Hub.

## 7. Monte a pasta de entrega

De volta ao clone deste repositório, em um branch novo:

```bash
git checkout -b entrega/<seu-identificador>
mkdir -p participantes/<seu-identificador>
```

Copie [`../participantes/exemplo/`](../participantes/exemplo/) como ponto de partida e ajuste
os três arquivos. O `docker-compose.yml` da entrega é diferente do de desenvolvimento: ele
usa `image:` em vez de `build:`.

## 8. Verifique

```bash
./verificar.sh participantes/<seu-identificador>
```

Rode com o Docker limpo, sem containers do desafio de pé, para reproduzir o que a avaliação
faz. Se falhar, corrija e publique uma nova tag da imagem.

## 9. Abra o Pull Request

```bash
git add participantes/<seu-identificador>
git commit -m "Entrega <seu-identificador>"
git push origin entrega/<seu-identificador>
```

Abra o PR contra a `main` deste repositório. O título é `Entrega <seu-identificador>`.

Uma verificação automática confere a estrutura da entrega e comenta no PR se algo estiver
fora do formato. Enquanto estiver dentro do prazo, você pode corrigir e dar push à vontade.
Vale sempre o último commit dentro do prazo.

## 10. Depois do PR

Não há aprovação nem merge, nenhum PR é mesclado. A 4Tech entra em contato com o resultado.

Se você for para a entrevista, prepare o ambiente para subir a aplicação ao vivo na sua
máquina e apresentar a interface funcionando.
