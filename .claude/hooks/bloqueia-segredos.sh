#!/usr/bin/env bash
# PreToolUse (matcher: Bash). Bloqueia comandos que tentem comitar/expor segredos.
# Protocolo Claude Code: stdin = JSON; exit 2 = bloqueia a chamada da ferramenta.
# Usa python3 (sempre presente no time) em vez de jq.
set -euo pipefail
input="$(cat)"
cmd="$(printf '%s' "$input" | python3 -c 'import sys,json; print(json.load(sys.stdin).get("tool_input",{}).get("command",""))' 2>/dev/null || true)"

if printf '%s' "$cmd" | grep -Eiq '(git add .*(\.env|credenciais|secret)|aws_secret|-----BEGIN .* PRIVATE KEY-----)'; then
  echo "BLOQUEADO: o comando tenta versionar ou expor segredos. Use variaveis de ambiente e mantenha credenciais fora do repo." >&2
  exit 2
fi
exit 0
