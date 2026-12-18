# A previsao da semana ignorou a sexta-feira

**De:** Marina, da Logistica

> O relatorio preve o mesmo peso para todo dia da semana. So que a nossa
> segunda sai com o caminhao quase vazio e a sexta sai lotada — e o script
> `chamados/j1.py` manda o mesmo numero para os dois. Ai sobra caminhao na
> segunda e falta na sexta. Da para a previsao respeitar o dia da semana?

**Esta resolvido quando:** a previsao varia com o dia da semana, a sexta preve mais que a segunda e o erro da semana fica abaixo do da media achatada.

## Como resolver

1. Abra o `chamados/j1.py` (no JupyterLab ou no seu editor).
2. Troque a media unica por uma previsao que olhe o mesmo dia da semana anterior.
3. Confira: `make conferir c=j1`

Nao mexa na serie: o padrao por dia da semana ja esta nos dados.
