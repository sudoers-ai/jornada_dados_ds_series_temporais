# ==========================================================================
# Liga Sudoers - Series Temporais - atalhos
#
#   make ajuda      lista tudo
#
# Dois atalhos acompanham a trilha inteira:
#   make status          onde eu parei?  (o servico e o resumo de cada etapa)
#   make conferir e=N    fiz certo?      (uma etapa, item por item)
# ==========================================================================
.DEFAULT_GOAL := ajuda
SHELL := /bin/bash
DC    := docker compose
NO_JUPYTER := $(DC) exec -T jupyter
PY    := $(NO_JUPYTER) python -W ignore

export UID := $(shell id -u)
export GID := $(shell id -g)

$(shell [ -f .env ] || cp .env.example .env 2>/dev/null)
-include .env
export PORTA_JUPYTER

.PHONY: ajuda verificar subir carregar status derruba limpar logs consertar diagnostico \
        jupyter conferir progresso gabarito recomecar notebooks testar-trilha testar-docs \
        cenario dica cenarios testar-cenarios

ajuda:  ## mostra esta ajuda
	@echo ""
	@echo "  Liga Sudoers - Series Temporais"
	@echo "  ---------------------------------------------------------------"
	@grep -hE '^[a-zA-Z0-9_-]+:.*?## .*$$' $(MAKEFILE_LIST) \
	  | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[1m%-16s\033[0m %s\n", $$1, $$2}'
	@echo ""
	@echo "  Etapas do make conferir e=N: 1 a serie e a regua, 2 validar no tempo,"
	@echo "  3 ARIMA e SARIMA, 4 boosting com lags, 5 redes, 6 a previsao em uso"
	@echo "  Chamados do dia a dia (depois da trilha): make cenarios"
	@echo ""

# ---------------------------------------------------------------- ambiente
verificar:   ## confere Docker, porta e memoria ANTES de subir
	@bash scripts/verificar.sh

subir:       ## sobe o JupyterLab e gera a serie na primeira vez
	$(DC) up -d --build
	@echo "aguardando o container ficar pronto..."
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) bash carga/carregar.sh
	@echo ""
	@echo "  Tudo no ar. Abra o JupyterLab: http://localhost:$${PORTA_JUPYTER:-9440}"
	@echo "  Primeira vez? Continue em trilha/01_serie_e_regua/README.md"
	@echo "  Voltando?     make status mostra onde voce parou"
	@echo ""

carregar:    ## gera a serie (args=--limpar refaz do zero)
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) bash carga/carregar.sh $(args)

status:      ## onde eu parei? o servico e o que ja foi feito em cada etapa
	@bash scripts/status.sh

derruba:     ## para o container (MANTEM os dados e o seu trabalho)
	$(DC) down

limpar:      ## para tudo e APAGA a serie (os notebooks continuam na pasta)
	@SIM=$(SIM) bash scripts/limpar.sh

logs:        ## segue os logs do servico (make logs s=jupyter)
	$(DC) logs -f $(s)

consertar:   ## recria o container (NAO apaga os dados)
	$(DC) up -d --force-recreate
	@bash scripts/esperar.sh

diagnostico: ## junta tudo que o instrutor precisa para te ajudar
	@bash scripts/diagnostico.sh

# --------------------------------------------------------------- trabalho
jupyter:     ## mostra o endereco do JupyterLab
	@echo "  http://localhost:$${PORTA_JUPYTER:-9440}"

# ---------------------------------------------------------------- provas
conferir:    ## fiz certo? uma etapa (e=3) ou um chamado (c=j1)
	@if [ -n "$(e)" ]; then \
	   bash scripts/esperar.sh && $(PY) -m liga.conferir $(e); \
	 elif [ -n "$(c)" ]; then \
	   bash scripts/esperar.sh && $(PY) -m liga.cenarios conferir "$(c)"; \
	 else \
	   bash scripts/esperar.sh && $(PY) -m liga.conferir; \
	 fi

progresso:   ## o seu placar: o que ja esta pronto na trilha
	@bash scripts/esperar.sh
	@$(PY) -m liga.progresso

gabarito:    ## aplica a RESPOSTA de uma etapa (make gabarito e=3)
	@test -n "$(e)" || (echo "uso: make gabarito e=<etapa de 1 a 6>" && exit 1)
	@bash scripts/esperar.sh
	@$(PY) -m liga.gabarito $(e)

recomecar:   ## apaga a sua entrega de uma etapa, para refazer (make recomecar e=3)
	@test -n "$(e)" || (echo "uso: make recomecar e=<etapa>" && exit 1)
	@$(PY) -c "from liga.entrega import apagar; apagar($(e))"

notebooks:   ## (manutencao) regera os notebooks a partir de scripts/notebooks/
	@$(NO_JUPYTER) python scripts/gerar_notebooks.py

# ---------------------------------------------------------------- chamados do dia a dia
cenario:     ## abre um chamado do dia a dia (make cenario c=j1); c=0 desfaz os abertos
	@test -n "$(c)" || (echo "uso: make cenario c=j1   (c=0 desfaz os abertos; a lista: make cenarios)" && exit 1)
	@bash scripts/esperar.sh && $(PY) -m liga.cenarios abrir "$(c)"

dica:        ## a proxima dica de um chamado (make dica c=j1)
	@test -n "$(c)" || (echo "uso: make dica c=j1" && exit 1)
	@$(PY) -m liga.cenarios dica "$(c)"

cenarios:    ## os chamados do dia a dia: abertos, resolvidos e as dicas vistas
	@$(PY) -m liga.cenarios listar

testar-trilha: ## (manutencao) roda os notebooks, em ordem, e confere
	@$(PY) tests/testar_trilha.py $(args)

testar-docs: ## (manutencao) confere links, comandos make e numeros dos roteiros
	@python3 tests/conferir_docs.py

testar-cenarios: ## (manutencao) abre, reprova e desfaz cada chamado; s=PASTA testa tambem as solucoes
	@bash scripts/esperar.sh
	@$(PY) tests/testar_cenarios.py $(if $(s),--solucoes $(s))
