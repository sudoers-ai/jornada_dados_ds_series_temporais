**Como resolver**

Empurre a janela um dia para trás com `.shift(1)`, para a média pegar só os 7
dias anteriores:

```python
media_movel = s.shift(1).rolling(7).mean()
```

Assim a previsão do dia usa de ontem para trás, nunca o próprio dia.
