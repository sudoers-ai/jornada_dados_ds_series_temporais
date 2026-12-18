# -*- coding: utf-8 -*-
"""
Gera liga/referencia.json a partir da resposta oficial (liga/trilha_calc.py).
So para quem MANTEM o repositorio, depois de mudar a trilha de proposito:

    make testar-trilha args=--gerar-referencia

Cada numero e o que a resposta oficial produz sobre a serie determinista.
CONFIRA o diff antes de commitar.
"""
import json
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, RAIZ)

from liga import trilha_calc            # noqa: E402
from liga.etapas import ETAPAS          # noqa: E402


def main():
    ref = {}
    for n, nome, _ in ETAPAS:
        print("  etapa %d (%s)..." % (n, nome), flush=True)
        ref[str(n)] = trilha_calc.resolver(n)
    with open(os.path.join(RAIZ, "liga", "referencia.json"), "w", encoding="utf-8") as fh:
        json.dump(ref, fh, indent=1, ensure_ascii=False)
        fh.write("\n")
    print("escrito: liga/referencia.json")


if __name__ == "__main__":
    main()
