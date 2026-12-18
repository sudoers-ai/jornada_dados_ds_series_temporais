# -*- coding: utf-8 -*-
"""
Chamado s2: decidir entre SARIMA e boosting.

Os dois sao medidos nos mesmos cortes. A regra combinada: so trocar para o
boosting se ele melhorar o MAE em mais de 5% sobre o SARIMA - porque o SARIMA
ja entrega a faixa de incerteza, que o boosting nao da. O codigo abaixo troca
assim que o boosting fica um pouco melhor, ignorando a margem. Conserte a regra.

Rode e confira:  make conferir c=s2
"""
import json
import os

from liga.chamados_base import SAIDA
from liga.modelos import backtest_ml, backtest_sarima, modelo_boosting
from liga.nucleo import fazer_cortes, serie

MARGEM_PCT = 5.0

s = serie()
cortes = fazer_cortes(s)
mae_sarima = backtest_sarima(s, cortes)["mae_sarima"]
mae_boosting = backtest_ml(modelo_boosting, s, cortes)["mae"]
ganho_pct = (mae_sarima - mae_boosting) / mae_sarima * 100.0

# BUG: troca assim que o boosting fica um pouco melhor, sem olhar a margem.
escolha = "boosting" if mae_boosting < mae_sarima else "sarima"

saida = {"mae_sarima": mae_sarima, "mae_boosting": mae_boosting, "ganho_pct": round(ganho_pct, 2),
         "margem": MARGEM_PCT, "escolha": escolha}
os.makedirs(SAIDA, exist_ok=True)
with open(os.path.join(SAIDA, "chamado_s2.json"), "w", encoding="utf-8") as fh:
    json.dump(saida, fh, ensure_ascii=False, indent=2)
print("SARIMA %.0f kg, boosting %.0f kg, ganho %.1f%% -> escolha: %s"
      % (mae_sarima, mae_boosting, ganho_pct, escolha))
