#!/usr/bin/env bash
# PostToolUse (matcher: Write|Edit). Avisa quando um notebook de CD e' criado/editado
# sem caminho de deploy no projeto. Nao bloqueia; o stderr volta ao Claude como contexto.
# Usa python3 em vez de jq.
set -euo pipefail
input="$(cat)"
fpath="$(printf '%s' "$input" | python3 -c 'import sys,json; print(json.load(sys.stdin).get("tool_input",{}).get("file_path",""))' 2>/dev/null || true)"

case "$fpath" in
  *.ipynb)
    proj_dir="$(dirname "$fpath")"
    while [ "$proj_dir" != "/" ] && [ "$proj_dir" != "." ] && [ ! -f "$proj_dir/RESUMO.md" ]; do
      proj_dir="$(dirname "$proj_dir")"
    done
    if [ -f "$proj_dir/RESUMO.md" ] && ! grep -qi 'deploy' "$proj_dir/RESUMO.md"; then
      echo "LEMBRETE NDados: notebook de CD detectado, mas o RESUMO.md do projeto nao menciona deploy. Em CD, deploy + validacao em producao sao obrigatorios (aprendizado Hypera). Use a skill deploy-modelo." >&2
    fi
    ;;
esac
exit 0
