# -*- coding: utf-8 -*-
"""
Gera a serie DIARIA do peso transportado pela Liga Sudoers, em quilos.

Determinista: a mesma semente (SEMENTE) e o mesmo intervalo de datas dao
EXATAMENTE os mesmos numeros em qualquer maquina. E por isso que a prova de
cada etapa pode comparar o seu resultado com um numero fixo.

A serie tem, de proposito, tudo o que uma serie real tem:
  - tendencia  (a Liga cresce devagar ano a ano)
  - sazonalidade semanal  (caminhao sai vazio na 2a, cheio na 6a, pouco no fim de semana)
  - sazonalidade anual  (meio do ano movimenta mais)
  - feriados  (quase nao sai carga)
  - eventos da Liga  (datas fixas com pico de carga)
  - ruido

    python -m gerador.serie_peso dados/serie_peso.csv
"""
import sys

import numpy as np
import pandas as pd

SEMENTE = 42
INICIO = "2020-01-01"
FIM = "2024-12-31"

NIVEL_BASE = 1000.0
TENDENCIA_DIA = 0.15

# fator por dia da semana: 2a(0) sai vazio, 6a(4) cheio, fim de semana fraco
FATOR_SEMANA = np.array([0.80, 0.95, 1.05, 1.15, 1.25, 0.70, 0.50])

# feriados nacionais (mes, dia): quase nao ha transporte
FERIADOS = {(1, 1), (4, 21), (5, 1), (9, 7), (10, 12), (11, 2), (11, 15), (12, 25)}
MEIO_FERIADO = {(12, 24), (12, 31)}

# eventos da Liga (mes, dia): mutirao de entregas, pico de carga
EVENTOS = {(3, 15): 1.7, (6, 20): 1.5, (11, 11): 1.9}


def gerar():
    """Devolve um DataFrame com as colunas data (datetime) e peso_kg (int)."""
    rng = np.random.default_rng(SEMENTE)
    datas = pd.date_range(INICIO, FIM, freq="D")
    t = np.arange(len(datas))

    tendencia = NIVEL_BASE + TENDENCIA_DIA * t
    semanal = FATOR_SEMANA[datas.dayofweek.to_numpy()]
    dia_do_ano = datas.dayofyear.to_numpy()
    anual = 1.0 + 0.20 * np.sin(2 * np.pi * (dia_do_ano - 80) / 365.0)

    feriado = np.ones(len(datas))
    evento = np.ones(len(datas))
    for i, d in enumerate(datas):
        chave = (d.month, d.day)
        if chave in FERIADOS:
            feriado[i] = 0.35
        elif chave in MEIO_FERIADO:
            feriado[i] = 0.55
        if chave in EVENTOS:
            evento[i] = EVENTOS[chave]

    ruido = 1.0 + rng.normal(0.0, 0.05, len(datas))
    peso = tendencia * semanal * anual * feriado * evento * ruido
    peso = np.clip(np.rint(peso), 50, None).astype(int)

    return pd.DataFrame({"data": datas, "peso_kg": peso})


def main():
    destino = sys.argv[1] if len(sys.argv) > 1 else "dados/serie_peso.csv"
    df = gerar()
    df.to_csv(destino, index=False)
    print("escrito: %s (%d dias, de %s a %s)"
          % (destino, len(df), df["data"].min().date(), df["data"].max().date()))


if __name__ == "__main__":
    main()
