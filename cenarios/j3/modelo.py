# -*- coding: utf-8 -*-
"""
Chamado j3: a previsao "media dos 7 dias anteriores" da ultima semana.

A media movel abaixo usa .rolling(7), que inclui o PROPRIO dia na janela. Para
"prever" um dia, usar o valor desse dia e trapaca (vazamento): o erro fica
lindo no teste e some na pratica. Conserte para a media olhar so o passado.

Rode e confira:  make conferir c=j3
"""
import json
import os

from liga.chamados_base import ALVO, SAIDA
from liga.nucleo import serie

s = serie()

# BUG: rolling(7) inclui o proprio dia na media -> usa informacao do dia que quer prever.
media_movel = s.rolling(7).mean()

alvo = s.iloc[-ALVO:]
previsoes = {d.date().isoformat(): float(media_movel.loc[d]) for d in alvo.index}

os.makedirs(SAIDA, exist_ok=True)
with open(os.path.join(SAIDA, "chamado_j3.json"), "w", encoding="utf-8") as fh:
    json.dump({"previsoes": previsoes}, fh, ensure_ascii=False, indent=2)
print("previsoes gravadas em resultados/chamado_j3.json (%d dias)" % len(previsoes))
