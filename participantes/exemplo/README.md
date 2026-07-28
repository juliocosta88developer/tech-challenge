# Entrega de exemplo

> Esta pasta mostra o formato de uma entrega e fica no repositório para consulta. A sua vai
> em `participantes/<seu-identificador>/`.
>
> As imagens que ela usa empacotam o **código base**, do jeito que você o recebe, sem nenhuma
> correção. Ou seja, é uma entrega de mentira: ela sobe, mas não cumpre a `SPEC.md`.

## Para que serve

Duas coisas.

A primeira é ver o formato: quais arquivos a pasta precisa ter, como o `docker-compose.yml`
da entrega difere do de desenvolvimento, e o que vai no `info.json`.

A segunda é mais útil. Rode o verificador contra ela antes de escrever qualquer linha:

```bash
./verificar.sh participantes/exemplo
```

O que falhar ali é exatamente o que você precisa consertar. É o mesmo script que você vai
rodar na sua entrega, e ele mostra a distância entre o código base e a especificação de forma
bem mais direta do que a leitura da spec.

## O que vai no seu README

Uma descrição breve do que você corrigiu, do que implementou e do que ficou de fora, com o
motivo. Alguma coisa nesta linha:

> Corrigi cinco defeitos no módulo de Beneficiários e implementei os endpoints que faltavam
> (consulta por id, atualização e exclusão lógica), além de paginação e filtros combináveis na
> listagem. A validação de CPF passou a conferir os dígitos verificadores e rejeitar
> sequências repetidas, e a unicidade agora é garantida por índice único no banco, não por
> verificação prévia. No frontend terminei a parte de Beneficiários seguindo o padrão do
> bloco de Planos. Não implementei X porque Y.

Depois, as respostas às três perguntas de [`docs/PERGUNTAS.md`](../../docs/PERGUNTAS.md), de
5 a 15 linhas cada:

### 1. O que acontece se duas requisições simultâneas tentarem criar beneficiários com o mesmo CPF? Onde exatamente a sua implementação garante a unicidade?

### 2. Escolha um dos defeitos que você corrigiu e explique: por que o código original estava errado e em que situação real ele quebraria em produção?

### 3. Escolha o trecho mais complexo que a IA gerou para você (ou, se não usou IA, o trecho mais complexo do projeto) e explique linha a linha o que ele faz.
