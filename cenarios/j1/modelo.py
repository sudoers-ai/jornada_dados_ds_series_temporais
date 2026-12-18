# -*- coding: utf-8 -*-
"""
Chamado j1: a previsao do peso da semana que vem.

Previsao atual: a media dos ultimos 7 dias, repetida para os 7 dias. Como e
um numero so, a segunda (caminhao vazio) e a sexta (caminhao cheio) recebem a
MESMA previsao. Conserte para a previsao respeitar o dia da semana.

Rode e confira:  make conferir c=j1
"""
import json
import os

from liga.chamados_base import SAIDA, split

treino, alvo = split()

# BUG: a media dos 7 ultimos dias, igual para todo dia da semana.
media = float(treino.iloc[-7:].mean())
previsoes = [media for _ in range(len(alvo))]

os.makedirs(SAIDA, exist_ok=True)
with open(os.path.join(SAIDA, "chamado_j1.json"), "w", encoding="utf-8") as fh:
    json.dump({"previsoes": previsoes}, fh, ensure_ascii=False, indent=2)
print("previsoes gravadas em resultados/chamado_j1.json:", [round(p) for p in previsoes])
