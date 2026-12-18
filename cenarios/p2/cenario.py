# -*- coding: utf-8 -*-
"""p2: o modelo foi comparado com o baseline mais fraco, nao com o mais forte."""
from liga.cenarios import Recusa
from liga.chamados_base import limpar, rodar
from liga.nucleo import fazer_cortes, regua, serie

NOMES = {"naive": "ingenuo (repete o ultimo dia)",
         "sazonal": "sazonal (repete a semana passada)",
         "media_movel": "media movel de 7 dias"}


def abrir():
    try:
        serie()
    except FileNotFoundError:
        raise Recusa("a serie ainda nao foi gerada. Rode no terminal: make carregar")


def desfazer():
    limpar("p2")


def conferir(aberto_em):
    from liga.modelos import backtest_ml, modelo_boosting
    try:
        saida = rodar("p2")
    except Exception as erro:          # noqa: BLE001
        return [(False, "o script quebrou: %s" % str(erro).splitlines()[-1][:160])]

    baselines = saida.get("baselines")
    mae_modelo = saida.get("mae_modelo")
    bar = saida.get("baseline_bar")
    bateu = saida.get("bateu")
    if not isinstance(baselines, dict) or mae_modelo is None or bar is None:
        return [(False, "a saida precisa de 'baselines' (os 3), 'mae_modelo', 'baseline_bar' e 'bateu'")]

    s = serie()
    cortes = fazer_cortes(s)
    reg = regua(s, cortes)
    certos = {"naive": reg["mae_naive"], "sazonal": reg["mae_sazonal"], "media_movel": reg["mae_media_movel"]}
    mais_forte = min(certos, key=certos.get)
    mae_certo = backtest_ml(modelo_boosting, s, cortes)["mae"]

    r = []
    ruim = [k for k in certos if abs(float(baselines.get(k, 1e9)) - certos[k]) >= 0.5]
    if ruim or abs(float(mae_modelo) - mae_certo) >= 0.5:
        return [(False, "os numeros nao batem com os do backtest (mesmos cortes): confira baselines e mae_modelo")]
    r.append((True, "os 3 baselines e o erro do modelo (%.0f kg) conferem no backtest" % mae_certo))

    if bar != mais_forte:
        r.append((False, "o baseline a bater e o mais FORTE (%s, erro %.0f kg), e nao %s"
                         % (NOMES[mais_forte], certos[mais_forte], NOMES.get(bar, bar))))
        return r
    r.append((True, "o modelo e comparado com o baseline mais forte: %s (%.0f kg)" % (NOMES[mais_forte], certos[mais_forte])))

    bateu_certo = mae_certo < certos[mais_forte]
    if bool(bateu) != bateu_certo:
        r.append((False, "a conclusao 'bateu' ficou errada: o modelo %s o baseline mais forte"
                         % ("passa" if bateu_certo else "NAO passa")))
    else:
        r.append((True, "conclusao: o modelo %s o baseline mais forte" % ("ganha do" if bateu_certo else "ainda nao ganha do")))
    return r
