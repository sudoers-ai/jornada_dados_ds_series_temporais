# -*- coding: utf-8 -*-
"""
Chamado j2: alinhar o peso de 7 dias atras (o lag de 7).

O parceiro mandou a serie em chamados/serie_parceiro.csv, mas com alguns dias
faltando. O codigo abaixo usa .shift(7), que volta 7 LINHAS - e, com dias
faltando, 7 linhas nem sempre sao 7 dias. Conserte para o lag ser sempre 7
dias de calendario.

Rode e confira:  make conferir c=j2
"""
import json
import os

import pandas as pd

from liga.chamados_base import SAIDA, TRABALHO

p = pd.read_csv(os.path.join(TRABALHO, "serie_parceiro.csv"), parse_dates=["data"])
p = p.set_index("data")["peso_kg"].sort_index()

# BUG: shift(7) volta 7 LINHAS. Com dias faltando, isso desalinha o calendario.
lag_7 = p.shift(7)

saida = {d.date().isoformat(): (None if pd.isna(v) else float(v)) for d, v in lag_7.items()}
os.makedirs(SAIDA, exist_ok=True)
with open(os.path.join(SAIDA, "chamado_j2.json"), "w", encoding="utf-8") as fh:
    json.dump({"lags": saida}, fh, ensure_ascii=False, indent=2)
print("lags gravados em resultados/chamado_j2.json (%d datas)" % len(saida))
