# -*- coding: utf-8 -*-
"""
Chamado s1: quantos caminhoes para a semana que vem.

A tabela 'tabela_frota' da, para cada nivel de confianca, a cobertura medida no
backtest e quantos caminhoes a faixa pede para a semana. A meta e cobrir 85%
dos dias gastando o MINIMO. O codigo abaixo escolhe o nivel mais barato de
todos, sem checar se ele chega a meta - e acaba deixando dias sem cobrir.
Conserte a escolha.

Rode e confira:  make conferir c=s1
"""
import json
import os

from liga.chamados_base import SAIDA
from liga.modelos import tabela_frota

NIVEIS = [0.70, 0.80, 0.95]
ALVO = 0.85
CAPACIDADE_KG = 1200

tab = tabela_frota(NIVEIS, capacidade_kg=CAPACIDADE_KG)

# BUG: pega o nivel mais barato (menos caminhoes) sem checar a meta de cobertura.
escolhido = min(NIVEIS, key=lambda n: tab[n]["caminhoes"])
caminhoes = tab[escolhido]["caminhoes"]

saida = {"alvo": ALVO, "escolhido": escolhido, "caminhoes": caminhoes,
         "tabela": {str(n): tab[n] for n in NIVEIS}}
os.makedirs(SAIDA, exist_ok=True)
with open(os.path.join(SAIDA, "chamado_s1.json"), "w", encoding="utf-8") as fh:
    json.dump(saida, fh, ensure_ascii=False, indent=2)
for n in NIVEIS:
    print("nivel %.0f%%: cobre %.0f%%, pede %d caminhoes" % (n * 100, tab[n]["cobertura"] * 100, tab[n]["caminhoes"]))
print("-> escolhido %.0f%%: %d caminhoes" % (escolhido * 100, caminhoes))
