# O "peso de 7 dias atras" saiu trocado

**De:** Diego, da Engenharia de Dados

> Montei a coluna com o peso de 7 dias atras para o pessoal da previsao, mas
> eles reclamaram que, em varias datas, o numero e de outro dia. O parceiro
> manda a serie em `chamados/serie_parceiro.csv` e, agora que reparei, faltam
> alguns dias nela. O `chamados/j2.py` usa `.shift(7)`. Da para alinhar certo?

**Esta resolvido quando:** em todas as datas testadas, o lag de 7 bate com o peso de 7 dias de calendario antes.

## Como resolver

1. Abra o `chamados/j2.py`.
2. Garanta que a serie tenha **um dia para cada data** antes de voltar 7 posicoes.
3. Confira: `make conferir c=j2`

Nao preencha os buracos com numero inventado: o que importa e o alinhamento das datas.
