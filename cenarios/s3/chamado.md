# Treinar com todo o histórico ou só com o mais recente?

**De:** Paulo, da Logística

> Um colega disse que a Liga mudou nos últimos meses e que o modelo devia
> treinar só com os dias recentes, não com os cinco anos todos. Faz sentido?
> Ou jogar fora o histórico antigo só piora? Não quero decidir no achismo. Dá
> para medir e me dizer qual janela de treino erra menos? O cálculo está em
> `chamados/s3.py`.

**Está resolvido quando:** as três janelas (todo o histórico, últimos 365 dias, últimos 90 dias) são medidas nos mesmos cortes, e a escolha é a de menor erro.

## Como decidir

1. Abra o `chamados/s3.py`.
2. Meça o MAE do boosting com três janelas de treino: expansiva (tudo), 365 dias e 90 dias.
3. Use os **mesmos cortes** do backtest: só muda quanto treino entra, nunca o teste.
4. Escolha a janela de menor erro.
5. Confira: `make conferir c=s3`

É um trade-off: janela curta usa dados mais atuais, mas treina com pouca coisa e fica instável. Quem decide é o número.
