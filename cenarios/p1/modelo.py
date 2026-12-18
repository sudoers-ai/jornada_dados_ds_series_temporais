# -*- coding: utf-8 -*-
"""
Chamado p1: o teste que parece otimo mas mente.

Medimos o erro do boosting separando 20% dos dias para teste. So que o
train_test_split EMBARALHA por padrao: o teste fica com dias espalhados pela
serie inteira, colados aos do treino. O erro sai baixo demais - e some na
pratica. Conserte para o teste respeitar o tempo.

Rode e confira:  make conferir c=p1
"""
import json
import os

from sklearn.model_selection import train_test_split

from liga.chamados_base import SAIDA
from liga.modelos import atributos, modelo_boosting
from liga.nucleo import mae, serie

tab = atributos(serie())
X = tab.drop(columns=["peso_kg"])
y = tab["peso_kg"]

# BUG: por padrao train_test_split embaralha (shuffle=True). Numa serie temporal
# isso vaza o futuro para o treino e o erro do teste fica bom demais.
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=42)

modelo = modelo_boosting()
modelo.fit(Xtr, ytr)
prev = modelo.predict(Xte)

saida = {"mae": float(mae(yte.to_numpy(), prev)),
         "teste_datas": [d.date().isoformat() for d in Xte.index]}
os.makedirs(SAIDA, exist_ok=True)
with open(os.path.join(SAIDA, "chamado_p1.json"), "w", encoding="utf-8") as fh:
    json.dump(saida, fh, ensure_ascii=False, indent=2)
print("erro no teste: %.0f kg (%d dias de teste)" % (saida["mae"], len(saida["teste_datas"])))
