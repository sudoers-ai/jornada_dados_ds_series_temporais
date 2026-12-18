# -*- coding: utf-8 -*-
"""
Chamado s3: quanto historico usar no treino.

O 'backtest_ml_janela' mede o boosting limitando o treino aos ultimos N dias
antes de cada corte (dias_treino=None usa tudo). O teste e sempre o mesmo, para
a comparacao ser justa. O codigo abaixo ja fixa a janela de 90 dias, sem
comparar com as outras. Conserte para a escolha sair do menor erro medido.

Rode e confira:  make conferir c=s3
"""
import json
import os

from liga.chamados_base import SAIDA
from liga.modelos import backtest_ml_janela, modelo_boosting

OPCOES = {"expansiva": None, "365": 365, "90": 90}
maes = {k: backtest_ml_janela(modelo_boosting, dias_treino=v)["mae"] for k, v in OPCOES.items()}

# BUG: fixa a janela de 90 dias ("mais recente"), sem olhar o erro das outras.
escolha = "90"

saida = {"maes": maes, "escolha": escolha}
os.makedirs(SAIDA, exist_ok=True)
with open(os.path.join(SAIDA, "chamado_s3.json"), "w", encoding="utf-8") as fh:
    json.dump(saida, fh, ensure_ascii=False, indent=2)
for k in OPCOES:
    print("janela %s: %.0f kg" % (k, maes[k]))
print("-> escolha: %s" % escolha)
