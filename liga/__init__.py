# -*- coding: utf-8 -*-
"""
Ferramentas da disciplina de Series Temporais. Nos notebooks:

    from liga import serie, fazer_cortes, regua, entregar, conferir, progresso
    from liga.modelos import backtest_sarima, backtest_ml, intervalo_frota

    serie()                      -> a serie diaria do peso (pandas Series)
    fazer_cortes(s)              -> os cortes que avancam no tempo (backtesting)
    regua(s, cortes)             -> os baselines (naive, sazonal, media movel)
    entregar(1, {...})           -> grava a sua entrega da etapa
    conferir(1)                  -> a prova da etapa 1
    progresso()                  -> o seu placar na trilha

O codigo de cada uma esta em liga/*.py: sao poucas linhas, e os notebooks
constroem o raciocinio em cima delas.
"""
from liga.nucleo import serie, fazer_cortes, regua, mae, HORIZONTE, N_CORTES  # noqa: F401
from liga.entrega import entregar, ler_entrega, apagar                        # noqa: F401
from liga.conferir import conferir                                            # noqa: F401
from liga.progresso import progresso                                          # noqa: F401
