# 1️⃣ A série e a régua

> ⬅️ Anterior: [README principal](../../README.md) · [README principal](../../README.md) · Etapa 1 de 6

| | |
|---|---|
| **Notebook** | `notebooks/01_serie_e_regua.ipynb` |
| **Você constrói** | a tendência, a sazonalidade e os três baselines (a régua) |
| **A prova** | `make conferir e=1` |
| **Tempo** | 35 minutos |

## 🎯 Por que esta etapa existe

Antes de treinar qualquer modelo é preciso **olhar a série** e **montar a régua**: a previsão mais simples que já funciona. Um modelo só vale a pena se bater a régua. Aqui a régua é o **baseline sazonal** — repetir a mesma semana anterior.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Ajuste do Modelo Linear: RMSE e R²](https://www.youtube.com/shorts/iffnypx46Lo) — corte rápido
- [Aula 01 - Modelagem Supervisionada - Regressão](https://www.youtube.com/watch?v=eKaOJot51bM)
- [Aula 04 - Avaliação de Modelos](https://www.youtube.com/watch?v=nLCIvI3KPtw)
<!-- videos:fim -->

## ▶️ Passo a passo

1. Abra o notebook `01_serie_e_regua.ipynb`.
2. Rode a 1.1 e veja a sazonalidade semanal: segunda baixa, sexta alta.
3. Rode a 1.2 (os cortes) e complete a 1.3 (os três baselines, é a sua vez).
4. Rode a 1.4: ela grava a sua entrega e confere.

## ✅ A prova

```bash
make conferir e=1
```

```text
  ✅ naive = ... kg, como esperado
  ✅ sazonal = ... kg, como esperado
  ✅ media movel = ... kg, como esperado
  ✅ o baseline a bater e o sazonal

✅ Etapa 1 concluida!
```

O `make conferir e=1` lê a sua entrega (`resultados/01.json`), gravada pelo
notebook, e compara com o número de referência. Sem a célula «Sua vez» preenchida e o notebook rodado, não há entrega, e a
prova reprova: é assim que nenhuma etapa passa só por subir o ambiente. Quem já tinha concluído a etapa antes continua com ela concluída.

## ✋ Sua vez

Na seção 1.3, complete a função `prever`: ela recebe o treino e o número de dias e devolve as previsões dos três baselines (naive, sazonal e média móvel). São cerca de 15 minutos.

O notebook roda inteiro mesmo sem isso, mas a etapa só passa com a célula **✋ Sua vez** preenchida. Quem já tinha concluído a etapa antes continua com ela concluída.

Para pensar (não entra na conferência, leve para a aula):

- Qual baseline teve o menor erro? Por que faz sentido nesta série?
- Dá para ver a sazonalidade semanal no gráfico a olho nu?

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `a série ainda não foi gerada` | Rode `make carregar` no terminal |
| um MAE que não confere | Confira a função `prever`: cada lista tem `h` números e usa só o treino |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=1` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] `make conferir e=1` terminou com **✅ Etapa 1 concluída**
* [ ] Preenchi a célula **Sua vez** e pensei nas perguntas

---

# ➡️ Continue em [2. Validar no tempo](../02_validar_no_tempo/README.md)
