# Entrega

> Corrigi os defeitos do módulo de Beneficiários e implementei os endpoints que faltavam (consulta por id, atualização parcial e exclusão lógica), além de paginação e filtros combináveis na listagem. O POST passou a devolver 201 com Location; a validação de CPF confere dígitos verificadores e rejeita sequências repetidas; duplicata (incluindo excluído) responde 409 via índice único; plano inexistente responde 422. A listagem usa envelope { dados, pagina, tamanho, total } e deixa soft-deleted fora do total. No frontend, terminei Beneficiários no padrão de Planos, com congelamento de dados cadastrais quando INATIVO. Segui o default tamanho=10 do teste público (a SPEC indica 10); a UI envia 10 de forma explícita.

Depois, as respostas às três perguntas de [`docs/PERGUNTAS.md`](../../docs/PERGUNTAS.md), de
5 a 15 linhas cada:

### 1. O que acontece se duas requisições simultâneas tentarem criar beneficiários com o mesmo CPF? Onde exatamente a sua implementação garante a unicidade?
*Resposta:* Criei um índice IX_Beneficiarios_Cpf no postgresql para garantir a unicidade no ato de criar o beneficiário.

### 2. Escolha um dos defeitos que você corrigiu e explique: por que o código original estava errado e em que situação real ele quebraria em produção?
*Resposta:* No código base, a criação de beneficiário aceitava CPF só pelo formato (11 dígitos), sem validar os dígitos verificadores nem rejeitar sequências inválidas. Por isso o POST /beneficiarios com 12345678900 respondia 200 e gravava o registro — o verificar.sh falhava em “POST com CPF inválido devolve 400”. Isso estava errado porque a SPEC.md exige CPF válido: formato + dígitos verificadores. Sem essa regra, a API trata dado inválido como sucesso. Em produção, quebraria em cadastros com CPF digitado errado ou inventado e só seria descoberto depois.

### 3. Escolha o trecho mais complexo que a IA gerou para você (ou, se não usou IA, o trecho mais complexo do projeto) e explique linha a linha o que ele faz.
*Resposta:*
private static bool CpfValido(string cpf)
{
    if (cpf.Distinct().Count() == 1)
        return false;

    var digitos = cpf.Select(c => c - '0').ToArray();

    return digitos[9] == CalcularDigito(digitos, 10) &&
           digitos[10] == CalcularDigito(digitos, 11);
}

private static int CalcularDigito(IReadOnlyList<int> digitos, int pesoInicial)
{
    var soma = 0;
    for (var i = 0; i < pesoInicial - 1; i++)
        soma += digitos[i] * (pesoInicial - i);

    var resto = soma * 10 % 11;
    return resto == 10 ? 0 : resto;
}

Explicação: 
- Distinct().Count() == 1 rejeita CPFs com todos os dígitos iguais (111..., 000...), inválidos pela regra oficial.
- c - '0' transforma cada caractere numérico no inteiro correspondente ('5' → 5).
- O 10º dígito (índice 9) é o 1º verificador; o 11º (índice 10) é o 2º. Ambos precisam bater com o cálculo.
- Em CalcularDigito, com pesoInicial = 10, multiplica os 9 primeiros dígitos pelos pesos 10…2; com 11, multiplica os 10 primeiros pelos pesos 11…2.
soma * 10 % 11 obtém o dígito esperado; se der 10, a regra oficial manda gravar 0.
