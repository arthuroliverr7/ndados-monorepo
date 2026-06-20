#!/usr/bin/env bash
# Stop. Ao encerrar a sessao, lembra de registrar decisoes tecnicas como ADR.
# Mantem a "memoria de decisoes" do monorepo viva sem custo de tokens durante a sessao.
set -euo pipefail
echo "Sessao encerrada. Se houve decisao tecnica relevante, registre em projetos/<nome>/decisoes/ (ou decisoes/ se for do nucleo) e rode 'python tools/indexar.py' para atualizar os indices." >&2
exit 0
