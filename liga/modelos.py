# -*- coding: utf-8 -*-
"""
Os modelos de previsao, todos medidos nos MESMOS cortes (liga.nucleo.fazer_cortes):

  backtest_sarima   a previsao classica (ARIMA/SARIMA do statsmodels)
  backtest_ml       machine learning com defasagens (lags) e calendario
  intervalo_frota   a faixa de incerteza e quantos caminhoes para a semana

Tudo determinista: uma thread so (OMP/MKL=1, ver o Dockerfile) e semente fixa.
Os atributos de ML so olham >= 7 dias para tras, entao a semana inteira e
prevista de uma vez, sem realimentar a previsao (sem vazamento).
"""
import warnings

import numpy as np
import pandas as pd

from liga.nucleo import HORIZONTE, fazer_cortes, mae, serie, treino_teste

warnings.filterwarnings("ignore")

SEMENTE = 42
LAGS = (7, 14, 21)
JANELA = 7                      # media dos 7 dias que terminam 7 dias antes


# -------------------------------------------------------------- SARIMA
def backtest_sarima(s=None, cortes=None, order=(1, 1, 1), seasonal_order=(1, 0, 1, 7)):
    """Ajusta um SARIMA em cada corte e devolve o MAE no backtesting."""
    from statsmodels.tsa.statespace.sarimax import SARIMAX
    if s is None:
        s = serie()
    if cortes is None:
        cortes = fazer_cortes(s)
    reais, previstos = [], []
    for corte in cortes:
        treino, teste = treino_teste(s, corte)
        modelo = SARIMAX(treino.to_numpy(), order=order, seasonal_order=seasonal_order,
                         enforce_stationarity=False, enforce_invertibility=False)
        ajuste = modelo.fit(disp=False, maxiter=200)
        prev = ajuste.forecast(steps=len(teste))
        reais.extend(teste.to_numpy())
        previstos.extend(np.asarray(prev))
    return {"mae_sarima": round(mae(reais, previstos), 2),
            "order": list(order), "seasonal_order": list(seasonal_order)}


# -------------------------------------------------------------- features de ML
def atributos(s, lags=LAGS, janela=JANELA):
    """
    Monta a tabela de atributos de cada dia, usando SO o passado de >= 7 dias:
    defasagens (lags), media movel defasada e calendario. Assim a semana
    inteira (horizonte 7) pode ser prevista de uma vez, sem olhar o futuro.
    """
    df = pd.DataFrame({"peso_kg": s})
    for k in sorted(lags):       # a ordem em que voce escreve as defasagens nao muda o resultado
        df["lag_%d" % k] = s.shift(k)
    df["media_7_def"] = s.shift(HORIZONTE).rolling(janela).mean()
    df["dia_semana"] = s.index.dayofweek
    df["mes"] = s.index.month
    df["fim_de_semana"] = (s.index.dayofweek >= 5).astype(int)
    return df.dropna()


def backtest_ml(criar_modelo, s=None, cortes=None, lags=LAGS, janela=JANELA):
    """
    Treina um modelo de ML em cada corte e devolve o MAE no backtesting.
    'criar_modelo' e uma funcao sem argumentos que devolve um estimador novo.
    """
    if s is None:
        s = serie()
    if cortes is None:
        cortes = fazer_cortes(s)
    tab = atributos(s, lags, janela)
    X = tab.drop(columns=["peso_kg"])
    y = tab["peso_kg"]
    reais, previstos = [], []
    for corte in cortes:
        fim = s.index[corte["treino_fim_pos"] - 1]
        ini = s.index[corte["teste_ini_pos"]]
        f = s.index[corte["teste_fim_pos"] - 1]
        tr = X.index <= fim
        te = (X.index >= ini) & (X.index <= f)
        modelo = criar_modelo()
        modelo.fit(X[tr], y[tr])
        reais.extend(y[te].to_numpy())
        previstos.extend(np.asarray(modelo.predict(X[te])))
    return {"mae": round(mae(reais, previstos), 2)}


def modelo_boosting():
    from sklearn.ensemble import GradientBoostingRegressor
    return GradientBoostingRegressor(random_state=SEMENTE, n_estimators=200,
                                     max_depth=3, learning_rate=0.05)


def modelo_rede():
    from sklearn.neural_network import MLPRegressor
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    return make_pipeline(StandardScaler(),
                         MLPRegressor(hidden_layer_sizes=(32, 16), random_state=SEMENTE,
                                      max_iter=1000, early_stopping=False))


# -------------------------------------------------------------- incerteza e frota
def intervalo_frota(s=None, cortes=None, order=(1, 1, 1), seasonal_order=(1, 0, 1, 7),
                    nivel=0.80, capacidade_kg=1200):
    """
    A faixa de incerteza e a decisao de frota.

      cobertura   - fracao dos dias de teste que caem DENTRO da faixa do SARIMA
                    (deve ficar perto do nivel prometido)
      caminhoes   - para a semana seguinte ao fim da serie: teto da soma do
                    limite SUPERIOR da faixa, dividido pela capacidade do caminhao
    """
    from statsmodels.tsa.statespace.sarimax import SARIMAX
    if s is None:
        s = serie()
    if cortes is None:
        cortes = fazer_cortes(s)
    dentro = total = 0
    for corte in cortes:
        treino, teste = treino_teste(s, corte)
        ajuste = SARIMAX(treino.to_numpy(), order=order, seasonal_order=seasonal_order,
                         enforce_stationarity=False, enforce_invertibility=False).fit(disp=False, maxiter=200)
        prev = ajuste.get_forecast(steps=len(teste))
        faixa = prev.conf_int(alpha=1 - nivel)
        baixo, alto = faixa[:, 0], faixa[:, 1]
        real = teste.to_numpy()
        dentro += int(np.sum((real >= baixo) & (real <= alto)))
        total += len(real)
    # a semana que vem: ajusta na serie inteira e soma o limite superior
    ajuste = SARIMAX(s.to_numpy(), order=order, seasonal_order=seasonal_order,
                     enforce_stationarity=False, enforce_invertibility=False).fit(disp=False, maxiter=200)
    prev = ajuste.get_forecast(steps=HORIZONTE)
    alto_semana = prev.conf_int(alpha=1 - nivel)[:, 1]
    caminhoes = int(np.ceil(float(np.sum(alto_semana)) / capacidade_kg))
    return {"cobertura": round(dentro / total, 3), "nivel": nivel,
            "capacidade_kg": capacidade_kg, "caminhoes": caminhoes}


# -------------------------------------------------------------- helpers dos chamados
def prever_backtest(criar_modelo, s=None, cortes=None, lags=LAGS, janela=JANELA):
    """
    Como backtest_ml, mas devolve as previsoes POR DATA (real e previsto), para
    quebrar o erro por dia da semana, por mes, etc. Mesmos cortes, mesma tabela
    de atributos: so muda o que sai.
    """
    if s is None:
        s = serie()
    if cortes is None:
        cortes = fazer_cortes(s)
    tab = atributos(s, lags, janela)
    X = tab.drop(columns=["peso_kg"])
    y = tab["peso_kg"]
    datas, reais, previstos = [], [], []
    for corte in cortes:
        fim = s.index[corte["treino_fim_pos"] - 1]
        ini = s.index[corte["teste_ini_pos"]]
        f = s.index[corte["teste_fim_pos"] - 1]
        tr = X.index <= fim
        te = (X.index >= ini) & (X.index <= f)
        modelo = criar_modelo()
        modelo.fit(X[tr], y[tr])
        datas.extend(X.index[te])
        reais.extend(y[te].to_numpy())
        previstos.extend(np.asarray(modelo.predict(X[te])))
    return pd.DataFrame({"real": reais, "previsto": previstos}, index=pd.DatetimeIndex(datas))


def backtest_ml_janela(criar_modelo, s=None, cortes=None, dias_treino=None, lags=LAGS, janela=JANELA):
    """
    Como backtest_ml, mas com a janela de treino limitada aos ultimos
    'dias_treino' dias antes de cada corte. dias_treino=None usa TODO o passado
    (janela expansiva, o padrao da trilha). O teste e sempre o mesmo.
    """
    if s is None:
        s = serie()
    if cortes is None:
        cortes = fazer_cortes(s)
    tab = atributos(s, lags, janela)
    X = tab.drop(columns=["peso_kg"])
    y = tab["peso_kg"]
    reais, previstos = [], []
    for corte in cortes:
        fim = s.index[corte["treino_fim_pos"] - 1]
        ini = s.index[corte["teste_ini_pos"]]
        f = s.index[corte["teste_fim_pos"] - 1]
        tr = X.index <= fim
        if dias_treino is not None:
            tr = tr & (X.index > fim - pd.Timedelta(days=int(dias_treino)))
        te = (X.index >= ini) & (X.index <= f)
        modelo = criar_modelo()
        modelo.fit(X[tr], y[tr])
        reais.extend(y[te].to_numpy())
        previstos.extend(np.asarray(modelo.predict(X[te])))
    return {"mae": round(mae(reais, previstos), 2)}


def tabela_frota(niveis, s=None, cortes=None, order=(1, 1, 1), seasonal_order=(1, 0, 1, 7),
                 capacidade_kg=1200):
    """
    Para cada nivel de confianca: a cobertura medida no backtest (fracao dos dias
    de teste dentro da faixa) e quantos caminhoes para a semana que vem (teto da
    soma do limite SUPERIOR / capacidade). Ajusta cada SARIMA UMA vez so e
    reaproveita o mesmo ajuste para todos os niveis.
    """
    from statsmodels.tsa.statespace.sarimax import SARIMAX
    if s is None:
        s = serie()
    if cortes is None:
        cortes = fazer_cortes(s)
    ajustes = []
    for corte in cortes:
        treino, teste = treino_teste(s, corte)
        aj = SARIMAX(treino.to_numpy(), order=order, seasonal_order=seasonal_order,
                     enforce_stationarity=False, enforce_invertibility=False).fit(disp=False, maxiter=200)
        ajustes.append((aj.get_forecast(steps=len(teste)), teste.to_numpy()))
    aj_full = SARIMAX(s.to_numpy(), order=order, seasonal_order=seasonal_order,
                      enforce_stationarity=False, enforce_invertibility=False).fit(disp=False, maxiter=200)
    prev_full = aj_full.get_forecast(steps=HORIZONTE)
    out = {}
    for nivel in niveis:
        dentro = total = 0
        for fc, real in ajustes:
            faixa = fc.conf_int(alpha=1 - nivel)
            baixo, alto = faixa[:, 0], faixa[:, 1]
            dentro += int(np.sum((real >= baixo) & (real <= alto)))
            total += len(real)
        soma = float(np.sum(prev_full.conf_int(alpha=1 - nivel)[:, 1]))
        out[nivel] = {"cobertura": round(dentro / total, 3), "soma_alto": round(soma, 1),
                      "caminhoes": int(np.ceil(soma / capacidade_kg))}
    return out
