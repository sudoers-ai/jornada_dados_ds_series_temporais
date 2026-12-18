# -*- coding: utf-8 -*-
"""s2: trocar o SARIMA pelo boosting so se o ganho passar da margem."""
from liga.cenarios import Recusa
from liga.chamados_base import limpar, rodar
from liga.nucleo import fazer_cortes, serie

MARGEM_PCT = 5.0     # so vale trocar se o boosting melhorar o MAE em mais que isso


def abrir():
    try:
        serie()
    except FileNotFoundError:
        raise Recusa("a serie ainda nao foi gerada. Rode no terminal: make carregar")


def desfazer():
    limpar("s2")


def conferir(aberto_em):
    from liga.modelos import backtest_ml, backtest_sarima, modelo_boosting
    try:
        saida = rodar("s2")
    except Exception as erro:          # noqa: BLE001
        return [(False, "o script quebrou: %s" % str(erro).splitlines()[-1][:160])]
    mae_s = saida.get("mae_sarima")
    mae_b = saida.get("mae_boosting")
    ganho = saida.get("ganho_pct")
    margem = saida.get("margem")
    escolha = saida.get("escolha")
    if None in (mae_s, mae_b, ganho, margem, escolha):
        return [(False, "a saida precisa de 'mae_sarima', 'mae_boosting', 'ganho_pct', 'margem' e 'escolha'")]

    s = serie()
    cortes = fazer_cortes(s)
    s_certo = backtest_sarima(s, cortes)["mae_sarima"]
    b_certo = backtest_ml(modelo_boosting, s, cortes)["mae"]
    ganho_certo = (s_certo - b_certo) / s_certo * 100.0

    r = []
    if abs(float(mae_s) - s_certo) > 1.0 or abs(float(mae_b) - b_certo) > 0.5:
        return [(False, "os erros nao batem com o backtest (mesmos cortes): SARIMA %.0f kg, boosting %.0f kg"
                       % (s_certo, b_certo))]
    if abs(float(ganho) - ganho_certo) > 1.0:
        return [(False, "o ganho%% deveria ser (MAE_sarima - MAE_boosting) / MAE_sarima: %.1f%%, e nao %.1f%%"
                       % (ganho_certo, float(ganho)))]
    r.append((True, "SARIMA %.0f kg, boosting %.0f kg: o boosting ganha %.1f%% nos mesmos cortes" % (s_certo, b_certo, ganho_certo)))

    if abs(float(margem) - MARGEM_PCT) > 0.01:
        r.append((False, "a regra e trocar so se o ganho passar de %.0f%%: use essa margem" % MARGEM_PCT))
        return r
    certa = "boosting" if ganho_certo > MARGEM_PCT else "sarima"
    if str(escolha).strip().lower() != certa:
        r.append((False, "o ganho (%.1f%%) %s a margem de %.0f%%, entao a escolha certa e '%s' (o SARIMA ja da a faixa de incerteza de graca)"
                         % (ganho_certo, "passa" if ganho_certo > MARGEM_PCT else "nao passa", MARGEM_PCT, certa)))
        return r
    r.append((True, "decisao: ganho de %.1f%% %s a margem de %.0f%%, logo '%s'"
                     % (ganho_certo, "acima" if certa == "boosting" else "abaixo", MARGEM_PCT, certa)))
    return r
