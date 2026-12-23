# 📈 Liga Sudoers — Séries Temporais

> 🗺️ **Na Jornada, este curso é «O caminhão que sai meio vazio».** Você prevê o peso do dia a dia com a faixa de incerteza, para que a frota cubra a semana sem sobra nem falta.
> Veja onde ele fica no [Mapa da Jornada](https://sudoers-ai.github.io/#/mapa/jornada_dados_ds_series_temporais) e [como a Jornada funciona](https://sudoers-ai.github.io/#/como).

> Parte da **Jornada de Dados**. Repositório
> **autocontido**: roda sozinho, 100% Docker, com o passo a passo aqui. Não
> depende de nenhum outro repositório no ar.

A Liga transporta carga todo dia. O caminhão sai meio vazio na segunda e falta
caminhão na sexta. A pergunta da disciplina é uma só:

> **Quanto peso a Liga vai transportar na semana que vem?**

Você vai da série crua até uma previsão com faixa de incerteza que decide
quantos caminhões pedir — passando por baseline, validação no tempo, SARIMA,
boosting e uma rede, todos medidos na mesma régua.

## 🗺️ A trilha

| Etapa | O que você constrói | A prova |
|---|---|---|
| [1. A série e a régua](trilha/01_serie_e_regua/README.md) | tendência, sazonalidade e os baselines | `make conferir e=1` |
| [2. Validar no tempo](trilha/02_validar_no_tempo/README.md) | os cortes que avançam no tempo | `make conferir e=2` |
| [3. ARIMA e SARIMA](trilha/03_arima_sarima/README.md) | a previsão clássica | `make conferir e=3` |
| [4. Boosting com lags](trilha/04_boosting_lags/README.md) | árvores com defasagens e calendário | `make conferir e=4` |
| [5. Redes](trilha/05_redes/README.md) | uma rede neural simples | `make conferir e=5` |
| [6. A previsão em uso](trilha/06_previsao_em_uso/README.md) | a faixa de incerteza e a frota | `make conferir e=6` |

As **6 etapas contam** no passo a passo. Depois vêm os [chamados do dia a
dia](cenarios/README.md) e os [desafios](desafios/desafios.md).

## 💻 No Windows

Siga antes o [guia do Windows com WSL2](docs/windows.md). No Linux e no Mac,
é só ter Docker e `make`.

## Instalar

Você vai precisar do Docker aberto. Só isso. Reserve cerca de **3 GB de RAM**
para o Docker e **2 GB de disco** para as ferramentas.

1. `make instalar` — baixa as ferramentas prontas da Jornada (só na primeira
   vez; depois fica guardado no seu computador).
2. `make subir` — liga tudo e deixa o ambiente pronto com os dados da Liga.

Pronto. Comece pela primeira pasta da trilha.

Dica: se um dia aparecer "há versão nova", é porque a Jornada melhorou as
ferramentas. Enquanto você estiver no meio de um desafio, nada muda. Quando
quiser atualizar, feche os desafios abertos e rode `make atualizar`.

Antes de instalar, se quiser, `make verificar` confere o Docker, a porta e a
memória — se a porta estiver ocupada, o arquivo `.env` diz como trocar. Ao
subir, o JupyterLab abre em **http://localhost:9440** (ou a porta do `.env`) e a
série da Liga chega em `dados/serie_peso.csv`, a mesma foto em qualquer máquina.

## Faça o passo a passo

Para cada etapa: abra o notebook, rode as células **lendo o texto antes**, e no
fim rode a conferência. O notebook grava a sua entrega em `resultados/`, e a
prova compara com o número certo.

| Comando | O que faz |
|---|---|
| `make status` | onde eu parei? o serviço e o resumo de cada etapa |
| `make conferir e=N` | fiz certo? uma etapa, item por item |
| `make progresso` | o placar: o que já está pronto |
| `make recomecar e=N` | apaga a sua entrega de uma etapa, para refazer |

Toda etapa tem uma célula **✋ Sua vez** no notebook: é a parte que você escreve,
e sem ela a etapa não passa (quem já tinha concluído a etapa antes continua com ela concluída). O roteiro traz também perguntas para pensar, que a
conferência não corrige: a resposta é sua, para gravar e levar à aula.

## Os chamados do dia a dia

Terminou a trilha? Alguém da Liga traz um problema de verdade, sem dizer a
causa. Veja [cenarios/README.md](cenarios/README.md).

```bash
make cenarios          # a lista dos chamados
make cenario c=j1      # abre o j1
make conferir c=j1     # roda o seu script e confere
make dica c=j1         # travou? uma dica por vez (são 3)
```

<!-- videos:inicio apoio -->
## 🎬 Cortes de apoio

Cortes rápidos sobre regressão, erro e vieses em modelos.

**Regressão linear**

- [Regressão Linear: o modelo mais simples de todos](https://www.youtube.com/shorts/Xr8maR6dN74)
- [Regressão Linear: e se os dados não forem lineares?](https://www.youtube.com/shorts/NIags87SazU)
- [Ajuste do Modelo Linear: RMSE e R²](https://www.youtube.com/shorts/iffnypx46Lo)
- [Regressão na prática: consumo de energia (código)](https://www.youtube.com/shorts/3nsip2lLkR4)
- [Quando a Regressão Linear NÃO funciona](https://www.youtube.com/shorts/ROlHHzoNxzU)
- [Mínimos Quadrados: a reta que minimiza o erro](https://www.youtube.com/shorts/v5_YwGYgZyw)
- [Regressão Linear: 3 Limitações que Quebram o seu Modelo](https://www.youtube.com/shorts/ED_7JidBIZg)
- [Regressão Linear na prática: prevendo custos médicos](https://www.youtube.com/shorts/AcSMmpcDZQA)
- [Mínimos Quadrados: como o Modelo Linear aprende](https://www.youtube.com/shorts/KgAh7O0o8WE)
- [Regressão Linear no dia a dia: preço, vendas e consumo](https://www.youtube.com/shorts/yuvMQiV84wg)
- [House Prices: entendendo a distribuição dos dados](https://www.youtube.com/shorts/rF3FS_5lBWg)

**Vieses e bom senso em modelos**

- [Como os Vieses Afetam Modelos Previsivos](https://www.youtube.com/shorts/KQkx6nQ5IAk)
- [A Importância do Contexto nos Negócios e Modelos Simples](https://www.youtube.com/shorts/SzYp7v8MonU)
<!-- videos:fim apoio -->

<!-- videos:inicio aprofundar -->
## Para aprofundar

Aulas do [Curso do Data Science até o Machine Learning](https://www.youtube.com/playlist?list=PLG3GQy8QFLFg), a base teórica desta disciplina, que não ficaram em nenhuma etapa da trilha.

**Machine Learning, do zero ao pipeline**

- [Aula 10 - Um exemplo de como usar  Machine Learning](https://www.youtube.com/watch?v=60SCiVw-p8s)
- [Aula 09 - O que é um pipeline de Machine Learning](https://www.youtube.com/watch?v=7H4eg46n2qo)
- [Aula 11 - Introdução ao pipeline de Machine Learning](https://www.youtube.com/watch?v=h1tiPPxNIj4)
- [Aula 19 - Pipeline de Machine Learning para Classificação (Titanic)](https://www.youtube.com/watch?v=UDI1iL6KMgQ)

**Viés e variância**

- [Aula 07 - Viês e Variância](https://www.youtube.com/watch?v=Wc5XE9vNK2o)

**A era da previsão**

- [Capítulo 07 — A Era da Previsão: Quando os Dados Aprenderam a Antecipar](https://medium.com/@aquino.vale/cap%C3%ADtulo-07-a-era-da-previs%C3%A3o-quando-os-dados-aprenderam-a-antecipar-419e235acc4f) — artigo
<!-- videos:fim aprofundar -->

## 🆘 Ajuda

- [docs/comandos.md](docs/comandos.md) — o que cada `make` faz por baixo
- [docs/faq.md](docs/faq.md) — os erros mais comuns
- [docs/glossario.md](docs/glossario.md) — os termos da disciplina
- [docs/dados.md](docs/dados.md) — como a série é gerada
- [docs/checklist.md](docs/checklist.md) — o checklist do aluno
- `make diagnostico` — junta tudo que o instrutor precisa para te ajudar

> Os **tokens de conhecimento** e os prazos são da Jornada. Este repositório não
> sabe de tokens: ele só diz se o seu resultado está certo.
