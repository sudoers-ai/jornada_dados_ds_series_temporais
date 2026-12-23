# 6️⃣ A previsão em uso

> ⬅️ Anterior: [5. Redes](../05_redes/README.md) · [README principal](../../README.md) · Etapa 6 de 6

| | |
|---|---|
| **Notebook** | `notebooks/06_previsao_em_uso.ipynb` |
| **Você constrói** | a faixa de incerteza e a decisão de frota |
| **A prova** | `make conferir e=6` |
| **Tempo** | 35 minutos |

## 🎯 Por que esta etapa existe

Prever um número só não decide frota. A logística precisa de uma **faixa** (até quanto pode vir) e de uma **decisão**: quantos caminhões para a semana que vem. A faixa tem que **cobrir o percentual prometido** — se promete 80%, precisa conter cerca de 80% dos dias reais.

## 📺 Antes de começar

Esta etapa ainda não tem uma aula dedicada no canal. O roteiro é suficiente.

## ▶️ Passo a passo

1. Abra o notebook `06_previsao_em_uso.ipynb`.
2. Rode a 6.1: a faixa de 80% e a cobertura medida no backtesting.
3. Na 6.2, calcule a frota da semana pelo limite superior (é a sua vez).
4. Rode a célula de entrega e confira.

## ✅ A prova

```bash
make conferir e=6
```

```text
  ✅ nivel = 0.8
  ✅ capacidade_kg = 1200
  ✅ caminhoes = ...
  ✅ a faixa cobriu ...% dos dias de teste, no nivel prometido de 80%

✅ Etapa 6 concluida!
```

O `make conferir e=6` lê a sua entrega (`resultados/06.json`), gravada pelo
notebook, e compara com o número de referência. Sem a célula «Sua vez» preenchida e o notebook rodado, não há entrega, e a
prova reprova: é assim que nenhuma etapa passa só por subir o ambiente. Quem já tinha concluído a etapa antes continua com ela concluída.

## ✋ Sua vez

Na seção 6.2, calcule quantos caminhões de 1200 kg a semana que vem pede e guarde em `caminhoes`. São cerca de 5 minutos.

O notebook roda inteiro mesmo sem isso, mas a etapa só passa com a célula **✋ Sua vez** preenchida. Quem já tinha concluído a etapa antes continua com ela concluída.

Para pensar (não entra na conferência, leve para a aula):

- Se a Liga aceitar faltar caminhão em 1 dia a cada 5, que nível de faixa usar?
- Dimensionar a frota pelo limite superior custa caminhão ocioso. Quando vale a pena?

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| a cobertura ficou baixa | A faixa está otimista: confira o `nivel=0.80` e o `seasonal_order` |
| `caminhoes` não confere | Use a soma dos limites superiores e caminhões de 1200 kg, sem dividir caminhão |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=6` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] `make conferir e=6` terminou com **✅ Etapa 6 concluída**
* [ ] Preenchi a célula **Sua vez** e pensei nas perguntas

---

# ➡️ Continue em [os desafios](../../desafios/desafios.md)

<!-- videos:inicio -->
## 🎬 Vídeos desta etapa

- [A Era da Previsão  Como os Dados Moldam Nosso Futuro](https://www.youtube.com/shorts/33Y10tyw05I) — corte rápido
<!-- videos:fim -->
