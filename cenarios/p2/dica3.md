**Como resolver**

Os três baselines já vêm de `regua()`. Escolha o de menor erro e compare o
modelo com ele:

```python
baselines = {"naive": reg["mae_naive"], "sazonal": reg["mae_sazonal"],
             "media_movel": reg["mae_media_movel"]}
baseline_bar = min(baselines, key=baselines.get)   # o mais forte
bateu = mae_modelo < baselines[baseline_bar]
```
