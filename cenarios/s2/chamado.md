# Vale a pena trocar o SARIMA pelo boosting?

**De:** Fernanda, da Tecnologia

> Alguem rodou o boosting e disse que ele erra menos que o SARIMA, e ja quer
> trocar tudo. So que o SARIMA ja nos da a faixa de incerteza de graca (e dela
> que o Planejamento tira o numero de caminhoes). Trocar da trabalho e perde
> isso. Combinamos uma regra: **so trocar se o boosting melhorar o erro em mais
> de 5%**. Da para medir os dois do mesmo jeito e me dizer se compensa? O
> calculo esta em `chamados/s2.py`.

**Esta resolvido quando:** os dois modelos sao medidos nos mesmos cortes, o ganho% e calculado sobre o SARIMA, e a escolha segue a regra dos 5%.

## Como decidir

1. Abra o `chamados/s2.py`.
2. Meca o MAE do SARIMA e do boosting nos **mesmos cortes** do backtest.
3. Calcule o ganho%: `(MAE_sarima - MAE_boosting) / MAE_sarima * 100`.
4. Troque so se o ganho passar de 5%; senao, fique com o SARIMA.
5. Confira: `make conferir c=s2`

Um ganho pequeno nao paga perder a faixa de incerteza que o SARIMA ja entrega.
