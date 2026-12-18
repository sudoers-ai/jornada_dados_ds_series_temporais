# O modelo ganhou do baseline, mas do baseline errado

**De:** Teresa, diretora de Operações

> O relatório diz que o modelo novo "bate o baseline com folga". Mas o baseline
> que ele usou é o mais bobo de todos (repetir o último dia). O pessoal de
> séries temporais me disse que a série tem padrão semanal forte, e que o
> baseline justo é outro. Assim do jeito que está, qualquer coisa ganha. O
> cálculo está em `chamados/p2.py`. Dá para comparar com o baseline certo?

**Está resolvido quando:** o modelo é comparado com o baseline mais forte (o de menor erro), e a conclusão diz se ele ganha desse.

## Como resolver

1. Abra o `chamados/p2.py`.
2. Veja os três baselines (ingênuo, sazonal, média móvel) e qual tem o MENOR erro.
3. Compare o modelo com esse — o mais difícil de bater.
4. Confira: `make conferir c=p2`

Ganhar do baseline mais fraco não prova nada.
