# 📖 Glossário

> ⬅️ [README principal](../README.md)

- **Série temporal** — uma medida ao longo do tempo, um valor por período (aqui, o peso por dia).
- **Tendência** — o movimento de longo prazo (a Liga cresce devagar).
- **Sazonalidade** — o padrão que se repete (semanal: segunda baixa, sexta alta).
- **Baseline / régua** — a previsão mais simples que já funciona. O modelo só vale se bater a régua.
- **Baseline sazonal** — repetir o mesmo período da estação anterior (a semana passada).
- **Backtesting** — testar a previsão com cortes que avançam no tempo, nunca olhando o futuro.
- **Vazamento temporal** — usar, para prever um dia, informação daquele dia ou do futuro. Trapaça.
- **Horizonte** — quantos períodos à frente se prevê (aqui, 7 dias = a semana).
- **Lag (defasagem)** — o valor de N dias atrás, usado como atributo.
- **ARIMA / SARIMA** — modelos clássicos de série; o SARIMA acrescenta a parte sazonal.
- **MAE** — erro absoluto médio, em quilos: quão longe, em média, a previsão fica do real.
- **Faixa de previsão** — o intervalo onde o valor deve cair, com um nível (ex. 80%).
- **Cobertura** — a fração dos dias reais que caíram dentro da faixa.
