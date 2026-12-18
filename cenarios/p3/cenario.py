# -*- coding: utf-8 -*-
"""p3: um MAE unico esconde que o erro muda com o dia da semana."""
from liga.cenarios import Recusa
from liga.chamados_base import limpar, rodar
from liga.nucleo import serie

DIAS = ["segunda", "terca", "quarta", "quinta", "sexta", "sabado", "domingo"]


def abrir():
    try:
        serie()
    except FileNotFoundError:
        raise Recusa("a serie ainda nao foi gerada. Rode no terminal: make carregar")


def desfazer():
    limpar("p3")


def conferir(aberto_em):
    from liga.modelos import modelo_boosting, prever_backtest
    try:
        saida = rodar("p3")
    except Exception as erro:          # noqa: BLE001
        return [(False, "o script quebrou: %s" % str(erro).splitlines()[-1][:160])]
    por_dia = saida.get("mae_por_dia")
    if not isinstance(por_dia, dict) or len(por_dia) != 7:
        return [(False, "a saida precisa de 'mae_por_dia': o erro de cada dia da semana (chaves 0 a 6)")]

    det = prever_backtest(modelo_boosting)
    erro = (det["real"] - det["previsto"]).abs()
    certo = erro.groupby(det.index.dayofweek).mean()

    r = []
    for d in range(7):
        achado = por_dia.get(str(d), por_dia.get(d))
        if achado is None or abs(float(achado) - float(certo[d])) >= 0.5:
            return [(False, "o erro da %s nao bate com o do backtest (veio %s, esperado %.0f kg): "
                           "quebre o erro POR DIA DA SEMANA, com o valor absoluto"
                           % (DIAS[d], "nulo" if achado is None else "%.0f" % float(achado), float(certo[d])))]
    r.append((True, "o erro esta quebrado por dia da semana e bate com o backtest"))

    pior = int(certo.idxmax())
    melhor = int(certo.idxmin())
    if certo[pior] - certo[melhor] >= 1.0:
        r.append((True, "o maior erro e na %s (%.0f kg) e o menor na %s (%.0f kg): a media unica (%.0f kg) escondia isso"
                         % (DIAS[pior], certo[pior], DIAS[melhor], certo[melhor], float(erro.mean()))))
    else:
        r.append((True, "o erro e parecido em todos os dias (de %.0f a %.0f kg)" % (certo.min(), certo.max())))
    return r
