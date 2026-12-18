# -*- coding: utf-8 -*-
"""j1: a previsao da semana usa a media achatada e ignora o dia da semana."""
import numpy as np

from liga.chamados_base import limpar, rodar, split
from liga.cenarios import Recusa
from liga.nucleo import mae


def abrir():
    try:
        split()
    except FileNotFoundError:
        raise Recusa("a serie ainda nao foi gerada. Rode no terminal: make carregar")


def desfazer():
    limpar("j1")


def conferir(aberto_em):
    r = []
    treino, alvo = split()
    try:
        saida = rodar("j1")
    except Exception as erro:          # noqa: BLE001
        return [(False, "o script quebrou: %s" % str(erro).splitlines()[-1][:160])]
    previsoes = saida.get("previsoes")
    if not isinstance(previsoes, list) or len(previsoes) != len(alvo):
        return [(False, "a saida precisa de 'previsoes' com %d numeros (um por dia da semana)" % len(alvo))]
    previsoes = np.asarray(previsoes, dtype=float)

    achatada = float(treino.iloc[-7:].mean())
    mae_achatado = mae(alvo.to_numpy(), [achatada] * len(alvo))
    mae_aluno = mae(alvo.to_numpy(), previsoes)

    if previsoes.std() < 1.0:
        r.append((False, "a previsao ainda e quase a mesma todo dia (varia %.1f kg): ela nao olha o dia da semana"
                         % float(previsoes.std())))
    else:
        r.append((True, "a previsao agora muda com o dia da semana (varia %.0f kg entre o maior e o menor)"
                         % float(previsoes.max() - previsoes.min())))

    dias = alvo.index.dayofweek.to_numpy()
    if 4 in dias and 0 in dias:
        sexta = float(previsoes[dias == 4][0])
        segunda = float(previsoes[dias == 0][0])
        if sexta > segunda:
            r.append((True, "sexta (%.0f kg) preve mais que segunda (%.0f kg), como no historico" % (sexta, segunda)))
        else:
            r.append((False, "sexta deveria prever mais que segunda (historico), e veio %.0f contra %.0f"
                             % (sexta, segunda)))

    if mae_aluno < mae_achatado - 0.5:
        r.append((True, "o erro caiu para %.0f kg, abaixo da media achatada (%.0f kg)" % (mae_aluno, mae_achatado)))
    else:
        r.append((False, "o erro (%.0f kg) nao ficou abaixo da media achatada (%.0f kg): a previsao nao melhorou"
                         % (mae_aluno, mae_achatado)))
    return r
