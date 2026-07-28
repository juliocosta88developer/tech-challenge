# Especificação da interface web

Aplicação Angular que consome a API descrita em [`SPEC.md`](SPEC.md).

O escopo aqui é pequeno de propósito. Avaliamos se funciona e se conversa corretamente com a
API, não acabamento visual. Não há pontos por design, animação, biblioteca de componentes ou
tema. Uma tela feia que trata erro corretamente vale mais que uma tela bonita que quebra
quando a API responde 409.

## Stack

Angular 19 ou 20. A aplicação roda em `http://localhost:4200` e consome a API em
`http://localhost:9999`.

Gerenciamento de estado, biblioteca de componentes e estilo ficam a seu critério. Nenhuma
escolha é exigida e nenhuma é proibida.

## Telas

### Listagem de beneficiários

Consome `GET /beneficiarios` com o envelope paginado. Mostra nome completo, CPF, data de
nascimento, situação e o nome do plano, não o `plano_id` cru. Os planos vêm de `GET /planos`.

Precisa ter filtros por situação e por plano, combináveis, refletindo os parâmetros da API, e
navegação entre páginas usando `pagina` e `tamanho`. Cada linha tem as ações de editar e
excluir.

### Formulário de cadastro e edição

Cadastro envia `POST /beneficiarios`, edição envia `PUT /beneficiarios/{id}`.

Valide no cliente antes de enviar: campos obrigatórios, formato do CPF, data de nascimento no
passado. O CPF não é editável na edição.

## Comportamento esperado

**Erros da API viram mensagem para quem está usando.** A API devolve corpo de erro
estruturado, com o campo recusado e o motivo. Um CPF duplicado (409), um plano inexistente
(422) ou uma validação recusada (400) precisam aparecer na tela de forma compreensível. Não
em `console.log`, não como tela em branco, não como um erro genérico.

**A tela reflete o estado real do servidor.** A exclusão só some da lista depois da resposta
de sucesso. Se o `DELETE` falhar, o item continua lá e o usuário é avisado.

**Filtrar não destrói dados.** Aplicar um filtro e depois outro precisa funcionar de forma
consistente. Filtrar duas vezes não pode esvaziar a tela.

**Carregamento e lista vazia têm tratamento.** Enquanto carrega, o usuário percebe que algo
está acontecendo. Lista vazia mostra uma mensagem, não uma tabela vazia sem explicação.

## Execução

A aplicação precisa subir pelo mesmo `docker compose up` da entrega, junto com a API e o
banco, sem nenhum passo manual, respondendo em `http://localhost:4200`.

Publique a imagem no Docker Hub, pública, no mesmo modelo da API. Os detalhes estão em
[`INSTRUCOES.md`](INSTRUCOES.md).

## Como isso é avaliado

A verificação automática confere apenas que a aplicação sobe e responde na porta 4200. Nenhum
comportamento é testado automaticamente e o frontend não entra na pontuação automática.

O que acontece de verdade é na entrevista. Você apresenta a aplicação funcionando, na sua
máquina, e o time pede algumas ações ao vivo: cadastrar, filtrar, provocar um erro, editar.
Não é pegadinha. É a conversa que teríamos sobre qualquer funcionalidade que você entregasse
já sendo do time.

Por isso vale mais uma tela simples que você domina do que uma tela elaborada que você não
consegue explicar ou modificar na hora.
