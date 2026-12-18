# Integração com o app (Jornada)

> ⬅️ [README principal](../README.md)

Para quem mantém a Jornada. O aluno não precisa ler isto.

Este repositório é **autocontido** e não sabe de moedas, prazos nem notas:
quem cuida disso é o app. O contrato é simples.

- **As etapas que contam:** 6 (de 1 a 6). O passo a passo vale 5 na nota.
- **A prova de cada etapa:** `make conferir e=N` sai com código 0 (passou) ou
  1 (falhou), e a última linha em português diz o resultado.
- **Os chamados:** `make conferir c=j1` no mesmo contrato. Júnior pronto
  (j1, j2, j3); Pleno e Sênior virão.
- **Determinismo:** a série é gerada por semente fixa; as provas comparam com
  números fixos (`liga/referencia.json`). Mesmo resultado em qualquer máquina.

A entrada proposta para o `catalogo.json` do app está junto da equipe da
Jornada (as 6 etapas, na ordem acima).
