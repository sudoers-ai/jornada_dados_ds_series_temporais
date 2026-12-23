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

# --- familia de imagens e momento dos dados (peca comum: nao editar liga.mk) ---
# Esta disciplina nao tem banco: o momento (a serie historica da loja) e
# entregue como ARQUIVO pelo servico liga-dados num volume so de leitura. Por
# isso o "banco" da peca comum aponta para esse servico e esse volume.
LIGA_SERVICO_BANCO := liga-dados
LIGA_VOLUME_BANCO  := momento
# o momento instalado = a pasta que o volume carrega (ex. v1-historico-2020)
LIGA_CMD_MOMENTO    = $(NO_JUPYTER) sh -c 'ls -1 /momento 2>/dev/null | head -1'
# confere que a serie montada bate byte a byte com o momento (sha256)
LIGA_CMD_CONFERIR   = $(NO_JUPYTER) bash tests/conferir_momento.sh
include liga.mk

.PHONY: guarda-apagar ajuda verificar subir carregar status derruba limpar logs consertar diagnostico \
        jupyter conferir progresso recomecar notebooks testar-trilha testar-docs \
        cenario dica cenarios testar-cenarios testar-sem-solucao testar-com-solucao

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

subir: .liga.lock liga-aviso ## sobe o JupyterLab e carrega a serie na primeira vez
	$(DC) up -d
	@echo "aguardando o container ficar pronto..."
	@bash scripts/esperar.sh
	@$(NO_JUPYTER) bash carga/carregar.sh
	@echo ""
	@echo "  Tudo no ar. Abra o JupyterLab: http://localhost:$${PORTA_JUPYTER:-9440}"
	@echo "  Primeira vez? Continue em trilha/01_serie_e_regua/README.md"
	@echo "  Voltando?     make status mostra onde voce parou"
	@echo ""

carregar:    ## traz a serie do momento para dados/ (args=--limpar recopia)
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

# ---------------------------------------------------------------- manutencao e provas
testar-trilha: ## (manutencao) roda os notebooks com a «Sua vez» preenchida e confere
	@$(PY) tests/testar_trilha.py $(args)

testar-docs: ## (manutencao) confere links, comandos make, numeros dos roteiros e a familia
	@python3 tests/conferir_docs.py
	@python3 checar_familia.py .
	@python3 tests/test_recusa.py
	@$(MAKE) --no-print-directory conferir-videos

testar-cenarios: ## (manutencao) abre, reprova e desfaz cada chamado; s=PASTA testa tambem as solucoes
	@bash scripts/esperar.sh
	@$(PY) tests/testar_cenarios.py $(if $(s),--solucoes $(s))

# Guarda: a prova publica apaga e refaz o seu trabalho (resultados/ e chamados/) para testar do zero.
# So roda no CI (CI=true) ou com SIM=1; sem isso explica e sai sem apagar nada.
guarda-apagar:
	@if [ "$${CI:-}" = "true" ] || [ "$(SIM)" = "1" ]; then exit 0; fi; \
	  echo "Esta prova apaga e refaz resultados/ e chamados/."; \
	  echo "Nada foi apagado. Rode só numa cópia de teste, com SIM=1 (make testar-sem-solucao SIM=1)."; \
	  exit 1

testar-sem-solucao: guarda-apagar subir ## (prova publica) etapas e chamados reprovam sem solucao + docs
	@bash scripts/esperar.sh
	@$(PY) tests/testar_conferencia.py
	@$(PY) tests/testar_sem_solucao.py
	@$(MAKE) --no-print-directory testar-cenarios
	@$(MAKE) --no-print-directory testar-docs

tem-solucao:
	@test -f "$(SOLUCOES)/trilha/liga/gabarito.py" || { echo "Falta a solução da trilha: SOLUCOES/trilha/liga/gabarito.py (make testar-com-solucao SOLUCOES=<pasta>)"; exit 1; }

testar-com-solucao: tem-solucao subir ## (prova privada) aplica SOLUCOES=<pasta>: solucoes aprovam, erradas reprovam
	@test -n "$(SOLUCOES)" || { echo "uso: make testar-com-solucao SOLUCOES=<pasta>"; exit 1; }
	@test -d "$(SOLUCOES)" || { echo "A pasta de soluções não existe: $(SOLUCOES)"; exit 1; }
	@bash scripts/esperar.sh
	@rm -rf saida/solucoes && mkdir -p saida && cp -r "$(SOLUCOES)" saida/solucoes
	@bash scripts/trilha_privada.sh "$(SOLUCOES)" $(MAKE) --no-print-directory testar-trilha
	@$(MAKE) --no-print-directory testar-cenarios s=saida/solucoes
	@$(MAKE) --no-print-directory testar-docs
	@rm -rf saida/solucoes
