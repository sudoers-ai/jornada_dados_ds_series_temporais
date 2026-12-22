# -*- coding: utf-8 -*-
"""
Executa os notebooks da trilha, em ordem, do jeito que o aluno faria.
Ferramenta de quem MANTEM o repositorio:

    make testar-trilha                             (roda tudo e confere)
    make testar-trilha args=--salvar               (grava os executados em saida/)
    args=--gerar-referencia regrava liga/referencia.json (so com a pasta privada
    sobreposta: scripts/trilha_privada.sh)

Os notebooks originais NAO sao alterados. Antes, apaga as entregas (resultados/).
Falha se uma celula der erro, se uma conferencia nao fechar ou se ela passar
ANTES de o notebook da etapa rodar.
"""
import glob
import os
import subprocess
import sys
import time

import nbformat
from nbconvert.preprocessors import ExecutePreprocessor

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga.conferir import conferiu              # noqa: E402
from liga.etapas import ETAPAS, notebook        # noqa: E402
from liga.nucleo import C, F, R, V              # noqa: E402


def apagar_entregas():
    for arq in glob.glob(os.path.join(RAIZ, "resultados", "*.json")):
        os.remove(arq)


def main():
    salvar = "--salvar" in sys.argv
    if "--gerar-referencia" in sys.argv:
        return subprocess.call([sys.executable, os.path.join(RAIZ, "scripts", "gerar_referencia.py")])
    if not os.path.exists(os.path.join(RAIZ, "liga", "referencia.json")):
        subprocess.check_call([sys.executable, os.path.join(RAIZ, "scripts", "gerar_referencia.py")])
    import liga.conferir as cf
    cf._REF = None
    apagar_entregas()
    for n, _, _ in ETAPAS:
        if conferiu(n):
            print("%s❌ a prova da etapa %d passa antes de o notebook rodar%s" % (R, n, F))
            return 1
        inicio = time.time()
        nb = nbformat.read(os.path.join(RAIZ, notebook(n)), as_version=4)
        try:
            ExecutePreprocessor(timeout=1800, kernel_name="python3").preprocess(
                nb, {"metadata": {"path": os.path.join(RAIZ, "notebooks")}})
        except Exception as e:      # noqa: BLE001
            print("%s❌ %s: %s%s" % (R, notebook(n), str(e)[-1500:], F))
            return 1
        finally:
            if salvar:
                os.makedirs(os.path.join(RAIZ, "saida"), exist_ok=True)
                nbformat.write(nb, os.path.join(RAIZ, "saida", os.path.basename(notebook(n))))
        if not conferiu(n):
            print("%s❌ a etapa %d nao passou depois de rodar o notebook%s" % (R, n, F))
            conferiu(n, silencioso=False)
            return 1
        print("%s✅ %s%s %s(%.0fs)%s" % (V, notebook(n), F, C, time.time() - inicio, F), flush=True)
    return 0 if conferiu(None, silencioso=False) else 1


if __name__ == "__main__":
    raise SystemExit(main())
