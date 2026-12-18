# 📈 Liga Sudoers — Séries Temporais

<!-- JORNADA_NOME: pendente -->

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
para o Docker e **2,5 GB de disco** para as ferramentas.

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
| `make gabarito e=N` | travou? aplica a resposta pronta da etapa |
| `make recomecar e=N` | apaga a sua entrega de uma etapa, para refazer |

Toda etapa tem uma seção **Sua vez**, com perguntas que a conferência não
corrige: a resposta é sua, para gravar e levar à aula.

## Os chamados do dia a dia

Terminou a trilha? Alguém da Liga traz um problema de verdade, sem dizer a
causa. Veja [cenarios/README.md](cenarios/README.md).

```bash
make cenarios          # a lista dos chamados
make cenario c=j1      # abre o j1
make conferir c=j1     # roda o seu script e confere
make dica c=j1         # travou? uma dica por vez (são 3)
```

## 📺 Recursos complementares

O [Curso de Data Science do canal @TalkSudoers](https://www.youtube.com/playlist?list=PLG3GQy8QFLFg)
é a base teórica. Cada roteiro de etapa indica os seus vídeos; a lista completa:

**Séries Temporais**
- [Modelagem supervisionada: regressão](https://www.youtube.com/watch?v=eKaOJot51bM&list=PLG3GQy8QFLFg)
- [Avaliação de modelos (o erro)](https://www.youtube.com/watch?v=nLCIvI3KPtw&list=PLG3GQy8QFLFg)
- [Validação cruzada](https://www.youtube.com/watch?v=5AKkCUHwn64&list=PLG3GQy8QFLFg)
- [O que é overfitting (e o vazamento)](https://www.youtube.com/watch?v=Pixx1TFsshg&list=PLG3GQy8QFLFg)
- [O que são modelos ensemble (bagging e boosting)](https://www.youtube.com/watch?v=jPF8I0gDteY&list=PLG3GQy8QFLFg)
- [Feature engineering](https://www.youtube.com/watch?v=vG9AvjKCO5w&list=PLG3GQy8QFLFg)

## 🆘 Ajuda

- [docs/comandos.md](docs/comandos.md) — o que cada `make` faz por baixo
- [docs/faq.md](docs/faq.md) — os erros mais comuns
- [docs/glossario.md](docs/glossario.md) — os termos da disciplina
- [docs/dados.md](docs/dados.md) — como a série é gerada
- [docs/checklist.md](docs/checklist.md) — o checklist do aluno
- `make diagnostico` — junta tudo que o instrutor precisa para te ajudar

> Os **tokens de conhecimento** e os prazos são da Jornada. Este repositório não
> sabe de tokens: ele só diz se o seu resultado está certo.
