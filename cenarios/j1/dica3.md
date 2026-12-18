**Como resolver**

Os 7 dias anteriores a semana que voce vai prever sao, em ordem, a previsao de
cada dia da semana seguinte (mesma segunda, mesma terca...):

```python
previsoes = list(treino.iloc[-7:])
```

Assim cada dia da semana recebe o valor do mesmo dia da semana anterior.
