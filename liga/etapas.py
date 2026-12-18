# -*- coding: utf-8 -*-
"""A trilha: numero da etapa, nome e pasta do roteiro. Todas as 6 contam na nota."""

ETAPAS = [
    (1, "A serie e a regua",   "01_serie_e_regua"),
    (2, "Validar no tempo",    "02_validar_no_tempo"),
    (3, "ARIMA e SARIMA",      "03_arima_sarima"),
    (4, "Boosting com lags",   "04_boosting_lags"),
    (5, "Redes",               "05_redes"),
    (6, "A previsao em uso",   "06_previsao_em_uso"),
]


def nome(n):
    return ETAPAS[n - 1][1]


def pasta(n):
    return "trilha/%s" % ETAPAS[n - 1][2]


def notebook(n):
    return "notebooks/%s.ipynb" % ETAPAS[n - 1][2]
