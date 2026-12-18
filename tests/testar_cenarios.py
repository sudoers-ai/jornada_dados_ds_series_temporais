# -*- coding: utf-8 -*-
"""
Testa os chamados do dia a dia (cenarios/), do jeito que o aluno faria.

    make testar-cenarios            abre, reprova, pede as dicas e desfaz cada chamado
    make testar-cenarios s=PASTA    e tambem roda PASTA/<c>.py como chamados/<c>.py e confere que passa;
                                    e as PASTA/<c>.errada*.py, que tem de reprovar

As solucoes NAO ficam neste repositorio, que e publico. O estado do aluno
(.cenarios.json e a pasta chamados/) e guardado antes e devolvido no fim.
Falha se um chamado nao abre, se a conferencia passa sem resolver, se a
solucao certa nao passa, se uma errada passa, se a serie mudou ou se o
desfazer deixa sobra.
"""
import contextlib
import glob
import hashlib
import io
import os
import re
import shutil
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga import cenarios                      # noqa: E402
from liga.nucleo import R, V, F, C             # noqa: E402

ANSI = re.compile(r"\x1b\[[0-9;]*m")
SERIE = os.path.join(RAIZ, "dados", "serie_peso.csv")


def rodar(*args):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        codigo = cenarios.main(list(args))
    linhas = [l.strip() for l in ANSI.sub("", buf.getvalue()).splitlines() if l.strip()]
    return codigo, (linhas[-1] if linhas else "")


def soma(caminho):
    if not os.path.exists(caminho):
        return None
    return hashlib.md5(open(caminho, "rb").read()).hexdigest()


def aplicar(caminho, c):
    os.makedirs(cenarios.TRABALHO, exist_ok=True)
    shutil.copyfile(caminho, os.path.join(cenarios.TRABALHO, c + ".py"))


def sobras():
    extra = []
    for arq in glob.glob(os.path.join(cenarios.TRABALHO, "serie_*.csv")):
        extra.append(os.path.relpath(arq, RAIZ))
    for arq in glob.glob(os.path.join(RAIZ, "resultados", "chamado_*.json")):
        extra.append(os.path.relpath(arq, RAIZ))
    return extra


def main():
    solucoes = sys.argv[sys.argv.index("--solucoes") + 1] if "--solucoes" in sys.argv else None
    guarda = tempfile.mkdtemp()
    for nome in (".cenarios.json", "chamados"):
        origem = os.path.join(RAIZ, nome)
        if os.path.isdir(origem):
            shutil.copytree(origem, os.path.join(guarda, nome))
        elif os.path.isfile(origem):
            shutil.copy2(origem, guarda)
    serie_antes = soma(SERIE)
    erros = []

    def falhou(c, texto):
        erros.append("%s: %s" % (c, texto))
        print("  %s❌ %s: %s%s" % (R, c, texto, F))

    try:
        rodar("abrir", "0")
        tem = cenarios.existentes()
        if not tem:
            falhou("-", "nenhum chamado em cenarios/")
        for c in tem:
            texto = cenarios.ler(c, "chamado.md")
            if not re.search(r"^\*\*De:\*\*", texto, re.M) or not texto.startswith("# "):
                falhou(c, "chamado.md sem '# Titulo' ou sem '**De:**'")
            for arq in ("dica1.md", "dica2.md", "dica3.md", "cenario.py", "modelo.py"):
                if not os.path.isfile(os.path.join(cenarios.PASTA, c, arq)):
                    falhou(c, "falta cenarios/%s/%s" % (c, arq))
            if rodar("conferir", c)[0] == 0:
                falhou(c, "a conferencia passou com o chamado fechado")
            cod, ultima = rodar("abrir", c)
            if cod != 0:
                falhou(c, "nao abriu: " + ultima); continue
            cod, ultima = rodar("conferir", c)
            if cod == 0 or not ultima.startswith("❌"):
                falhou(c, "a conferencia passou sem resolver")
            else:
                print("  %s✅%s %s reprova o problema: %s%s%s" % (V, F, c, C, ultima, F))
            for n in range(1, 4):
                if rodar("dica", c)[0] != 0:
                    falhou(c, "make dica falhou na dica %d" % n)
            if solucoes:
                for errada in sorted(glob.glob(os.path.join(RAIZ, solucoes, c + ".errada*.py"))):
                    aplicar(errada, c)
                    if rodar("conferir", c)[0] == 0:
                        falhou(c, "a errada %s passou" % os.path.basename(errada))
                    else:
                        print("  %s✅%s %s reprova a errada %s" % (V, F, c, os.path.basename(errada)))
                sol = os.path.join(RAIZ, solucoes, c + ".py")
                if not os.path.isfile(sol):
                    falhou(c, "sem solucao em %s" % sol); continue
                aplicar(sol, c)
                cod, ultima = rodar("conferir", c)
                if cod != 0:
                    falhou(c, "a solucao nao passou: " + ultima)
                else:
                    print("  %s✅%s %s aprova a solucao" % (V, F, c))
        rodar("abrir", "0")
        resto = sobras()
        if resto:
            falhou("c=0", "o desfazer deixou: " + ", ".join(resto))
        if soma(SERIE) != serie_antes:
            falhou("-", "a serie (dados/serie_peso.csv) mudou")
    finally:
        rodar("abrir", "0")
        for nome in (".cenarios.json", "chamados"):
            alvo = os.path.join(RAIZ, nome)
            if os.path.isdir(alvo):
                shutil.rmtree(alvo)
            elif os.path.isfile(alvo):
                os.remove(alvo)
            salvo = os.path.join(guarda, nome)
            if os.path.isdir(salvo):
                shutil.copytree(salvo, alvo)
            elif os.path.isfile(salvo):
                shutil.copy2(salvo, alvo)
        shutil.rmtree(guarda, ignore_errors=True)

    print()
    if erros:
        print("%s❌ %d problema(s) nos chamados.%s" % (R, len(erros), F))
        return 1
    print("%s✅ %d chamado(s) testados%s.%s" % (V, len(tem), " com as solucoes" if solucoes else "", F))
    return 0


if __name__ == "__main__":
    sys.exit(main())
