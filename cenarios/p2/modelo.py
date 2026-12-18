# -*- coding: utf-8 -*-
"""
Chamado p2: comparar o modelo com o baseline certo.

O relatorio diz que o modelo "bate o baseline". So que ele comparou com o
baseline ingenuo (repetir o ultimo dia), o mais fraco de todos. A serie tem
padrao semanal forte, e o baseline justo e o de MENOR erro. Conserte a escolha
da barra a vencer.

Rode e confira:  make conferir c=p2
"""
import json
import os

from liga.chamados_base import SAIDA
from liga.modelos import backtest_ml, modelo_boosting
from liga.nucleo import fazer_cortes, regua, serie

s = serie()
cortes = fazer_cortes(s)
reg = regua(s, cortes)
baselines = {"naive": reg["mae_naive"], "sazonal": reg["mae_sazonal"], "media_movel": reg["mae_media_movel"]}
mae_modelo = backtest_ml(modelo_boosting, s, cortes)["mae"]

# BUG: fixa o baseline ingenuo (o mais fraco) como barra a vencer.
baseline_bar = "naive"
bateu = mae_modelo < baselines[baseline_bar]

saida = {"mae_modelo": mae_modelo, "baselines": baselines, "baseline_bar": baseline_bar, "bateu": bateu}
os.makedirs(SAIDA, exist_ok=True)
with open(os.path.join(SAIDA, "chamado_p2.json"), "w", encoding="utf-8") as fh:
    json.dump(saida, fh, ensure_ascii=False, indent=2)
print("modelo %.0f kg vs baseline '%s' %.0f kg -> bateu=%s"
      % (mae_modelo, baseline_bar, baselines[baseline_bar], bateu))
