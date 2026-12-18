**Como resolver**

Reindexe a série para o intervalo de dias completo antes do `shift`:

```python
grade = pd.date_range(p.index.min(), p.index.max(), freq="D")
p = p.reindex(grade)
lag_7 = p.shift(7)
```

Nas datas sem dado o lag fica nulo — e tudo bem: o que precisa estar certo é o
alinhamento das datas que existem.
