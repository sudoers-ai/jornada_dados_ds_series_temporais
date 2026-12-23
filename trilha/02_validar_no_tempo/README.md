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
2. Rode a 2.1 e leia a lista: cada corte treina até um dia e prevê os 7 seguintes.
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

✅ Etapa 2 concluida!
```

O `make conferir e=2` lê a sua entrega (`resultados/02.json`), gravada pelo
notebook, e compara com o número de referência. Sem rodar o notebook, não há entrega, e a
prova reprova: é assim que nenhuma etapa passa só por subir o ambiente.

## ✋ Sua vez

As perguntas abaixo não entram na conferência automática — a resposta é sua, para gravar no
notebook (ou no seu caderno) e levar para a aula:

- O que mudaria no erro medido se os cortes fossem sorteados?
- Por que a janela de treino cresce, em vez de deslizar com tamanho fixo?

## 🆘 Se deu errado

| O que apareceu | O que fazer |
|---|---|
| `usa_futuro` deu verdadeiro | Algum corte começa o teste antes do fim do treino: use `fazer_cortes(serie)` |
| os cortes não batem | Não altere `n_cortes` nem `horizonte`: são 8 e 7 |

🧭 **Travou?** Não há gabarito para baixar: os tokens de conhecimento vêm do que você mesmo resolve. Leia o «Se deu errado» da etapa, rode `make conferir e=2` para ver o que falta e peça ajuda na **Recepção** da Liga (o grupo em que você entra pelo link que o Cogno te envia no privado ao entrar na Liga): cole essa saída e marque o Oráculo. Os colegas ajudam, e o Cogno responde com uma dica enigmática, nunca com a resposta pronta.

## ✅ Antes de seguir

* [ ] `make conferir e=2` terminou com **✅ Etapa 2 concluída**
* [ ] Respondi as perguntas de **Sua vez**

---

# ➡️ Continue em [3. ARIMA e SARIMA](../03_arima_sarima/README.md)
