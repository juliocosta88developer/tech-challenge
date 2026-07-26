# Como entregar, passo a passo

As regras completas estão em [`INSTRUCOES.md`](../INSTRUCOES.md). Aqui é o roteiro prático.

## 1. Clone e rode

```bash
git clone https://github.com/4Tech-Digital-Solutions/tech-challenge.git
cd tech-challenge/base/backend-dotnet
docker compose up --build
```

Confira que a API respondeu:

```bash
curl http://localhost:9999/health
curl http://localhost:9999/planos
```

## 2. Veja o estado da suíte

```bash
dotnet test
```

Parte passa, parte falha. As falhas são o seu mapa: algumas apontam defeito no código
existente, outras apontam funcionalidade que ainda não existe. Nem todo defeito tem teste
vermelho apontando — alguns só aparecem lendo a [`SPEC.md`](../SPEC.md) e o código.

## 3. Crie o seu repositório

O desafio não usa fork. Crie um repositório **público** seu e leve o conteúdo de
`base/backend-dotnet/` para lá:

```bash
cd ../..                       # raiz do clone
cp -r base/backend-dotnet ~/desafio-4tech
cd ~/desafio-4tech
git init -b main
git add .
git commit -m "Ponto de partida do desafio"
git remote add origin https://github.com/<seu-usuario>/desafio-4tech.git
git push -u origin main
```

Trabalhe com commits pequenos e mensagens que expliquem o porquê. O histórico é lido na
avaliação e é assunto de entrevista.

## 4. Faça o trabalho

Corrija os defeitos, implemente o que falta seguindo a `SPEC.md`, escreva testes para o que
criar e deixe `dotnet test` verde.

Enquanto trabalha, vá preenchendo o `DECISOES.md` — é muito mais fácil registrar na hora do
que reconstruir de memória no último dia. Os modelos de `DECISOES.md` e `USO-DE-IA.md` estão
em [`../templates/`](../templates/).

## 5. Publique a imagem

```bash
docker login
docker buildx build --platform linux/amd64,linux/arm64 \
  -t <seu-usuario>/desafio-4tech-api:1.0.0 --push .
```

Confirme que a imagem ficou **pública** na sua conta do Docker Hub.

## 6. Monte a pasta de entrega

De volta ao clone deste repositório, em um branch novo:

```bash
git checkout -b entrega/<seu-identificador>
mkdir -p participantes/<seu-identificador>
```

Copie [`../participantes/exemplo/`](../participantes/exemplo/) como ponto de partida e ajuste
os três arquivos. O `docker-compose.yml` da entrega é diferente do de desenvolvimento: ele
usa `image:` em vez de `build:`.

## 7. Verifique

```bash
./verificar.sh participantes/<seu-identificador>
```

Rode com o Docker limpo, sem containers do desafio rodando, para reproduzir o que a avaliação
faz. Se falhar, corrija e publique uma nova tag da imagem.

## 8. Abra o Pull Request

```bash
git add participantes/<seu-identificador>
git commit -m "Entrega <seu-identificador>"
git push origin entrega/<seu-identificador>
```

Abra o PR contra a `main` deste repositório. O título é `Entrega <seu-identificador>`.

Uma verificação automática confere a estrutura da entrega e comenta no PR se algo estiver
fora do formato. Enquanto estiver dentro do prazo, você pode corrigir e dar push à vontade —
vale sempre o último commit dentro do prazo.

## 9. Depois do PR

Não há aprovação nem merge: nenhum PR é mesclado. A 4Tech entra em contato com o resultado.
Se você for para a entrevista, prepare o ambiente para rodar a aplicação ao vivo na sua
máquina.
