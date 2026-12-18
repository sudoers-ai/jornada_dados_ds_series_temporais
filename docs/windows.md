# 🪟 Preparando o Windows

> ⬅️ [README principal](../README.md)

Este repositório roda em Linux. No Windows, isso se resolve com o **WSL2**: um
Linux de verdade rodando dentro do Windows, mantido pela Microsoft. Você
prepara uma vez e usa na disciplina inteira.

São quatro passos, cerca de 20 minutos (a maior parte é download).

| Passo | O que instala | Onde |
|---|---|---|
| 1 | WSL2 com Ubuntu | PowerShell |
| 2 | Docker Desktop, ligado ao WSL | Windows |
| 3 | `make` e `git` | terminal do Ubuntu |
| 4 | O repositório | terminal do Ubuntu |

> ⚠️ **A regra que evita quase todos os problemas:** depois do passo 1,
> **todos os comandos da trilha são digitados no terminal do Ubuntu**, nunca
> no PowerShell. O PowerShell não tem `make` e não roda os scripts.

---

## Passo 1 — Instalar o WSL2 com Ubuntu

Abra o **PowerShell como administrador** e rode:

```powershell
wsl --install
```

**Reinicie o computador** quando terminar. Depois, o Ubuntu abre sozinho e pede
para criar um **usuário e uma senha do Linux**. Anote a senha (ela não aparece
na tela ao digitar — é normal).

Confira, ainda no PowerShell:

```powershell
wsl -l -v
```

Tem que aparecer o Ubuntu com **VERSION 2**. Se aparecer VERSION 1, rode
`wsl --set-version Ubuntu 2`.

**Como abrir o terminal do Ubuntu daqui em diante:** menu Iniciar → digite
**Ubuntu** → Enter.

---

## Passo 2 — Instalar o Docker Desktop

1. Baixe e instale o **Docker Desktop para Windows**:
   https://www.docker.com/products/docker-desktop
2. Abra o Docker Desktop e espere o icone da baleia parar de se mexer.
3. Em **Settings → General**, confirme **Use the WSL 2 based engine**.
4. Em **Settings → Resources → WSL Integration**, ligue a chave do **Ubuntu** e
   clique em **Apply & restart**.

Confira, agora **no terminal do Ubuntu**:

```bash
docker --version
docker compose version
```

> O Docker Desktop precisa estar aberto sempre que você for trabalhar. Se o
> terminal responder `Cannot connect to the Docker daemon`, ele está fechado.

---

## Passo 3 — Instalar o `make` e o `git`

No terminal do Ubuntu:

```bash
sudo apt update && sudo apt install -y make git
```

---

## Passo 4 — Baixar o repositório no lugar certo

No terminal do Ubuntu:

```bash
cd ~
git clone https://github.com/sudoers-ai/jornada_dados_ds_series_temporais.git
cd jornada_dados_ds_series_temporais
```

> ⚠️ **Clone dentro do Linux (`~`), e não numa pasta do Windows (`/mnt/c/...`).**
> O Docker fica muito mais lento lendo arquivos do disco do Windows, e os
> finais de linha podem quebrar os scripts.

Pronto. Volte ao README principal e siga do **`make verificar`**.

---

## Dicas para o dia a dia no Windows

**Abrir o JupyterLab.** Use o navegador do próprio Windows:
**http://localhost:9440**. Você **não** precisa instalar Python nem Jupyter no
Windows.

> Já tem Jupyter no Windows? Sem problema: o da disciplina usa a porta **9440**,
> e abre direto na pasta `notebooks`.

**Onde ficam os notebooks que você salva.** Em `~/jornada_dados_ds_series_temporais/notebooks`.

**Colar no terminal.** `Ctrl+Shift+V` ou botao direito do mouse.

**Ao fim da aula.** `make derruba` para o container e mantem o seu progresso.

---

## 🆘 Problemas comuns no Windows

| O que apareceu | O que fazer |
|---|---|
| `make: command not found` | Você está no PowerShell, ou pulou o passo 3. Abra o terminal do **Ubuntu** |
| `Cannot connect to the Docker daemon` | Abra o Docker Desktop e espere a baleia parar |
| `wsl --install` não é reconhecido | Rode o Windows Update e tente de novo |
| Tudo muito lento | Rode `pwd`. Se comecar com `/mnt/`, clone de novo dentro de `~` (passo 4) |
| `$'\r': command not found` | Clone de novo **pelo terminal do Ubuntu**, dentro de `~` |
| `http://localhost:9440` não abre | `make status`: espere o container ficar `healthy` |
| `ports are not available` no `make subir` | Outro programa usa a porta 9440. Abra o `.env`, troque `PORTA_JUPYTER=9440` por `9441`, salve e rode de novo |

Não resolveu? Rode `make diagnostico`, copie a saída e mande ao instrutor. Veja
também o [FAQ geral](./faq.md).
