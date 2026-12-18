# -*- coding: utf-8 -*-
"""p1: a avaliacao embaralhou os dias (shuffle) - vazamento temporal."""
from liga.cenarios import Recusa
from liga.chamados_base import limpar, rodar
from liga.nucleo import mae, serie


def abrir():
    try:
        serie()
    except FileNotFoundError:
        raise Recusa("a serie ainda nao foi gerada. Rode no terminal: make carregar")


def desfazer():
    limpar("p1")


def _honesto():
    """O teste honesto: os ultimos 20% dos dias, na ordem do tempo (sem embaralhar)."""
    from sklearn.model_selection import train_test_split
    from liga.modelos import atributos, modelo_boosting
    tab = atributos(serie())
    X = tab.drop(columns=["peso_kg"])
    y = tab["peso_kg"]
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, shuffle=False)
    modelo = modelo_boosting()
    modelo.fit(Xtr, ytr)
    prev = modelo.predict(Xte)
    datas = {d.date().isoformat() for d in Xte.index}
    return datas, float(mae(yte.to_numpy(), prev))


def conferir(aberto_em):
    try:
        saida = rodar("p1")
    except Exception as erro:          # noqa: BLE001
        return [(False, "o script quebrou: %s" % str(erro).splitlines()[-1][:160])]
    datas = saida.get("teste_datas")
    reportado = saida.get("mae")
    if not isinstance(datas, list) or not datas or reportado is None:
        return [(False, "a saida precisa de 'mae' e 'teste_datas' (a lista de dias usados no teste)")]

    honestas, mae_honesto = _honesto()
    r = []
    conjunto = set(datas)
    if conjunto != honestas:
        espalhado = sum(1 for d in datas if d not in honestas)
        r.append((False, "o teste pegou %d de %d dias que nao sao o trecho final da serie: "
                         "ele embaralhou os dias. Num teste temporal, o teste e sempre o fim da serie, em ordem"
                         % (espalhado, len(datas))))
        return r
    r.append((True, "o teste e o trecho final da serie (%d dias), na ordem do tempo, sem embaralhar" % len(datas)))

    if abs(float(reportado) - mae_honesto) < 0.5:
        r.append((True, "o erro agora e o do teste honesto: %.0f kg (antes, embaralhado, parecia bem menor)" % mae_honesto))
    else:
        r.append((False, "o erro informado (%.0f kg) nao bate com o do teste honesto (%.0f kg): confira o que voce mediu"
                         % (float(reportado), mae_honesto)))
    return r
