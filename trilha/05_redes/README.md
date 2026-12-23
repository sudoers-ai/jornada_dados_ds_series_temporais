# 5️⃣ Redes

> ⬅️ Anterior: [4. Boosting com lags](../04_boosting_lags/README.md) · [README principal](../../README.md) · Etapa 5 de 6

| | |
|---|---|
| **Notebook** | `notebooks/05_redes.ipynb` |
| **Você constrói** | uma rede neural simples (MLP) sobre os mesmos atributos |
| **A prova** | `make conferir e=5` |
| **Tempo** | 30 minutos |

## 🎯 Por que esta etapa existe

A terceira família: uma **rede neural simples**. A regra do jogo é entrar na **mesma tabela de comparação**, com os mesmos cortes — mesmo que não seja a melhor. Em dados pequenos, muitas vezes a rede perde para o boosting, e está tudo bem: o valor está em comparar.

## 📺 Antes de começar

Esta etapa ainda não tem uma aula dedicada no canal. O roteiro é suficiente.

## ▶️ Passo a passo

1. Abra o notebook `05_redes.ipynb`.
2. Leia a 5.1: a rede com escala (`StandardScaler`) e semente fixa.
3. Meça a rede nos mesmos cortes (é a sua vez) e compare as três famílias na 5.2.
4. Rode a célula de entrega e confira.

## ✅ A prova

```bash
make conferir e=5
```

```text
  ✅ rede = ... kg, como esperado
  a rede entra na mesma tabela de comparação, mesmo que não seja a melhor.

✅ Etapa 5 concluida!
```

O `make conferir e=5` lê a sua entrega (`resultados/05.json`), gravada pelo
notebook, e compara com o número de referência. Sem a célula «Sua vez» preenchida e o notebook rodado, não há entrega, e a
prova reprova: é assim que nenhuma etapa passa só por subir o ambiente. Quem já tinha concluído a etapa antes continua com ela concluída.

## ✋ Sua vez

Depois da seção 5.1, meça a rede (`modelo_rede`) nos mesmos atributos e cortes do boosting e guarde em `resultado`. São cerca de 5 minutos.

O notebook roda inteiro mesmo sem isso, mas a etapa só passa com a célula **✋ Sua vez** preenchida. Quem já tinha concluído a etapa antes continua com ela concluída.

Para pensar (não entra na conferência, leve para a aula):

- A rede ganhou do boosting? E do baseline? O que isso diz sobre o tamanho dos dados?
- Por que fixar a semente e a escala importa para a comparação ser justa?

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| um MAE diferente | Use `modelo_rede` (MLP com `StandardScaler` e `random_state=42`) |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=5` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] `make conferir e=5` terminou com **✅ Etapa 5 concluída**
* [ ] Preenchi a célula **Sua vez** e pensei nas perguntas

---

# ➡️ Continue em [6. A previsão em uso](../06_previsao_em_uso/README.md)
