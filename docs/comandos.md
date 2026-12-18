# 🔧 O que cada `make` faz

> ⬅️ [README principal](../README.md)

Todo `make` é um atalho para comandos `docker`. Você nunca precisa decorá-los.

| Comando | Por baixo | Para quê |
|---|---|---|
| `make instalar` | baixa as imagens da Liga (ou constrói da cópia local) | só na primeira vez |
| `make verificar` | checa Docker, porta e memória | antes de subir |
| `make subir` | `docker compose up -d` + carrega a série do momento | subir o ambiente |
| `make carregar` | copia `dados/serie_peso.csv` do momento | recopiar a série (`args=--limpar`) |
| `make conferir-momento` | confere que a série bate com o momento | checar os dados |
| `make atualizar` | troca para a versão nova das ferramentas | quando avisar "há versão nova" |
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
`make testar-cenarios`, `make testar-docs`, `make testar-sem-solucao` e
`make testar-com-solucao`.
