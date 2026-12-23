# 3️⃣ ARIMA e SARIMA

> ⬅️ Anterior: [2. Validar no tempo](../02_validar_no_tempo/README.md) · [README principal](../../README.md) · Etapa 3 de 6

| | |
|---|---|
| **Notebook** | `notebooks/03_arima_sarima.ipynb` |
| **Você constrói** | a previsão clássica SARIMA, medida no backtesting |
| **A prova** | `make conferir e=3` |
| **Tempo** | 40 minutos |

## 🎯 Por que esta etapa existe

O primeiro modelo de verdade: o **SARIMA**. O 'S' é de sazonal, e a nossa sazonalidade é semanal (período 7). A meta é clara: **bater o baseline sazonal** da etapa 1. Se um modelo com nome difícil não bate a régua, a régua vence.

## 📺 Antes de começar

Esta etapa ainda não tem uma aula dedicada no canal. O roteiro é suficiente.

## ▶️ Passo a passo

1. Abra o notebook `03_arima_sarima.ipynb`.
2. Na 3.1, escreva `order` e `seasonal_order` (é a sua vez) e rode o backtesting.
3. Rode a 3.2 e veja se bateu a régua.
4. Rode a célula de entrega e confira.

## ✅ A prova

```bash
make conferir e=3
```

```text
  ✅ SARIMA = ... kg, como esperado
  ✅ o SARIMA ficou abaixo do baseline sazonal

✅ Etapa 3 concluida!
```

O `make conferir e=3` lê a sua entrega (`resultados/03.json`), gravada pelo
notebook, e compara com o número de referência. Sem a célula «Sua vez» preenchida e o notebook rodado, não há entrega, e a
prova reprova: é assim que nenhuma etapa passa só por subir o ambiente. Quem já tinha concluído a etapa antes continua com ela concluída.

## ✋ Sua vez

Na seção 3.1, escreva `order` e `seasonal_order` a partir da descrição do SARIMA que a seção dá em palavras. São cerca de 10 minutos.

O notebook roda inteiro mesmo sem isso, mas a etapa só passa com a célula **✋ Sua vez** preenchida. Quem já tinha concluído a etapa antes continua com ela concluída.

Para pensar (não entra na conferência, leve para a aula):

- Quanto o SARIMA ganhou do baseline? Vale a complexidade a mais?
- O que o período da parte sazonal representa nesta série?

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| o SARIMA não ficou abaixo do baseline | Confira o período da parte sazonal: sem ele, o modelo perde a semana |
| um MAE que não confere | Releia a 3.1 e confira cada número de `order` e `seasonal_order` |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=3` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] `make conferir e=3` terminou com **✅ Etapa 3 concluída**
* [ ] Preenchi a célula **Sua vez** e pensei nas perguntas

---

# ➡️ Continue em [4. Boosting com lags](../04_boosting_lags/README.md)
