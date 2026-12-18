#!/usr/bin/env bash
# Confere que a serie montada do momento tem os bytes esperados (sha256).
# Chamado pelo conferir-momento do liga.mk (gancho LIGA_CMD_CONFERIR), dentro
# do container jupyter, onde /momento esta montado.
set -euo pipefail
ESPERADO=784ea304b555cfa335be787dedf260940b008e4d716f31d0efe54dbff1d889e7
origem=$(ls /momento/*/serie.csv 2>/dev/null | head -1 || true)
if [ -z "${origem}" ]; then
  echo "serie do momento nao montada"
  exit 1
fi
real=$(sha256sum < "${origem}" | cut -d' ' -f1)
[ "${real}" = "${ESPERADO}" ]
