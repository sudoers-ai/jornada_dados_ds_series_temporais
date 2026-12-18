# O erro e otimo no teste e pessimo na pratica

**De:** Bianca, da Analise de Dados

> Treinei um boosting para o peso e medi o erro separando 20% dos dias para
> teste. No teste deu um erro baixinho, lindo. Mas quando uso para a semana que
> ainda nao aconteceu, o erro e MUITO maior. O que da certo no teste some na
> pratica. A medicao esta em `chamados/p1.py`. Da para entender por que o teste
> mente?

**Esta resolvido quando:** o teste e o trecho final da serie (na ordem do tempo, sem embaralhar) e o erro informado bate com o desse teste honesto.

## Como resolver

1. Abra o `chamados/p1.py`.
2. Entenda por que separar 20% **ao acaso** faz o teste parecer bom demais.
3. Separe o teste **respeitando o tempo** e meca de novo.
4. Confira: `make conferir c=p1`

O erro honesto vai ser maior — e e esse que voce leva para a reuniao.
