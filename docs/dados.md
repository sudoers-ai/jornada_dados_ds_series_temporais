# 🧮 Como a série é gerada

> ⬅️ [README principal](../README.md)

A série é **inventada, mas determinista**: a mesma semente dá exatamente os
mesmos números em qualquer máquina. É por isso que a prova de cada etapa pode
comparar o seu resultado com um número fixo.

O gerador está em `gerador/serie_peso.py`. A série é o **peso diário
transportado pela Liga**, em quilos, de 01/01/2020 a 31/12/2024 — cerca de
cinco anos, o suficiente para ter sazonalidade anual, e não só semanal.

Cada dia é o produto de:

- um **nível com tendência** (a Liga cresce devagar);
- a **sazonalidade semanal** (segunda vazia, sexta cheia, fim de semana fraco);
- a **sazonalidade anual** (o meio do ano movimenta mais);
- os **feriados** (quase não sai carga);
- os **eventos da Liga** (datas fixas com pico de carga);
- um **ruído** pequeno, da semente fixa.

Para gerar à mão, dentro do container:

```bash
python -m gerador.serie_peso dados/serie_peso.csv
```

O `make carregar` faz isso por você. Como é determinista, apagar e gerar de
novo (`make carregar args=--limpar`) devolve a mesma série.
