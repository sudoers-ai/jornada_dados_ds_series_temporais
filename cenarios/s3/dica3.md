**Como resolver**

O `backtest_ml_janela` já limita o treino sem mexer no teste. Meça as três e
escolha a de menor erro:

```python
OPCOES = {"expansiva": None, "365": 365, "90": 90}
maes = {k: backtest_ml_janela(modelo_boosting, dias_treino=v)["mae"] for k, v in OPCOES.items()}
escolha = min(maes, key=maes.get)
```
