# -*- coding: utf-8 -*-
"""s3: quanto historico treinar - janela expansiva vs deslizante (mesmos cortes)."""
from liga.cenarios import Recusa
from liga.chamados_base import limpar, rodar
from liga.nucleo import fazer_cortes, serie

OPCOES = {"expansiva": None, "365": 365, "90": 90}   # dias de treino antes de cada corte


def abrir():
    try:
        serie()
    except FileNotFoundError:
        raise Recusa("a serie ainda nao foi gerada. Rode no terminal: make carregar")


def desfazer():
    limpar("s3")


def conferir(aberto_em):
    from liga.modelos import backtest_ml_janela, modelo_boosting
    try:
        saida = rodar("s3")
    except Exception as erro:          # noqa: BLE001
        return [(False, "o script quebrou: %s" % str(erro).splitlines()[-1][:160])]
    maes = saida.get("maes")
    escolha = saida.get("escolha")
    if not isinstance(maes, dict) or escolha is None:
        return [(False, "a saida precisa de 'maes' (por janela de treino) e 'escolha'")]

    s = serie()
    cortes = fazer_cortes(s)
    certos = {k: backtest_ml_janela(modelo_boosting, s, cortes, dias_treino=v)["mae"] for k, v in OPCOES.items()}
    certo = min(certos, key=certos.get)

    r = []
    for k in OPCOES:
        if k not in maes or abs(float(maes[k]) - certos[k]) >= 0.5:
            return [(False, "o erro da janela '%s' nao bate com o backtest (esperado %.0f kg): "
                           "meca todas nos MESMOS cortes, mudando so o treino" % (k, certos[k]))]
    r.append((True, "os erros das janelas conferem: " + ", ".join("%s=%.0f kg" % (k, certos[k]) for k in OPCOES)))

    if str(escolha).strip() != certo:
        r.append((False, "a janela de menor erro e '%s' (%.0f kg), e nao '%s': treinar com %s"
                         % (certo, certos[certo], escolha,
                            "todo o historico" if OPCOES[certo] is None else "os ultimos %s dias" % certo)))
        return r
    r.append((True, "decisao: a janela '%s' tem o menor erro (%.0f kg) e e a escolhida" % (certo, certos[certo])))
    return r
