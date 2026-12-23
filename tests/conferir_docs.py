# -*- coding: utf-8 -*-
"""
Confere se a documentacao e os notebooks estao coerentes. Roda sem Docker:

    make testar-docs

  1. todo link relativo e ancora interna citados nos .md existem;
  2. todo make <alvo> citado existe, e todo e=N e uma etapa (1 a 6);
  3. todo arquivo pasta/arquivo citado em codigo no texto existe;
  4. os notebooks estao em dia com scripts/notebooks/ e SEM saida;
  5. cada roteiro de etapa tem um 'make conferir e=N' e uma secao 'Sua vez';
  6. nenhum arquivo, alvo do Makefile ou resposta de gabarito (fica so no privado).
"""
import json
import os
import re
import sys
from urllib.parse import unquote

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V, R, F = "\033[92m", "\033[91m", "\033[0m"
erros, n_links, n_make = [], 0, 0


def ler(c):
    with open(os.path.join(RAIZ, c), encoding="utf-8") as fh:
        return fh.read()


def arquivos(ext):
    for raiz, pastas, nomes in os.walk(RAIZ):
        pastas[:] = [p for p in pastas if p not in {".git", "saida", "dados", "resultados",
                                                    "chamados", ".ipynb_checkpoints", "__pycache__"}]
        for n in sorted(nomes):
            if n.endswith(ext):
                yield os.path.relpath(os.path.join(raiz, n), RAIZ)


def ancora(titulo):
    t = re.sub(r"[`*]", "", titulo.strip().lower())
    return re.sub(r"[^\w\- ]", "", t).replace(" ", "-")


def ancoras(md):
    return {ancora(t) for t in re.findall(r"^#+ (.*)$", ler(md), re.M)}


alvos = set(re.findall(r"^([a-zA-Z0-9_-]+):", ler("Makefile"), re.M))
if os.path.exists(os.path.join(RAIZ, "liga.mk")):           # alvos da peca comum incluida
    alvos |= set(re.findall(r"^([a-zA-Z0-9_-]+):", ler("liga.mk"), re.M))
etapas = sorted(d for d in os.listdir(os.path.join(RAIZ, "trilha")) if re.match(r"\d\d_", d))
textos = [(m, ler(m)) for m in arquivos(".md")] + [
    (n, "\n".join("".join(c["source"]) for c in json.loads(ler(n))["cells"] if c["cell_type"] == "markdown"))
    for n in arquivos(".ipynb")]

for arq, texto in textos:
    for alvo in re.findall(r"\]\(([^)\s]+)", re.sub(r"```.*?```", "", texto, flags=re.S)):
        if re.match(r"(https?|mailto):", alvo):
            continue
        n_links += 1
        caminho, _, anc = unquote(alvo).partition("#")
        destino = os.path.normpath(os.path.join(os.path.dirname(arq), caminho)) if caminho else arq
        if not os.path.exists(os.path.join(RAIZ, destino)):
            erros.append("%s: link quebrado -> %s" % (arq, alvo))
        elif anc and destino.endswith(".md") and anc not in ancoras(destino):
            erros.append("%s: ancora inexistente -> %s" % (arq, alvo))
    for alvo, resto in re.findall(r"\bmake ([a-z][a-z0-9_-]*)([^\n`|]*)", texto):
        if alvo in ("command", "git"):
            continue
        n_make += 1
        if alvo not in alvos:
            erros.append("%s: make %s nao existe" % (arq, alvo))
        for e in re.findall(r"\be=(\d+)", resto):
            if not 1 <= int(e) <= len(etapas):
                erros.append("%s: etapa %s nao existe" % (arq, e))
    for c in re.findall(r"`((?:notebooks|liga|carga|gerador|scripts|docs|trilha|tests|cenarios)/[\w./-]+\.\w+)`", texto):
        if not os.path.exists(os.path.join(RAIZ, c)):
            erros.append("%s: arquivo citado nao existe -> %s" % (arq, c))

for fonte in arquivos(".txt"):
    if not fonte.startswith(os.path.join("scripts", "notebooks")):
        continue
    nb = os.path.join("notebooks", os.path.basename(fonte).replace(".txt", ".ipynb"))
    if not os.path.exists(os.path.join(RAIZ, nb)):
        erros.append("%s: falta o notebook (rode make notebooks)" % nb)
        continue
    cel = json.loads(ler(nb))["cells"]
    blocos = [b.strip() for b in re.split(r"^=== \w+\n", ler(fonte), flags=re.M)[1:]]
    if blocos != ["".join(c["source"]).strip() for c in cel]:
        erros.append("%s: desatualizado (rode make notebooks)" % nb)
    if any(c.get("outputs") or c.get("execution_count") for c in cel if c["cell_type"] == "code"):
        erros.append("%s: tem saida (rode make notebooks)" % nb)

for i, d in enumerate(etapas, 1):
    roteiro = "trilha/%s/README.md" % d
    t = ler(roteiro)
    if ("make conferir e=%d" % i) not in t:
        erros.append("%s: falta 'make conferir e=%d'" % (roteiro, i))
    if "Sua vez" not in t:
        erros.append("%s: falta a secao 'Sua vez'" % roteiro)

# gabarito: a resposta das etapas fica so no repositorio privado ------------
for raiz, pastas, nomes in os.walk(RAIZ):
    pastas[:] = [p for p in pastas if p not in (".git", "saida", "__pycache__", ".ipynb_checkpoints")]
    for n in pastas + nomes:
        if n.lower().startswith("gabarito"):
            erros.append("%s: gabarito no repositorio publico (ele fica so no privado)"
                         % os.path.relpath(os.path.join(raiz, n), RAIZ))
for mk in ("Makefile", "liga.mk"):
    if os.path.exists(os.path.join(RAIZ, mk)):
        with open(os.path.join(RAIZ, mk), encoding="utf-8") as fh:
            if re.search(r"^gabarito[a-zA-Z0-9_-]*:", fh.read(), re.M):
                erros.append("%s: o alvo make gabarito voltou (o gabarito fica so no privado)" % mk)

for resposta in ("liga/trilha_calc.py", "scripts/gerar_referencia.py"):
    if os.path.exists(os.path.join(RAIZ, resposta)):
        erros.append("%s: a resposta oficial voltou (fica so no privado)" % resposta)

print("links: %d   comandos make: %d   etapas: %d" % (n_links, n_make, len(etapas)))
for e in erros:
    print("%s❌%s %s" % (R, F, e))
if erros:
    sys.exit(1)
print("%s✅ Documentacao e notebooks consistentes.%s" % (V, F))
