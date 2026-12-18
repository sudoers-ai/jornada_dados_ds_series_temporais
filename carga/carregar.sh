#!/usr/bin/env bash
# ==========================================================================
# Gera a serie do peso transportado (dados/serie_peso.csv).
#
#   bash carga/carregar.sh            gera (se ainda nao existir)
#   bash carga/carregar.sh --limpar   apaga e gera de novo
#
# A serie e DETERMINISTA: a mesma semente da os mesmos numeros em qualquer
# maquina. Roda dentro do container jupyter (o make carregar cuida disso).
# ==========================================================================
set -euo pipefail
cd "$(dirname "$0")/.."
V="\033[92m"; C="\033[90m"; F="\033[0m"

mkdir -p dados
if [ "${1:-}" != "--limpar" ] && [ -s dados/serie_peso.csv ]; then
  echo -e "${V}A serie ja esta gerada.${F} Nada foi alterado."
  echo "   Para refazer do zero: make carregar args=--limpar"
  exit 0
fi

echo "Gerando a serie do peso transportado pela Liga Sudoers..."
python -m gerador.serie_peso dados/serie_peso.csv
linhas=$(($(wc -l < dados/serie_peso.csv) - 1))
echo -e "${V}Serie gerada${F}: ${linhas} dias em dados/serie_peso.csv"
