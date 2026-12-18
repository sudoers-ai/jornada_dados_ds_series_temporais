# Vale a pena trocar o SARIMA pelo boosting?

**De:** Mariana, da Plataforma de Dados

> Alguém rodou o boosting e disse que ele erra menos que o SARIMA, e já quer
> trocar tudo. Só que o SARIMA já nos dá a faixa de incerteza de graça (e dela
> que o Planejamento tira o número de caminhões). Trocar dá trabalho e perde
> isso. Combinamos uma regra: **só trocar se o boosting melhorar o erro em mais
> de 5%**. Dá para medir os dois do mesmo jeito e me dizer se compensa? O
> cálculo está em `chamados/s2.py`.

**Está resolvido quando:** os dois modelos são medidos nos mesmos cortes, o ganho% é calculado sobre o SARIMA, e a escolha segue a regra dos 5%.

## Como decidir

1. Abra o `chamados/s2.py`.
2. Meça o MAE do SARIMA e do boosting nos **mesmos cortes** do backtest.
3. Calcule o ganho%: `(MAE_sarima - MAE_boosting) / MAE_sarima * 100`.
4. Troque só se o ganho passar de 5%; senão, fique com o SARIMA.
5. Confira: `make conferir c=s2`

Um ganho pequeno não paga perder a faixa de incerteza que o SARIMA já entrega.
