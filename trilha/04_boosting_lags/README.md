# 4️⃣ Boosting com lags

> ⬅️ Anterior: [3. ARIMA e SARIMA](../03_arima_sarima/README.md) · [README principal](../../README.md) · Etapa 4 de 6

| | |
|---|---|
| **Notebook** | `notebooks/04_boosting_lags.ipynb` |
| **Você constrói** | a previsão com árvores e boosting, usando defasagens e calendário |
| **A prova** | `make conferir e=4` |
| **Tempo** | 40 minutos |

## 🎯 Por que esta etapa existe

Outra família: **árvores com boosting**. Elas não entendem tempo sozinhas — a gente dá o tempo em forma de **atributos**: defasagens (lags), média móvel defasada e calendário. A comparação usa **os mesmos cortes** da etapa 2, senão não é justa.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Aula 04 - O que são modelos ensemble?](https://www.youtube.com/watch?v=jPF8I0gDteY)
- [Aula 13 - Feature Engineering](https://www.youtube.com/watch?v=vG9AvjKCO5w)
<!-- videos:fim -->

## ▶️ Passo a passo

1. Abra o notebook `04_boosting_lags.ipynb`.
2. Rode a 4.1 e veja a tabela de atributos (todos olham 7+ dias para trás).
3. Escolha as defasagens e rode o backtesting do boosting (é a sua vez).
4. Rode a célula de entrega e confira.

## ✅ A prova

```bash
make conferir e=4
```

```text
  ✅ boosting = ... kg, como esperado

✅ Etapa 4 concluida!
```

O `make conferir e=4` lê a sua entrega (`resultados/04.json`), gravada pelo
notebook, e compara com o número de referência. Sem a célula «Sua vez» preenchida e o notebook rodado, não há entrega, e a
prova reprova: é assim que nenhuma etapa passa só por subir o ambiente. Quem já tinha concluído a etapa antes continua com ela concluída.

## ✋ Sua vez

Na seção 4.1, escolha as três defasagens (`lags`) e meça o boosting com elas nos mesmos cortes (`resultado`). São cerca de 10 minutos.

O notebook roda inteiro mesmo sem isso, mas a etapa só passa com a célula **✋ Sua vez** preenchida. Quem já tinha concluído a etapa antes continua com ela concluída.

Para pensar (não entra na conferência, leve para a aula):

- Qual atributo ajuda mais: o lag de 7 ou o dia da semana?
- Por que todos os lags são de 7 dias ou mais, e não de 1 dia?

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| um MAE que não confere | Use `modelo_boosting` sem trocar os parâmetros e confira as três defasagens, em dias |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=4` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] `make conferir e=4` terminou com **✅ Etapa 4 concluída**
* [ ] Preenchi a célula **Sua vez** e pensei nas perguntas

---

# ➡️ Continue em [5. Redes](../05_redes/README.md)
