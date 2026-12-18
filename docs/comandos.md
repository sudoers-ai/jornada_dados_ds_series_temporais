# 🔧 O que cada `make` faz

> ⬅️ [README principal](../README.md)

Todo `make` é um atalho para comandos `docker`. Você nunca precisa decorá-los.

| Comando | Por baixo | Para quê |
|---|---|---|
| `make verificar` | checa Docker, porta e memória | antes de subir |
| `make subir` | `docker compose up -d --build` + gera a série | subir o ambiente |
| `make carregar` | gera `dados/serie_peso.csv` | refazer a série (`args=--limpar`) |
| `make status` | `docker compose ps` + o placar | onde eu parei |
| `make conferir e=N` | roda a prova da etapa N | fiz certo |
| `make conferir c=j1` | roda o seu script do chamado e confere | resolvi o chamado |
| `make progresso` | o placar das 6 etapas | o que já está pronto |
| `make gabarito e=N` | aplica a resposta oficial da etapa | destravar |
| `make recomecar e=N` | apaga a sua entrega da etapa | refazer do zero |
| `make cenario` / `dica` / `cenarios` | os chamados do dia a dia | depois da trilha |
| `make derruba` | `docker compose down` | encerrar sem apagar |
| `make limpar` | `docker compose down -v` | apagar o ambiente |
| `make diagnostico` | junta logs e estado | pedir ajuda |

Só para quem mantém o repositório: `make notebooks`, `make testar-trilha`,
`make testar-cenarios` e `make testar-docs`.
