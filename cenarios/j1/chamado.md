# A previsão da semana ignorou a sexta-feira

**De:** Marina, da Logística

> O relatório prevê o mesmo peso para todo dia da semana. Só que a nossa
> segunda sai com o caminhão quase vazio e a sexta sai lotada — e o script
> `chamados/j1.py` manda o mesmo número para os dois. Aí sobra caminhão na
> segunda e falta na sexta. Dá para a previsão respeitar o dia da semana?

**Está resolvido quando:** a previsão varia com o dia da semana, a sexta prevê mais que a segunda e o erro da semana fica abaixo do da média achatada.

## Como resolver

1. Abra o `chamados/j1.py` (no JupyterLab ou no seu editor).
2. Troque a média única por uma previsão que olhe o mesmo dia da semana anterior.
3. Confira: `make conferir c=j1`

Não mexa na série: o padrão por dia da semana já está nos dados.
