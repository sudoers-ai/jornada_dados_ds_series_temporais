# A media do erro esconde o dia em que erramos mais

**De:** Marina, da Logistica

> O relatorio mostra um erro medio so para a semana toda. Mas na pratica tem
> dia que a previsao erra muito mais que os outros - desconfio de um dia
> especifico. Com um numero so eu nao consigo ver isso. O calculo esta em
> `chamados/p3.py`. Da para mostrar o erro separado por dia da semana?

**Esta resolvido quando:** o erro aparece quebrado por dia da semana (segunda a domingo) e bate com o do backtest.

## Como resolver

1. Abra o `chamados/p3.py`.
2. Em vez de uma media unica, agrupe o erro **por dia da semana**.
3. Use o valor absoluto do erro (|real - previsto|).
4. Confira: `make conferir c=p3`

Um numero so e uma media de medias: ele apaga o dia ruim.
