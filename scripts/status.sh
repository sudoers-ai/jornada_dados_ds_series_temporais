#!/usr/bin/env bash
# Onde eu parei? Mostra o container e o placar da trilha.
set -uo pipefail
docker compose ps -a --format 'table {{.Name}}\t{{.Service}}\t{{.Status}}'
if [ "$(docker inspect -f '{{if .State.Health}}{{.State.Health.Status}}{{end}}' jornada_dados_ds_series_temporais_jupyter 2>/dev/null)" = "healthy" ]; then
  docker compose exec -T jupyter python -W ignore -m liga.progresso
else
  echo; echo "  O container nao esta pronto. Rode: make subir"; echo
fi
