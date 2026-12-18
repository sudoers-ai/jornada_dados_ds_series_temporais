**Como resolver**

Empurre a janela um dia para tras com `.shift(1)`, para a media pegar so os 7
dias anteriores:

```python
media_movel = s.shift(1).rolling(7).mean()
```

Assim a previsao do dia usa de ontem para tras, nunca o proprio dia.
