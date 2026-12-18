# -*- coding: utf-8 -*-
"""
Aplica a RESPOSTA pronta de uma etapa:  make gabarito e=3

Calcula o resultado oficial (liga/trilha_calc.py), grava como a sua entrega e
confere. Serve para destravar: depois, vale a pena voltar ao notebook e
entender por que aquele numero e o certo.
"""
import sys

from liga import trilha_calc
from liga.conferir import conferiu
from liga.entrega import entregar
from liga.etapas import ETAPAS
from liga.nucleo import C, F, R, V


def aplicar(etapa):
    try:
        etapa = int(etapa)
        assert 1 <= etapa <= len(ETAPAS)
    except (ValueError, AssertionError):
        print("%s❌ Nao conheco a etapa '%s'.%s Use um numero de 1 a %d." % (R, etapa, F, len(ETAPAS)))
        return False
    print("%sResolvendo a etapa %d pelo gabarito (pode levar alguns segundos)...%s" % (C, etapa, F))
    resultado = trilha_calc.resolver(etapa)
    entregar(etapa, resultado)
    print("%s✅ resposta da etapa %d aplicada a partir do gabarito.%s" % (V, etapa, F))
    return conferiu(etapa, silencioso=False)


if __name__ == "__main__":
    raise SystemExit(0 if aplicar(sys.argv[1] if len(sys.argv) > 1 else "") else 1)
