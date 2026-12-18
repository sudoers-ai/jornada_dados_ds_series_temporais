#!/usr/bin/env bash
# ==========================================================================
# Traz a serie historica da Liga para dados/serie_peso.csv.
#
#   bash carga/carregar.sh            copia do momento (se ainda nao existir)
#   bash carga/carregar.sh --limpar   recopia do momento
#
# A serie e a foto IMUTAVEL do momento v1-historico-2020 da Liga: os mesmos
# bytes em qualquer maquina. Vem do volume /momento (montado so para leitura),
# que o servico liga-dados preenche com a imagem de dados da familia.
# Roda dentro do container jupyter (o make carregar cuida disso).
# ==========================================================================
set -euo pipefail
cd "$(dirname "$0")/.."
V="\033[92m"; R="\033[91m"; F="\033[0m"

mkdir -p dados
if [ "${1:-}" != "--limpar" ] && [ -s dados/serie_peso.csv ]; then
  echo -e "${V}A serie ja esta no lugar.${F} Nada foi alterado."
  echo "   Para recopiar do momento: make carregar args=--limpar"
  exit 0
fi

origem=$(ls /momento/*/serie.csv 2>/dev/null | head -1 || true)
if [ -z "${origem}" ]; then
  echo -e "${R}A serie do momento nao esta montada.${F} Rode: make subir"
  exit 1
fi

cp "${origem}" dados/serie_peso.csv
linhas=$(($(wc -l < dados/serie_peso.csv) - 1))
echo -e "${V}Serie carregada${F}: ${linhas} dias em dados/serie_peso.csv (momento da Liga)"
