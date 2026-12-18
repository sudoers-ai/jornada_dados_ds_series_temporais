# O erro é ótimo no teste e péssimo na prática

**De:** Bianca, de Dados & BI

> Treinei um boosting para o peso e medi o erro separando 20% dos dias para
> teste. No teste deu um erro baixinho, lindo. Mas quando uso para a semana que
> ainda não aconteceu, o erro é MUITO maior. O que dá certo no teste some na
> prática. A medição está em `chamados/p1.py`. Dá para entender por que o teste
> mente?

**Está resolvido quando:** o teste é o trecho final da série (na ordem do tempo, sem embaralhar) e o erro informado bate com o desse teste honesto.

## Como resolver

1. Abra o `chamados/p1.py`.
2. Entenda por que separar 20% **ao acaso** faz o teste parecer bom demais.
3. Separe o teste **respeitando o tempo** e meça de novo.
4. Confira: `make conferir c=p1`

O erro honesto vai ser maior — e é esse que você leva para a reunião.

<!-- videos:inicio -->
## 💡 Dica de apoio (grátis)

Esta dica é grátis: o material explica o conceito por trás do chamado, não a resposta.

- [Aula 08 - O que é Overfitting?](https://www.youtube.com/watch?v=Pixx1TFsshg)
<!-- videos:fim -->
