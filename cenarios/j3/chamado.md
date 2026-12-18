# A previsão fica ótima no teste e some na prática

**De:** Marina, da Logística

> O painel diz que a previsão da média móvel erra pouquíssimo. Mas, quando
> uso para a semana que ainda não aconteceu, o erro é bem maior. Parece bom
> demais no teste. O cálculo está em `chamados/j3.py`. Pode dar uma olhada?

**Está resolvido quando:** a previsão de cada dia usa só os 7 dias anteriores, sem incluir o próprio dia.

## Como resolver

1. Abra o `chamados/j3.py`.
2. Faça a média móvel olhar só o **passado** de cada dia.
3. Confira: `make conferir c=j3`

O erro vai subir um pouco — e isso é esperado: agora ele é honesto.
