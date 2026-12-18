# 🚨 Os chamados do dia a dia: como são feitos

> ⬅️ [README principal](../README.md)

Para quem mantém o repositório. O aluno usa só os comandos do README
(`make cenarios`, `make cenario c=j1`, `make conferir c=j1`, `make dica c=j1`).

## Um chamado é uma pasta

| Arquivo | O que é |
|---|---|
| `chamado.md` | o pedido: `# Título`, `**De:** quem pediu`, o que é "resolvido" e o passo a passo |
| `dica1.md` a `dica3.md` | onde olhar, o que está errado, como resolver |
| `modelo.py` | o script do aluno. O `make cenario` copia para `chamados/<c>.py` |
| `cenario.py` | `abrir()`, `desfazer()` e `conferir(aberto_em)`. O `conferir` roda o `chamados/<c>.py` e devolve `[(ok, texto)]` |

O motor fica em `liga/cenarios.py`; o estado do aluno, em `.cenarios.json` e na
pasta `chamados/`, os dois fora do git. A base comum (rodar o script e ler a
saída em `resultados/chamado_<c>.json`) está em `liga/chamados_base.py`.

## Os 9 chamados

Três por nível, três dicas cada. O **Júnior** abre a disciplina; o **Pleno**
pede diagnóstico; o **Sênior** pede decisão com trade-off e número.

| | Nível | Título | Situação |
|---|---|---|---|
| j1 | 🟢 Júnior | A previsão da semana ignorou a sexta-feira | ✅ pronto |
| j2 | 🟢 Júnior | O "peso de 7 dias atrás" saiu trocado | ✅ pronto |
| j3 | 🟢 Júnior | A previsão fica ótima no teste e some na prática | ✅ pronto |
| p1 | 🟡 Pleno | O erro é ótimo no teste e péssimo na prática | ✅ pronto |
| p2 | 🟡 Pleno | O modelo ganhou do baseline, mas do baseline errado | ✅ pronto |
| p3 | 🟡 Pleno | A média do erro esconde o dia em que erramos mais | ✅ pronto |
| s1 | 🔴 Sênior | Quantos caminhões para a semana que vem? | ✅ pronto |
| s2 | 🔴 Sênior | Vale a pena trocar o SARIMA pelo boosting? | ✅ pronto |
| s3 | 🔴 Sênior | Treinar com todo o histórico ou só com o mais recente? | ✅ pronto |

## As regras

* **Nenhum atalho resolve.** O defeito está no script do chamado (`chamados/<c>.py`), que o
  `make gabarito` e o `make carregar` não tocam.
* **Só vale com o chamado aberto:** sem o `make cenario`, o `make conferir c=` reprova.
* **A última linha diz o que falta**, em português: é ela que a Jornada mostra.
* **Não mexe na série.** O `make conferir` do chamado falha se `dados/serie_peso.csv` mudar.
* **Sem solução aqui:** o repositório é público. As soluções ficam num lugar privado.

## Testar

```bash
make testar-cenarios            # abre, reprova, pede as 3 dicas e desfaz cada chamado
make testar-cenarios s=PASTA    # e aplica PASTA/<c>.py (certa) e <c>.errada*.py (reprovam)
```

O teste guarda e devolve o estado do aluno, e falha se a série mudar ou se o
desfazer deixar sobra.
