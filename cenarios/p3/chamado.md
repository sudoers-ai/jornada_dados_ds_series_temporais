# A média do erro esconde o dia em que erramos mais

**De:** Marina, da Logística

> O relatório mostra um erro médio só para a semana toda. Mas na prática tem
> dia que a previsão erra muito mais que os outros - desconfio de um dia
> específico. Com um número só eu não consigo ver isso. O cálculo está em
> `chamados/p3.py`. Da para mostrar o erro separado por dia da semana?

**Está resolvido quando:** o erro aparece quebrado por dia da semana (segunda a domingo) e bate com o do backtest.

## Como resolver

1. Abra o `chamados/p3.py`.
2. Em vez de uma média única, agrupe o erro **por dia da semana**.
3. Use o valor absoluto do erro (|real - previsto|).
4. Confira: `make conferir c=p3`

Um número só é uma média de médias: ele apaga o dia ruim.
