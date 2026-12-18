# -*- coding: utf-8 -*-
"""s1: quantos caminhoes para a semana - o nivel mais barato que cobre a meta."""
from liga.cenarios import Recusa
from liga.chamados_base import limpar, rodar
from liga.nucleo import fazer_cortes, serie

NIVEIS = [0.70, 0.80, 0.95]      # os niveis de confianca a comparar
ALVO = 0.85                       # a cobertura minima que a operacao exige
CAPACIDADE_KG = 1200              # quanto cada caminhao leva


def abrir():
    try:
        serie()
    except FileNotFoundError:
        raise Recusa("a serie ainda nao foi gerada. Rode no terminal: make carregar")


def desfazer():
    limpar("s1")


def _certo(tab):
    cobre = [n for n in NIVEIS if tab[n]["cobertura"] >= ALVO]
    if cobre:
        return min(cobre, key=lambda n: (tab[n]["caminhoes"], n))
    return max(NIVEIS, key=lambda n: tab[n]["cobertura"])


def conferir(aberto_em):
    from liga.modelos import tabela_frota
    try:
        saida = rodar("s1")
    except Exception as erro:          # noqa: BLE001
        return [(False, "o script quebrou: %s" % str(erro).splitlines()[-1][:160])]
    tabela = saida.get("tabela")
    escolhido = saida.get("escolhido")
    caminhoes = saida.get("caminhoes")
    if not isinstance(tabela, dict) or escolhido is None or caminhoes is None:
        return [(False, "a saida precisa de 'tabela' (por nivel), 'escolhido' e 'caminhoes'")]

    s = serie()
    tab = tabela_frota(NIVEIS, s, fazer_cortes(s), capacidade_kg=CAPACIDADE_KG)
    r = []
    for n in NIVEIS:
        celula = tabela.get(str(n)) or tabela.get("%.2f" % n)
        if not celula or abs(float(celula.get("cobertura", -9)) - tab[n]["cobertura"]) > 0.03 \
                or int(celula.get("caminhoes", -9)) != tab[n]["caminhoes"]:
            return [(False, "a tabela do nivel %.0f%% nao bate com o backtest "
                           "(cobertura %.0f%%, %d caminhoes)" % (n * 100, tab[n]["cobertura"] * 100, tab[n]["caminhoes"]))]
    r.append((True, "a tabela (cobertura e caminhoes por nivel) bate com o backtest"))

    certo = _certo(tab)
    try:
        esc = float(escolhido)
    except (TypeError, ValueError):
        esc = None
    if esc != certo:
        r.append((False, "a meta e cobrir %.0f%% gastando o minimo: o nivel certo e %.0f%% "
                         "(%d caminhoes, cobertura %.0f%%), e nao %s"
                         % (ALVO * 100, certo * 100, tab[certo]["caminhoes"], tab[certo]["cobertura"] * 100, escolhido)))
        return r
    if int(caminhoes) != tab[certo]["caminhoes"]:
        r.append((False, "o numero de caminhoes do nivel escolhido deveria ser %d" % tab[certo]["caminhoes"]))
        return r
    r.append((True, "decisao: nivel %.0f%% cobre a meta de %.0f%% (medido %.0f%%) com o minimo: %d caminhoes para a semana"
                     % (certo * 100, ALVO * 100, tab[certo]["cobertura"] * 100, tab[certo]["caminhoes"])))
    return r
