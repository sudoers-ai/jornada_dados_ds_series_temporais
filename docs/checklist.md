# ✅ Checklist do aluno

> ⬅️ [README principal](../README.md)

## 0) Ambiente

* [ ] `make verificar` sem ❌
* [ ] `make subir` terminou com a série gerada
* [ ] O JupyterLab abre no navegador (http://localhost:9440)

## 1) [A série e a régua](../trilha/01_serie_e_regua/README.md)

* [ ] Sei o que é um baseline e por que o sazonal é o mais forte aqui
* [ ] Sei ler a sazonalidade semanal no gráfico
* [ ] `make conferir e=1` deu ✅

## 2) [Validar no tempo](../trilha/02_validar_no_tempo/README.md)

* [ ] Sei por que não se sorteia treino e teste em série temporal
* [ ] Sei o que é vazamento temporal
* [ ] `make conferir e=2` deu ✅

## 3) [ARIMA e SARIMA](../trilha/03_arima_sarima/README.md)

* [ ] Sei o que o SARIMA acrescenta ao ARIMA
* [ ] Sei por que o período sazonal é 7 nesta série
* [ ] `make conferir e=3` deu ✅

## 4) [Boosting com lags](../trilha/04_boosting_lags/README.md)

* [ ] Sei por que uma árvore precisa dos lags para "ver" o tempo
* [ ] Sei por que os atributos só olham 7+ dias para trás
* [ ] `make conferir e=4` deu ✅

## 5) [Redes](../trilha/05_redes/README.md)

* [ ] Sei por que a rede entra na comparação mesmo quando perde
* [ ] Sei por que a escala e a semente importam
* [ ] `make conferir e=5` deu ✅

## 6) [A previsão em uso](../trilha/06_previsao_em_uso/README.md)

* [ ] Sei o que é cobertura de uma faixa de previsão
* [ ] Sei dimensionar a frota a partir do limite superior
* [ ] `make conferir e=6` deu ✅

## 7) Chamados do dia a dia

* [ ] `make cenarios` lista os chamados do Júnior
* [ ] `make conferir c=j1`: **Chamado j1 resolvido**
* [ ] `make conferir c=j2`: resolvido
* [ ] `make conferir c=j3`: resolvido
