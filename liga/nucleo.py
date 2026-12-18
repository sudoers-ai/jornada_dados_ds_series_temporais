# -*- coding: utf-8 -*-
"""A serie, os cortes no tempo e os baselines. Sao a base de toda a trilha."""
import os

import numpy as np
import pandas as pd

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V, A, R, C, N, F = "\033[92m", "\033[93m", "\033[91m", "\033[90m", "\033[1m", "\033[0m"

CSV = os.path.join(RAIZ, "dados", "serie_peso.csv")
HORIZONTE = 7     # prever a semana que vem
N_CORTES = 8      # 8 cortes de backtesting = as ultimas 8 semanas sao teste

_SERIE = None


def serie():
    """A serie diaria do peso transportado (kg), indexada pela data (freq diaria)."""
    global _SERIE
    if _SERIE is None:
        if not os.path.exists(CSV):
            raise FileNotFoundError(
                "A serie ainda nao foi gerada. Rode no terminal: make carregar")
        df = pd.read_csv(CSV, parse_dates=["data"])
        s = df.set_index("data")["peso_kg"].astype(float)
        s.index.freq = "D"
        _SERIE = s
    return _SERIE.copy()


def mae(real, previsto):
    """Erro absoluto medio."""
    real = np.asarray(real, dtype=float)
    previsto = np.asarray(previsto, dtype=float)
    return float(np.mean(np.abs(real - previsto)))


def fazer_cortes(s=None, n_cortes=N_CORTES, horizonte=HORIZONTE):
    """
    Os cortes do backtesting: janela que CRESCE no tempo (expanding window).

    Cada corte treina ate um dia e preve os 'horizonte' dias seguintes, sem
    nunca olhar o futuro. Os ultimos n_cortes*horizonte dias sao o teste.
    Devolve uma lista de dicionarios com as posicoes e as datas de cada corte.
    """
    if s is None:
        s = serie()
    total = len(s)
    reservado = n_cortes * horizonte
    cortes = []
    for i in range(n_cortes):
        p = total - reservado + i * horizonte     # 1a posicao de teste
        cortes.append({
            "i": i,
            "treino_ini": 0,
            "treino_fim_pos": p,                   # exclusivo
            "teste_ini_pos": p,
            "teste_fim_pos": p + horizonte,        # exclusivo
            "treino_fim": s.index[p - 1].date().isoformat(),
            "teste_ini": s.index[p].date().isoformat(),
            "teste_fim": s.index[p + horizonte - 1].date().isoformat(),
        })
    return cortes


def treino_teste(s, corte):
    """A serie de treino e a de teste de um corte."""
    return s.iloc[:corte["treino_fim_pos"]], s.iloc[corte["teste_ini_pos"]:corte["teste_fim_pos"]]


def regua(s=None, cortes=None):
    """
    Os tres baselines, medidos no backtesting:
      naive         - repete o ultimo dia observado
      sazonal       - repete a mesma semana anterior (periodo 7)
      media_movel   - repete a media dos ultimos 7 dias

    Devolve o MAE de cada um sobre todos os cortes juntos. O baseline a bater
    e o sazonal.
    """
    if s is None:
        s = serie()
    if cortes is None:
        cortes = fazer_cortes(s)
    reais, p_naive, p_sazonal, p_media = [], [], [], []
    for corte in cortes:
        treino, teste = treino_teste(s, corte)
        h = len(teste)
        reais.extend(teste.to_numpy())
        p_naive.extend([treino.iloc[-1]] * h)
        p_sazonal.extend(treino.iloc[-h:].to_numpy())
        p_media.extend([treino.iloc[-7:].mean()] * h)
    return {
        "mae_naive": round(mae(reais, p_naive), 2),
        "mae_sazonal": round(mae(reais, p_sazonal), 2),
        "mae_media_movel": round(mae(reais, p_media), 2),
    }
