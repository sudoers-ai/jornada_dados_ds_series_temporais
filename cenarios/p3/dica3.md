**Como resolver**

As previsoes por data vem de `prever_backtest`. Agrupe o erro absoluto pelo dia
da semana do indice:

```python
det = prever_backtest(modelo_boosting)
erro = (det["real"] - det["previsto"]).abs()
mae_por_dia = erro.groupby(det.index.dayofweek).mean()
```

Cada chave (0 a 6) e um dia da semana; o valor e o erro medio daquele dia.
