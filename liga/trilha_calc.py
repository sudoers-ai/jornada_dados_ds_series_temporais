# -*- coding: utf-8 -*-
"""
A RESPOSTA oficial de cada etapa, com os parametros que o roteiro pede.

E a unica fonte da verdade: o make gabarito aplica isto, e o
scripts/gerar_referencia.py grava daqui o liga/referencia.json que a prova
usa. O notebook do aluno reconstroi o mesmo raciocinio; se ele usar outros
parametros, o numero muda e a prova aponta.
"""
from liga import modelos
from liga.nucleo import fazer_cortes, regua, serie

# parametros oficiais (os que o roteiro de cada etapa pede)
ORDER = (1, 1, 1)
SEASONAL_ORDER = (1, 0, 1, 7)
NIVEL = 0.80
CAPACIDADE_KG = 1200


def _cortes_resumo(cortes):
    return [{"treino_fim": c["treino_fim"], "teste_ini": c["teste_ini"], "teste_fim": c["teste_fim"]}
            for c in cortes]


def etapa1():
    s = serie()
    return regua(s, fazer_cortes(s))


def etapa2():
    s = serie()
    cortes = fazer_cortes(s)
    usa_futuro = any(c["teste_ini"] <= c["treino_fim"] for c in cortes)
    return {"n_cortes": len(cortes), "horizonte": modelos.HORIZONTE,
            "usa_futuro": usa_futuro, "cortes": _cortes_resumo(cortes)}


def etapa3():
    s = serie()
    return modelos.backtest_sarima(s, fazer_cortes(s), order=ORDER, seasonal_order=SEASONAL_ORDER)


def etapa4():
    s = serie()
    r = modelos.backtest_ml(modelos.modelo_boosting, s, fazer_cortes(s))
    return {"mae_boosting": r["mae"]}


def etapa5():
    s = serie()
    r = modelos.backtest_ml(modelos.modelo_rede, s, fazer_cortes(s))
    return {"mae_rede": r["mae"]}


def etapa6():
    s = serie()
    return modelos.intervalo_frota(s, fazer_cortes(s), order=ORDER, seasonal_order=SEASONAL_ORDER,
                                   nivel=NIVEL, capacidade_kg=CAPACIDADE_KG)


OFICIAL = {1: etapa1, 2: etapa2, 3: etapa3, 4: etapa4, 5: etapa5, 6: etapa6}


def resolver(n):
    return OFICIAL[int(n)]()
