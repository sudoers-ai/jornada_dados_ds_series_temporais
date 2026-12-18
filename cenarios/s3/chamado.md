# Treinar com todo o historico ou so com o mais recente?

**De:** Paulo, da Operacao

> Um colega disse que a Liga mudou nos ultimos meses e que o modelo devia
> treinar so com os dias recentes, nao com os cinco anos todos. Faz sentido?
> Ou jogar fora o historico antigo so piora? Nao quero decidir no achismo. Da
> para medir e me dizer qual janela de treino erra menos? O calculo esta em
> `chamados/s3.py`.

**Esta resolvido quando:** as tres janelas (todo o historico, ultimos 365 dias, ultimos 90 dias) sao medidas nos mesmos cortes, e a escolha e a de menor erro.

## Como decidir

1. Abra o `chamados/s3.py`.
2. Meca o MAE do boosting com tres janelas de treino: expansiva (tudo), 365 dias e 90 dias.
3. Use os **mesmos cortes** do backtest: so muda quanto treino entra, nunca o teste.
4. Escolha a janela de menor erro.
5. Confira: `make conferir c=s3`

E um trade-off: janela curta usa dados mais atuais, mas treina com pouca coisa e fica instavel. Quem decide e o numero.
