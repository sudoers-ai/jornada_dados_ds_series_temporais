# -*- coding: utf-8 -*-
"""j3: a media movel usou o proprio dia - vazamento temporal."""
import numpy as np
import pandas as pd

from liga.cenarios import Recusa
from liga.chamados_base import ALVO, limpar, rodar
from liga.nucleo import serie


def abrir():
    try:
        serie()
    except FileNotFoundError:
        raise Recusa("a serie ainda nao foi gerada. Rode no terminal: make carregar")


def desfazer():
    limpar("j3")


def conferir(aberto_em):
    s = serie()
    alvo = s.iloc[-ALVO:]
    try:
        saida = rodar("j3")
    except Exception as erro:          # noqa: BLE001
        return [(False, "o script quebrou: %s" % str(erro).splitlines()[-1][:160])]
    prev = saida.get("previsoes")
    if not isinstance(prev, dict) or len(prev) != len(alvo):
        return [(False, "a saida precisa de 'previsoes': um dicionario data -> previsao, para a ultima semana")]

    r = []
    usa_proprio = passado = 0
    exemplo = None
    for d in alvo.index:
        iso = d.date().isoformat()
        pos = s.index.get_loc(d)
        so_passado = float(s.iloc[pos - 7:pos].mean())          # 7 dias ANTES, sem o dia
        com_proprio = float(s.iloc[pos - 6:pos + 1].mean())     # inclui o proprio dia
        achado = prev.get(iso)
        if achado is None:
            return [(False, "falta a previsao do dia %s" % iso)]
        achado = float(achado)
        if abs(achado - com_proprio) < 0.5 and abs(achado - so_passado) > 0.5:
            usa_proprio += 1
            if exemplo is None:
                exemplo = (iso, achado, so_passado)
        elif abs(achado - so_passado) < 0.5:
            passado += 1
    if usa_proprio:
        i, a, e = exemplo
        r.append((False, "em %d dias a media ainda inclui o proprio dia (ex. %s: %.0f; so com o passado seria %.0f)"
                         % (usa_proprio, i, a, e)))
    elif passado == len(alvo):
        r.append((True, "a previsao de cada dia usa so os 7 dias ANTERIORES, sem olhar o proprio dia"))
    else:
        r.append((False, "a previsao de algum dia nao e a media dos 7 dias anteriores: confira a janela"))
    return r
