# 🧮 De onde vem a série

> ⬅️ [README principal](../README.md)

A série é a **foto imutável** do momento `v1-historico-2020` da Liga: o passado
da loja, o **peso diário transportado** em quilos, de 01/01/2020 a 31/12/2024 —
cerca de cinco anos, o suficiente para ter sazonalidade anual, e não só semanal.

Ela chega pronta, com os **mesmos bytes em qualquer máquina** — é por isso que a
prova de cada etapa pode comparar o seu resultado com um número fixo. O serviço
`liga-dados` entrega a série da Liga num volume só de leitura, e o
`make carregar` a copia para `dados/serie_peso.csv`. O `make subir` já faz isso
por você na primeira vez.

A série tem, de propósito, tudo o que uma série real tem:

- um **nível com tendência** (a Liga cresce devagar);
- a **sazonalidade semanal** (segunda vazia, sexta cheia, fim de semana fraco);
- a **sazonalidade anual** (o meio do ano movimenta mais);
- os **feriados** (quase não sai carga);
- os **eventos da Liga** (datas fixas com pico de carga);
- um **ruído** pequeno.

Para recopiá-la do momento (ela é imutável, volta igual):

```bash
make carregar args=--limpar
```
