# 2️⃣ Validar no tempo

> ⬅️ Anterior: [1. A série e a régua](../01_serie_e_regua/README.md) · [README principal](../../README.md) · Etapa 2 de 6

| | |
|---|---|
| **Notebook** | `notebooks/02_validar_no_tempo.ipynb` |
| **Você constrói** | os cortes de backtesting que avançam no tempo |
| **A prova** | `make conferir e=2` |
| **Tempo** | 30 minutos |

## 🎯 Por que esta etapa existe

Em série temporal, **sortear** treino e teste é trapaça: você treinaria com o futuro para prever o passado. A validação certa **avança no tempo** — janelas que crescem, cada uma prevendo os 7 dias seguintes. É o que segura todas as comparações das próximas etapas.

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [Aula 16 - Validação Cruzada](https://www.youtube.com/watch?v=5AKkCUHwn64)
- [Aula 08 - O que é Overfitting?](https://www.youtube.com/watch?v=Pixx1TFsshg)
<!-- videos:fim -->

## ▶️ Passo a passo

1. Abra o notebook `02_validar_no_tempo.ipynb`.
2. Rode a 2.1, entenda o exemplo, monte os seus cortes e responda os dias de treino (é a sua vez).
3. Rode a 2.2: confira que nenhum corte usa o futuro.
4. Rode a célula de entrega e confira.

## ✅ A prova

```bash
make conferir e=2
```

```text
  ✅ n_cortes = 8
  ✅ horizonte = 7
  ✅ os 8 cortes avancam no tempo e nenhum usa o futuro
  ✅ a janela de treino cresce como deve, do primeiro ao ultimo corte

✅ Etapa 2 concluida!
```

O `make conferir e=2` lê a sua entrega (`resultados/02.json`), gravada pelo
notebook, e compara com o número de referência. Sem a célula «Sua vez» preenchida e o notebook rodado, não há entrega, e a
prova reprova: é assim que nenhuma etapa passa só por subir o ambiente. Quem já tinha concluído a etapa antes continua com ela concluída.

## ✋ Sua vez

Na seção 2.1, monte a lista `cortes`: as últimas 8 semanas da série, cada corte treinando até um dia e prevendo os 7 seguintes. Guarde também em `dias_de_treino` quantos dias de história o primeiro e o último corte usam para treinar. São cerca de 10 minutos.

O notebook roda inteiro mesmo sem isso, mas a etapa só passa com a célula **✋ Sua vez** preenchida. Quem já tinha concluído a etapa antes continua com ela concluída.

Para pensar (não entra na conferência, leve para a aula):

- O que mudaria no erro medido se os cortes fossem sorteados?
- Por que a janela de treino cresce, em vez de deslizar com tamanho fixo?

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `usa_futuro` deu verdadeiro | Algum corte começa o teste antes do fim do treino |
| os cortes não batem | São as últimas 8 semanas, 7 dias por corte, do mais antigo para o mais recente |
| `dias_de_treino` não confere | Conte do primeiro dia da série até o fim do treino, com os dois, no primeiro e no último corte |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=2` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] `make conferir e=2` terminou com **✅ Etapa 2 concluída**
* [ ] Preenchi a célula **Sua vez** e pensei nas perguntas

---

# ➡️ Continue em [3. ARIMA e SARIMA](../03_arima_sarima/README.md)
