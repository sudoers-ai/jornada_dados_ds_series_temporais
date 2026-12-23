# -*- coding: utf-8 -*-
"""
Executa os notebooks da trilha, em ordem, com a «Sua vez» preenchida.
Ferramenta de quem MANTEM o repositorio (precisa da pasta privada sobreposta por
scripts/trilha_privada.sh):

    make testar-com-solucao SOLUCOES=<pasta>
    args=--gerar-referencia regrava liga/referencia.json

Os notebooks originais NAO sao alterados. Antes, apaga as entregas (resultados/).
Falha se uma celula der erro, se uma conferencia nao fechar ou se ela passar
ANTES de a «Sua vez» da etapa ser preenchida.

Sem a pasta privada, use tests/testar_sem_solucao.py (como vem, tudo reprova).
"""
import glob
import os
import subprocess
import sys
import time

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga.conferir import conferiu              # noqa: E402
from liga.etapas import ETAPAS, notebook        # noqa: E402
from liga.nucleo import C, F, R, V              # noqa: E402


def apagar_entregas():
    for arq in glob.glob(os.path.join(RAIZ, "resultados", "*.json")):
        os.remove(arq)


def main():
    if "--gerar-referencia" in sys.argv:
        return subprocess.call([sys.executable, os.path.join(RAIZ, "scripts", "gerar_referencia.py")])
    if not os.path.exists(os.path.join(RAIZ, "liga", "referencia.json")):
        subprocess.check_call([sys.executable, os.path.join(RAIZ, "scripts", "gerar_referencia.py")])
    import liga.conferir as cf
    cf._REF = None
    try:
        from liga import gabarito
    except ImportError:
        print("%s❌ sem as respostas nao ha como rodar a trilha completa: use tests/testar_sem_solucao.py%s" % (R, F))
        return 1
    apagar_entregas()
    for n, _, _ in ETAPAS:
        if conferiu(n):
            print("%s❌ a prova da etapa %d passa antes de a «Sua vez» ser preenchida%s" % (R, n, F))
            return 1
        inicio = time.time()
        if not gabarito.executar(n):
            return 1
        if not conferiu(n):
            print("%s❌ a etapa %d nao passou com a «Sua vez» preenchida%s" % (R, n, F))
            conferiu(n, silencioso=False)
            return 1
        print("%s✅ %s%s %s(%.0fs)%s" % (V, notebook(n), F, C, time.time() - inicio, F), flush=True)
    return 0 if conferiu(None, silencioso=False) else 1


if __name__ == "__main__":
    raise SystemExit(main())
