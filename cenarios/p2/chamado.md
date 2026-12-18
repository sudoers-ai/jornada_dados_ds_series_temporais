# O modelo ganhou do baseline, mas do baseline errado

**De:** Rui, da Gerencia

> O relatorio diz que o modelo novo "bate o baseline com folga". Mas o baseline
> que ele usou e o mais bobo de todos (repetir o ultimo dia). O pessoal de
> series temporais me disse que a serie tem padrao semanal forte, e que o
> baseline justo e outro. Assim do jeito que esta, qualquer coisa ganha. O
> calculo esta em `chamados/p2.py`. Da para comparar com o baseline certo?

**Esta resolvido quando:** o modelo e comparado com o baseline mais forte (o de menor erro), e a conclusao diz se ele ganha desse.

## Como resolver

1. Abra o `chamados/p2.py`.
2. Veja os tres baselines (ingenuo, sazonal, media movel) e qual tem o MENOR erro.
3. Compare o modelo com esse — o mais dificil de bater.
4. Confira: `make conferir c=p2`

Ganhar do baseline mais fraco nao prova nada.
