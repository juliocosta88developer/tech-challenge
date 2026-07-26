# Especificação - API de Beneficiários

Sistema de cadastro de beneficiários de planos de saúde. Esta especificação descreve o
comportamento esperado da API. O repositório já contém parte da implementação: o módulo de
**Planos** está completo e funcionando, e o módulo de **Beneficiários** está incompleto e
apresenta defeitos.

Seu trabalho é deixar a API em conformidade com esta especificação.

> Especificações reais nem sempre são completas ou perfeitamente consistentes com o código e
> os testes. Se encontrar algo omisso ou contraditório, decida, siga em frente e registre a
> decisão em `DECISOES.md`.

---

## 1. Modelo de domínio

### Plano

| Campo | Tipo | Regras |
| --- | --- | --- |
| `id` | UUID | gerado pelo servidor |
| `nome` | string | obrigatório, único, 3 a 60 caracteres |
| `codigo_registro_ans` | string | obrigatório, único, exatamente 6 dígitos numéricos |

### Beneficiário

| Campo | Tipo | Regras |
| --- | --- | --- |
| `id` | UUID | gerado pelo servidor |
| `nome_completo` | string | obrigatório, 3 a 120 caracteres |
| `cpf` | string | obrigatório, único, exatamente 11 dígitos numéricos, sem máscara |
| `data_nascimento` | string `YYYY-MM-DD` | obrigatório, precisa ser data passada |
| `status` | enum `ATIVO` \| `INATIVO` | definido pelo servidor como `ATIVO` na criação |
| `plano_id` | UUID | obrigatório, precisa referenciar um plano existente |
| `data_cadastro` | string ISO 8601 UTC | definido pelo servidor no momento da criação |

---

## 2. Contrato HTTP

A API escuta em **`http://localhost:9999`**. Todo corpo de requisição e resposta é JSON com
campos em `snake_case`, exatamente como nomeados acima.

### 2.1 Health check

`GET /health`

Retorna `200` quando a aplicação e o banco estão disponíveis, e `503` quando o banco está
inacessível.

```json
{ "status": "ok", "banco": "ok" }
```

### 2.2 Planos

| Método | Rota | Resposta |
| --- | --- | --- |
| `GET` | `/planos` | `200` com a lista completa de planos |
| `GET` | `/planos/{id}` | `200` \| `404` |
| `POST` | `/planos` | `201` com header `Location` \| `400` \| `409` |
| `PUT` | `/planos/{id}` | `200` \| `400` \| `404` \| `409` |
| `DELETE` | `/planos/{id}` | `204` \| `404` |

`POST` e `PUT` aceitam apenas `nome` e `codigo_registro_ans`. Nome ou código já usados por
outro plano resultam em `409`.

**`DELETE /planos/{id}`** é uma exclusão lógica. O plano é marcado como excluído e o
registro permanece no banco, preservando o vínculo dos beneficiários já cadastrados. A
partir daí o plano deixa de aparecer em `GET /planos`, e `GET /planos/{id}` passa a
responder `404`. Excluir um plano já excluído também responde `404`. O nome e o código de
registro ANS de um plano excluído continuam ocupados: um novo plano não pode reutilizá-los.

### 2.3 Beneficiários

| Método | Rota | Resposta |
| --- | --- | --- |
| `GET` | `/beneficiarios` | `200` com envelope paginado |
| `GET` | `/beneficiarios/{id}` | `200` \| `404` |
| `POST` | `/beneficiarios` | `201` com header `Location` \| `400` \| `409` \| `422` |
| `PUT` | `/beneficiarios/{id}` | `200` \| `400` \| `404` \| `409` |
| `DELETE` | `/beneficiarios/{id}` | `204` \| `404` |

**`POST /beneficiarios`** aceita **somente** os campos `nome_completo`, `cpf`,
`data_nascimento` e `plano_id`. Os campos `id`, `status` e `data_cadastro` são
responsabilidade do servidor: mesmo que o cliente os envie, os valores enviados não podem
ter efeito algum sobre o registro criado.

- `400` — corpo inválido: campo obrigatório ausente, CPF fora do formato ou inválido, data
  de nascimento no futuro.
- `409` — já existe beneficiário com o mesmo CPF.
- `422` — o `plano_id` informado não corresponde a nenhum plano existente.

**`PUT /beneficiarios/{id}`** atualiza `nome_completo`, `data_nascimento`, `plano_id` e
`status`. O `cpf` não é alterável e é ignorado quando enviado. Um `plano_id` inexistente
resulta em `422`.

Beneficiário com status `INATIVO` é um registro congelado: seus dados cadastrais não podem
ser alterados, e uma tentativa de alteração responde `409`. A mudança de `status` continua
permitida, para que o beneficiário possa ser reativado.

**`DELETE /beneficiarios/{id}`** é uma exclusão lógica, no mesmo modelo de Planos. O
beneficiário é marcado como excluído e o registro permanece no banco. A partir daí ele
deixa de aparecer em `GET /beneficiarios` e de ser contabilizado no `total` da listagem,
e `GET /beneficiarios/{id}`, `PUT` e `DELETE` sobre ele respondem `404`. O CPF continua
ocupado: cadastrar um novo beneficiário com o CPF de um beneficiário excluído resulta em
`409`.

Exclusão e situação são conceitos distintos. Um beneficiário `INATIVO` continua existindo,
aparece na listagem e é acessível por `id`; um beneficiário excluído não.

---

## 3. Listagem, paginação e filtros

`GET /beneficiarios` aceita os parâmetros de query:

| Parâmetro | Tipo | Descrição |
| --- | --- | --- |
| `pagina` | inteiro ≥ 1 | página desejada. Quando ausente, `1` |
| `tamanho` | inteiro entre 1 e 100 | quantidade de itens por página. Quando ausente, 10 |
| `status` | `ATIVO` \| `INATIVO` | filtra por situação |
| `plano_id` | UUID | filtra por plano |

Os filtros são combináveis: informar `status` e `plano_id` juntos aplica as duas condições.

A resposta usa o envelope:

```json
{
  "dados": [ { "id": "...", "nome_completo": "...", "cpf": "...", "data_nascimento": "1990-05-12",
               "status": "ATIVO", "plano_id": "...", "data_cadastro": "2026-07-25T13:45:00Z" } ],
  "pagina": 1,
  "tamanho": 10,
  "total": 42
}
```

`total` é a quantidade de registros que satisfazem os filtros, não a quantidade da página.

Uma página além do total existente é uma requisição válida: responde `200` com `dados`
vazio e o `total` correto. Valores de `pagina` menores que 1 ou de `tamanho` fora do
intervalo de 1 a 100 resultam em `400`.

A listagem precisa responder em tempo constante em relação ao número de registros
retornados  a quantidade de consultas ao banco não pode crescer com a quantidade de itens
da página.

---

## 4. Regras de negócio

### 4.1 CPF

- Exatamente 11 dígitos numéricos, sem pontuação.
- Os dois dígitos verificadores precisam ser válidos.
- Sequências de dígitos repetidos (`00000000000`, `11111111111`, e assim por diante) são
  inválidas mesmo quando os dígitos verificadores fecham.
- O CPF é único no sistema. **A unicidade precisa ser garantida mesmo quando duas
  requisições de criação com o mesmo CPF chegam simultaneamente**: em nenhuma hipótese
  podem existir dois beneficiários com o mesmo CPF.

### 4.2 Vínculo com plano

Todo beneficiário pertence a um plano existente. Criar ou atualizar um beneficiário
apontando para um plano inexistente é rejeitado com `422`. Plano excluído logicamente conta
como inexistente para esse efeito: não pode ser referenciado por novos beneficiários nem por
atualizações. Beneficiários que já apontavam para o plano no momento da exclusão continuam
válidos e permanecem vinculados a ele.

### 4.3 Situação

O beneficiário nasce `ATIVO`. A transição entre `ATIVO` e `INATIVO` acontece pelo endpoint
de atualização.

---

## 5. Erros

Respostas de erro têm corpo JSON descrevendo o problema, com detalhamento suficiente para
o cliente identificar qual campo foi recusado e por quê. O tratamento é centralizado: erros
não previstos não podem vazar stack trace nem detalhes internos ao cliente, e resultam em
`500` com corpo no mesmo formato dos demais erros.

---

## 6. Dados iniciais

A aplicação sobe com cinco planos já cadastrados, com identificadores fixos:

| `id` | `nome` | `codigo_registro_ans` |
| --- | --- | --- |
| `11111111-1111-1111-1111-111111111111` | Bronze | `100001` |
| `22222222-2222-2222-2222-222222222222` | Prata | `100002` |
| `33333333-3333-3333-3333-333333333333` | Ouro | `100003` |
| `44444444-4444-4444-4444-444444444444` | Diamante | `100004` |
| `55555555-5555-5555-5555-555555555555` | Executivo | `100005` |

A carga é idempotente: subir a aplicação mais de uma vez não duplica nem altera esses
registros. Nenhum beneficiário é criado na carga inicial.

---

## 7. Requisitos técnicos

- **Execução**: `docker compose up` sobe a API na porta `9999` junto com o PostgreSQL, sem
  nenhum passo manual. O schema é criado automaticamente na subida, por migrations.
- **Camadas**: a regra de negócio não vive no controller. Domínio isolado de framework e de
  acesso a dados.
- **Injeção de dependência**: dependências resolvidas por container de DI, sem instanciação
  manual de contexto de banco ou serviços.
- **Assincronismo**: acesso a banco em métodos assíncronos, sem chamada bloqueante dentro de
  método `async`.
- **Logs estruturados**: log de erro e de requisição em formato estruturado, sem interpolação
  de string na mensagem.
- **Documentação**: OpenAPI disponível em `/swagger`, cobrindo todos os endpoints.
- **Testes**: a suíte pública precisa terminar verde. Os endpoints e correções que você
  implementar precisam de testes escritos por você.

---

## 8. Estado atual do repositório

| Módulo | Situação |
| --- | --- |
| Health check | pronto |
| Planos | pronto, em conformidade com esta especificação. Serve de referência de padrão |
| Beneficiários — `POST` | existe, com defeitos |
| Beneficiários — `GET /beneficiarios` | existe, com defeitos |
| Beneficiários — `GET /beneficiarios/{id}` | não implementado |
| Beneficiários — `PUT` | não implementado |
| Beneficiários — `DELETE` | não implementado |
| Paginação e filtros | não implementados |

O módulo de Planos é o padrão da casa: estrutura de camadas, tratamento de erro, validação e
testes. O que você implementar em Beneficiários deve seguir esse mesmo padrão.

Parte dos defeitos do módulo de Beneficiários tem teste vermelho apontando na suíte pública.
Outra parte não tem: só aparece lendo esta especificação e o código com atenção.

---

## 9. Entrega

Consulte [`INSTRUCOES.md`](INSTRUCOES.md) para as regras de entrega, e responda as perguntas
de compreensão no README da sua entrega. Registre em `DECISOES.md` os defeitos que encontrou
e como corrigiu, e as decisões que precisou tomar por conta própria.
