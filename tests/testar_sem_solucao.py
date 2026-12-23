# -*- coding: utf-8 -*-
"""
Prova publica (roda nos servidores gratuitos do GitHub): do jeito que o aluno
recebe, nenhuma das 6 etapas passa, nem depois de rodar o notebook inteiro. E a
garantia de que o repositorio publico nao traz a «Sua vez» resolvida.

    make testar-sem-solucao   (etapas reprovam + chamados reprovam + testar-docs)

Os notebooks originais NAO sao alterados. Guarda a pasta resultados/ do aluno
(se houver) e devolve no fim. Nao imprime numero nem resposta: so o nome da
etapa e reprovado/ok.
"""
import os
import shutil
import sys
import tempfile

import nbformat
from nbconvert.preprocessors import ExecutePreprocessor

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga.conferir import conferiu              # noqa: E402
from liga.etapas import ETAPAS, nome, notebook  # noqa: E402
from liga.nucleo import R, V, F                 # noqa: E402


def rodar(n):
    """Roda o notebook como vem (nada preenchido), so na memoria."""
    nb = nbformat.read(os.path.join(RAIZ, notebook(n)), as_version=4)
    if not any(c.cell_type == "code" and c.source.startswith("# ✋ SUA VEZ") for c in nb.cells):
        raise AssertionError("sem a celula «Sua vez»")
    ExecutePreprocessor(timeout=1800, kernel_name="python3").preprocess(
        nb, {"metadata": {"path": os.path.join(RAIZ, "notebooks")}})


def main():
    guarda = tempfile.mkdtemp()
    origem = os.path.join(RAIZ, "resultados")
    guardou = False
    if os.path.isdir(origem):
        shutil.move(origem, os.path.join(guarda, "resultados"))
        guardou = True

    problemas = []
    try:
        for n, _, _ in ETAPAS:
            if conferiu(n):
                problemas.append(n)
                print("  %s❌%s etapa %d (%s) passou SEM entrega" % (R, F, n, nome(n)))
                continue
            try:
                rodar(n)
            except Exception as e:      # noqa: BLE001
                problemas.append(n)
                print("  %s❌%s etapa %d: o notebook como vem deu erro: %s" % (R, F, n, str(e)[-800:]))
                continue
            if conferiu(n):
                problemas.append(n)
                print("  %s❌%s etapa %d (%s) passou SEM a «Sua vez»" % (R, F, n, nome(n)))
            else:
                print("  %s✅%s etapa %d reprova como vem" % (V, F, n))
    finally:
        alvo = os.path.join(RAIZ, "resultados")
        if os.path.isdir(alvo):
            shutil.rmtree(alvo)
        if guardou:
            shutil.move(os.path.join(guarda, "resultados"), alvo)
        shutil.rmtree(guarda, ignore_errors=True)

    print()
    if problemas:
        print("%s❌ %d etapa(s) com problema.%s" % (R, len(problemas), F))
        return 1
    print("%s✅ as %d etapas reprovam como vem.%s" % (V, len(ETAPAS), F))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
