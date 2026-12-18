**Como resolver**

A tabela ja vem de `tabela_frota(NIVEIS)`, com a cobertura e os caminhoes de
cada nivel. Filtre os que cobrem a meta e pegue o mais barato:

```python
tab = tabela_frota(NIVEIS)
cobre = [n for n in NIVEIS if tab[n]["cobertura"] >= ALVO]
escolhido = min(cobre, key=lambda n: tab[n]["caminhoes"])
caminhoes = tab[escolhido]["caminhoes"]
```
