# -*- coding: utf-8 -*-
"""
Chamado p3: quebrar o erro por dia da semana.

O relatorio mostra um unico erro medio para a semana toda - e um dia ruim some
nessa media. O codigo abaixo ate monta um dicionario por dia, mas repete o
MESMO numero (a media geral) para os 7 dias: nao agrupou por dia da semana.
Conserte para cada dia ter o seu proprio erro.

Rode e confira:  make conferir c=p3
"""
import json
import os

from liga.chamados_base import SAIDA
from liga.modelos import modelo_boosting, prever_backtest

det = prever_backtest(modelo_boosting)
erro = (det["real"] - det["previsto"]).abs()

# BUG: a media geral, repetida para os 7 dias. Nao agrupa por dia da semana.
mae_geral = float(erro.mean())
mae_por_dia = {str(d): mae_geral for d in range(7)}

saida = {"mae_por_dia": mae_por_dia}
os.makedirs(SAIDA, exist_ok=True)
with open(os.path.join(SAIDA, "chamado_p3.json"), "w", encoding="utf-8") as fh:
    json.dump(saida, fh, ensure_ascii=False, indent=2)
print("erro medio geral: %.0f kg (repetido para os 7 dias - conserte!)" % mae_geral)
