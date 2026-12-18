**Como resolver**

Os 7 dias anteriores a semana que você vai prever são, em ordem, a previsão de
cada dia da semana seguinte (mesma segunda, mesma terça...):

```python
previsoes = list(treino.iloc[-7:])
```

Assim cada dia da semana recebe o valor do mesmo dia da semana anterior.
