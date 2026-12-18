**Como resolver**

As previsões por data vêm de `prever_backtest`. Agrupe o erro absoluto pelo dia
da semana do índice:

```python
det = prever_backtest(modelo_boosting)
erro = (det["real"] - det["previsto"]).abs()
mae_por_dia = erro.groupby(det.index.dayofweek).mean()
```

Cada chave (0 a 6) é um dia da semana; o valor é o erro médio daquele dia.
