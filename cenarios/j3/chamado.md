# A previsao fica otima no teste e some na pratica

**De:** Marina, da Logistica

> O painel diz que a previsao da media movel erra pouquissimo. Mas, quando
> uso para a semana que ainda nao aconteceu, o erro e bem maior. Parece bom
> demais no teste. O calculo esta em `chamados/j3.py`. Pode dar uma olhada?

**Esta resolvido quando:** a previsao de cada dia usa so os 7 dias anteriores, sem incluir o proprio dia.

## Como resolver

1. Abra o `chamados/j3.py`.
2. Faca a media movel olhar so o **passado** de cada dia.
3. Confira: `make conferir c=j3`

O erro vai subir um pouco — e isso e esperado: agora ele e honesto.
