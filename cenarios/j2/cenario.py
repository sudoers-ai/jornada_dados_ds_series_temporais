# -*- coding: utf-8 -*-
"""j2: a serie do parceiro vem com dias faltando, e o lag de 7 sai desalinhado."""
import os

import numpy as np
import pandas as pd

from liga.cenarios import Recusa
from liga.chamados_base import TRABALHO, limpar, rodar
from liga.nucleo import serie

PARCEIRO = os.path.join(TRABALHO, "serie_parceiro.csv")


def _parceiro():
    """A serie do parceiro: a serie da Liga com ~1 em cada 13 dias faltando."""
    s = serie()
    manter = (np.arange(len(s)) % 13) != 5
    return s[manter]


def abrir():
    try:
        p = _parceiro()
    except FileNotFoundError:
        raise Recusa("a serie ainda nao foi gerada. Rode no terminal: make carregar")
    os.makedirs(TRABALHO, exist_ok=True)
    p.rename("peso_kg").to_frame().to_csv(PARCEIRO, index_label="data")


def desfazer():
    limpar("j2")
    if os.path.exists(PARCEIRO):
        os.remove(PARCEIRO)


def _amostra():
    """Datas de teste: as que tem o dia de 7 dias atras tambem presente no parceiro."""
    p = _parceiro()
    presentes = set(p.index)
    datas = [d for d in p.index if (d - pd.Timedelta(days=7)) in presentes]
    return datas[60:90:3], p


def conferir(aberto_em):
    if not os.path.exists(PARCEIRO):
        raise Recusa("chamados/serie_parceiro.csv sumiu: abra o chamado de novo (make cenario c=j2)")
    try:
        saida = rodar("j2")
    except Exception as erro:          # noqa: BLE001
        return [(False, "o script quebrou: %s" % str(erro).splitlines()[-1][:160])]
    lags = saida.get("lags")
    if not isinstance(lags, dict):
        return [(False, "a saida precisa de 'lags': um dicionario data -> valor de 7 dias atras")]
    datas, p = _amostra()
    valor = {d.date().isoformat(): float(v) for d, v in p.items()}
    acertos = erros = 0
    exemplo = None
    for d in datas:
        iso = d.date().isoformat()
        esperado = valor[(d - pd.Timedelta(days=7)).date().isoformat()]
        achado = lags.get(iso)
        if achado is not None and abs(float(achado) - esperado) < 0.5:
            acertos += 1
        else:
            erros += 1
            if exemplo is None:
                exemplo = (iso, achado, esperado)
    r = []
    if erros:
        i, a, e = exemplo
        r.append((False, "em %d de %d datas o lag de 7 nao bate com o peso de 7 dias antes "
                         "(ex. %s: veio %s, esperado %.0f)" % (erros, len(datas), i,
                          "nulo" if a is None else "%.0f" % float(a), e)))
    else:
        r.append((True, "nas %d datas testadas o lag de 7 bate com o peso de 7 dias de calendario antes" % len(datas)))
    return r
