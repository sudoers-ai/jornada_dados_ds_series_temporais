**Como resolver**

Calcule o ganho relativo sobre o SARIMA e compare com a margem:

```python
ganho_pct = (mae_sarima - mae_boosting) / mae_sarima * 100
escolha = "boosting" if ganho_pct > 5.0 else "sarima"
```

Meca os dois com os mesmos cortes (`backtest_sarima` e `backtest_ml`), senao a
comparacao nao e justa.
