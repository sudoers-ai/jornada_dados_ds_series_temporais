# -*- coding: utf-8 -*-
"""Base comum dos chamados do dia a dia: rodar o script do aluno e ler a saida."""
import json
import os
import runpy

from liga.nucleo import RAIZ, serie

TRABALHO = os.path.join(RAIZ, "chamados")
SAIDA = os.path.join(RAIZ, "resultados")
ALVO = 7     # os ultimos 7 dias da serie sao a "semana real" a prever


def split():
    """treino = tudo menos a ultima semana; alvo = a ultima semana (conhecida)."""
    s = serie()
    return s.iloc[:-ALVO], s.iloc[-ALVO:]


def saida_de(c):
    return os.path.join(SAIDA, "chamado_%s.json" % c)


def rodar(c):
    """Roda chamados/<c>.py como o aluno faria e devolve a saida."""
    destino = saida_de(c)
    if os.path.exists(destino):
        os.remove(destino)
    script = os.path.join(TRABALHO, c + ".py")
    if not os.path.isfile(script):
        raise RuntimeError("o arquivo chamados/%s.py sumiu: abra o chamado de novo (make cenario c=%s)" % (c, c))
    runpy.run_path(script, run_name="__main__")
    if not os.path.exists(destino):
        raise RuntimeError("o script rodou mas nao gravou resultados/chamado_%s.json" % c)
    with open(destino, encoding="utf-8") as fh:
        return json.load(fh)


def limpar(c):
    destino = saida_de(c)
    if os.path.exists(destino):
        os.remove(destino)
