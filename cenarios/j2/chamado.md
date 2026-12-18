# O "peso de 7 dias atrás" saiu trocado

**De:** Diego, da Engenharia de Dados

> Montei a coluna com o peso de 7 dias atrás para o pessoal da previsão, mas
> eles reclamaram que, em várias datas, o número é de outro dia. O parceiro
> manda a série em `chamados/serie_parceiro.csv` e, agora que reparei, faltam
> alguns dias nela. O `chamados/j2.py` usa `.shift(7)`. Da para alinhar certo?

**Está resolvido quando:** em todas as datas testadas, o lag de 7 bate com o peso de 7 dias de calendário antes.

## Como resolver

1. Abra o `chamados/j2.py`.
2. Garanta que a série tenha **um dia para cada data** antes de voltar 7 posições.
3. Confira: `make conferir c=j2`

Não preencha os buracos com número inventado: o que importa é o alinhamento das datas.
