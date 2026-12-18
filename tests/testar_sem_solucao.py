# -*- coding: utf-8 -*-
"""
Prova publica (roda nos servidores gratuitos do GitHub): confere que, SEM
nenhuma entrega gravada, todas as 6 etapas da trilha REPROVAM. E a garantia
de que o repositorio publico nao traz resposta vazada.

    make testar-sem-solucao   (etapas reprovam + chamados reprovam + testar-docs)

So LE: guarda a pasta resultados/ do aluno (se houver) e devolve no fim.
Nao imprime nenhum numero nem resposta: so o nome da etapa e reprovado/ok.
"""
import os
import shutil
import sys
import tempfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga.conferir import conferiu              # noqa: E402
from liga.etapas import ETAPAS, nome            # noqa: E402
from liga.nucleo import R, V, F                 # noqa: E402


def main():
    guarda = tempfile.mkdtemp()
    origem = os.path.join(RAIZ, "resultados")
    guardou = False
    if os.path.isdir(origem):
        shutil.move(origem, os.path.join(guarda, "resultados"))
        guardou = True

    vazaram = []
    try:
        for n, _, _ in ETAPAS:
            if conferiu(n):
                vazaram.append(n)
                print("  %s❌%s etapa %d (%s) passou SEM entrega" % (R, F, n, nome(n)))
            else:
                print("  %s✅%s etapa %d reprova sem entrega" % (V, F, n))
    finally:
        alvo = os.path.join(RAIZ, "resultados")
        if os.path.isdir(alvo):
            shutil.rmtree(alvo)
        if guardou:
            shutil.move(os.path.join(guarda, "resultados"), alvo)
        shutil.rmtree(guarda, ignore_errors=True)

    print()
    if vazaram:
        print("%s❌ %d etapa(s) passaram sem entrega (resposta vazada?).%s" % (R, len(vazaram), F))
        return 1
    print("%s✅ as %d etapas reprovam sem entrega.%s" % (V, len(ETAPAS), F))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
