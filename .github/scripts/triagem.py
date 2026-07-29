#!/usr/bin/env python3
"""
Portão 0: triagem estrutural da entrega.

    python3 .github/scripts/triagem.py --pr <numero>

Confere apenas o FORMATO da entrega. Não roda a aplicação, não baixa imagem e não executa
absolutamente nada vindo do Pull Request: os três arquivos são baixados pela API e tratados
como dado, nunca como código. É por isso que este passo pode rodar no repositório público
com permissão de escrita em comentários.

Prazo, testes de rota e revisão de código são conferidos depois, fora deste
repositório.

Escreve o comentário em `comentario.md` e o veredito em `resultado.json`.
"""

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request

REPO = os.environ.get("GITHUB_REPOSITORY", "4Tech-Digital-Solutions/tech-challenge")
API = f"https://api.github.com/repos/{REPO}"
IDENTIFICADOR = re.compile(r"^[a-z0-9][a-z0-9-]{2,38}$")
OBRIGATORIOS = ("docker-compose.yml", "info.json", "README.md")
CAMPOS = ("identificador", "nome", "email", "repositorio_fonte",
          "imagem_api", "imagem_web", "stack")

problemas = []
avisos = []


def falha(msg):
    problemas.append(msg)


def api(rota):
    req = urllib.request.Request(API + rota,
                                 headers={"Accept": "application/vnd.github+json"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode())


def baixar(repo_head, sha, caminho):
    url = f"https://raw.githubusercontent.com/{repo_head}/{sha}/{caminho}"
    try:
        with urllib.request.urlopen(url, timeout=60) as r:
            return r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError:
        return None


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--pr", type=int, required=True)
    args = p.parse_args()

    pr = api(f"/pulls/{args.pr}")
    head = pr.get("head") or {}
    repo_head = (head.get("repo") or {}).get("full_name")
    sha = head.get("sha")

    if not repo_head:
        falha("não consegui acessar o repositório de origem do PR. Ele foi apagado ou "
              "tornado privado?")
        return concluir(None)

    arquivos = api(f"/pulls/{args.pr}/files?per_page=100")
    caminhos = [a["filename"] for a in arquivos]

    fora = [c for c in caminhos if not c.startswith("participantes/")]
    if fora:
        falha("o PR altera arquivos fora de `participantes/`: "
              + ", ".join(f"`{c}`" for c in fora[:10]))

    pastas = sorted({c.split("/")[1] for c in caminhos
                     if c.startswith("participantes/") and c.count("/") >= 2})

    if not pastas:
        falha("o PR não adiciona nenhuma pasta em `participantes/`.")
        return concluir(None)
    if len(pastas) > 1:
        falha("o PR altera mais de uma pasta de participante: "
              + ", ".join(f"`{x}`" for x in pastas))
        return concluir(None)

    identificador = pastas[0]
    if not IDENTIFICADOR.match(identificador):
        falha(f"o identificador `{identificador}` está fora do padrão: minúsculas, números e "
              "hífen, de 3 a 39 caracteres, começando por letra ou número.")
        return concluir(identificador)

    presentes = {c.split("/")[2] for c in caminhos
                 if c.startswith(f"participantes/{identificador}/") and c.count("/") >= 2}
    for arquivo in OBRIGATORIOS:
        if arquivo not in presentes:
            falha(f"falta o arquivo `{arquivo}` em `participantes/{identificador}/`.")

    extras = presentes - set(OBRIGATORIOS)
    if extras:
        avisos.append("arquivos além dos três esperados na pasta: "
                      + ", ".join(f"`{x}`" for x in sorted(extras)))

    base = f"participantes/{identificador}"

    # ------------------------------------------------------------- info.json
    bruto = baixar(repo_head, sha, f"{base}/info.json")
    info = None
    if bruto is None:
        falha("não consegui ler o `info.json`.")
    else:
        try:
            info = json.loads(bruto)
        except json.JSONDecodeError as e:
            falha(f"o `info.json` não é JSON válido: {e}")

    if isinstance(info, dict):
        faltando = [c for c in CAMPOS if not info.get(c)]
        if faltando:
            falha("faltam campos no `info.json`: " + ", ".join(f"`{c}`" for c in faltando))

        if info.get("identificador") and info["identificador"] != identificador:
            falha(f"o `identificador` do `info.json` (`{info['identificador']}`) é diferente "
                  f"do nome da pasta (`{identificador}`).")

        fonte = str(info.get("repositorio_fonte") or "")
        if fonte and not fonte.startswith(("https://github.com/", "https://gitlab.com/",
                                           "https://bitbucket.org/")):
            avisos.append(f"o `repositorio_fonte` não parece uma URL de repositório: `{fonte}`")

        for campo in ("imagem_api", "imagem_web"):
            imagem = str(info.get(campo) or "")
            if imagem and ":" not in imagem:
                falha(f"a `{campo}` precisa incluir a tag, por exemplo "
                      f"`usuario/imagem:1.0.0`. Recebido: `{imagem}`")

    # ------------------------------------------------------------- compose
    compose = baixar(repo_head, sha, f"{base}/docker-compose.yml")
    if compose is None:
        falha("não consegui ler o `docker-compose.yml`.")
    else:
        if re.search(r"^\s*build\s*:", compose, re.M):
            falha("o `docker-compose.yml` usa `build:`. A entrega precisa usar `image:` "
                  "apontando para uma imagem pública no Docker Hub, porque a avaliação não compila "
                  "o seu código.")
        if not re.search(r"^\s*image\s*:", compose, re.M):
            falha("o `docker-compose.yml` não declara nenhuma `image:`.")
        if "9999" not in compose:
            falha("o `docker-compose.yml` não expõe a porta `9999`, onde a API precisa "
                  "responder.")
        if "4200" not in compose:
            falha("o `docker-compose.yml` não expõe a porta `4200`, onde a interface web "
                  "precisa responder.")
        if re.search(r"^\s*privileged\s*:\s*true", compose, re.M):
            falha("o `docker-compose.yml` usa `privileged: true`, que não é permitido.")
        if re.search(r"network_mode\s*:\s*[\"']?host", compose):
            falha("o `docker-compose.yml` usa `network_mode: host`, que não é permitido.")

        if isinstance(info, dict):
            for campo in ("imagem_api", "imagem_web"):
                if info.get(campo) and str(info[campo]) not in compose:
                    avisos.append(f"a `{campo}` do `info.json` não aparece no "
                                  "`docker-compose.yml`. Confira se são a mesma tag.")

    # ------------------------------------------------------------- README
    readme = baixar(repo_head, sha, f"{base}/README.md")
    if readme is None:
        falha("não consegui ler o `README.md`.")
    else:
        corpo = readme.lower()
        marcadores = ("cpf", "defeito", "complexo")
        ausentes = [m for m in marcadores if m not in corpo]
        if ausentes:
            falha("o `README.md` não parece responder as três perguntas de compreensão "
                  "(`docs/PERGUNTAS.md`). Não encontrei referência a: "
                  + ", ".join(f"**{m}**" for m in ausentes))
        if len(readme.split()) < 150:
            falha(f"o `README.md` tem {len(readme.split())} palavras. As três respostas "
                  "pedem de 5 a 15 linhas cada, então isso parece incompleto.")

    return concluir(identificador)


def concluir(identificador):
    ok = not problemas

    linhas = ["<!-- triagem-4tech -->", "## Triagem automática da entrega", ""]

    if ok:
        linhas += [
            "Estrutura da entrega **em ordem**"
            + (f" para `{identificador}`." if identificador else "."),
            "",
            "Isto confere só o formato: os arquivos obrigatórios, o `info.json`, o "
            "`docker-compose.yml` e as perguntas respondidas. O prazo, os testes de rota e a "
            "revisão do código são conferidos depois, fora deste repositório, e o resultado "
            "não aparece aqui.",
            "",
            "Enquanto estiver dentro do prazo, você pode continuar dando push: vale sempre o "
            "último commit dentro do prazo.",
        ]
    else:
        linhas += [
            "Encontrei "
            + ("**1 problema**" if len(problemas) == 1 else f"**{len(problemas)} problemas**")
            + " na estrutura da entrega:",
            "",
        ]
        linhas += [f"- {p}" for p in problemas]
        linhas += [
            "",
            "Corrija e dê push neste mesmo branch, que a triagem roda de novo sozinha. As regras "
            "completas estão em [`INSTRUCOES.md`](../blob/main/INSTRUCOES.md).",
        ]

    if avisos:
        linhas += ["", "<details><summary>Avisos (não bloqueiam)</summary>", ""]
        linhas += [f"- {a}" for a in avisos]
        linhas += ["", "</details>"]

    with open("comentario.md", "w", encoding="utf-8") as fh:
        fh.write("\n".join(linhas) + "\n")

    with open("resultado.json", "w", encoding="utf-8") as fh:
        json.dump({"ok": ok, "identificador": identificador,
                   "problemas": problemas, "avisos": avisos}, fh, ensure_ascii=False, indent=2)

    print("\n".join(linhas))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
