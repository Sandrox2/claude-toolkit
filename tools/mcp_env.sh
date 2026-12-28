#!/bin/bash
# Lancia un server MCP con le sole chiavi che gli servono, lette da ~/ceo-vault/_system/.env (unica fonte).
# Uso: mcp_env.sh <NOME_SERVER> -- comando args...   (~/.claude.json e i config.yaml di Hermes)
# Il server vero parte alla prima chiamata, non all'avvio della sessione: lo fa mcp_pigro.py (MCP_PIGRO=no per tornare a prima).
set -e
ENV=~/ceo-vault/_system/.env
QUI="$(cd "$(dirname "$0")" && pwd)"
k() { grep "^$1=" "$ENV" | head -1 | cut -d= -f2- | sed 's/^"//;s/"$//'; }
nome="$1"; shift; [ "${1:-}" = "--" ] && shift
case "$nome" in
  # JSON costruito da python: una chiave con virgolette o barre romperebbe l'intestazione scritta a mano
  notion) export OPENAPI_MCP_HEADERS="$(K="$(k NOTION_API_KEY)" python3 -c 'import json,os; print(json.dumps({"Authorization": "Bearer " + os.environ["K"], "Notion-Version": "2022-06-28"}))')" ;;
  # browser_task (Haiku pianifica, Jev clicca) usa una chiave Anthropic dedicata dell'org «Lemons»
  jev) export TYPESAFE_API_KEY="$(k TYPESAFE_API_KEY)"; export JEV_PLANNER_API_KEY="$(k JEV_ANTHROPIC_API_KEY)" ;;
  # chiave API, niente OAuth che scade. mcp-remote espande ${LINEAR_AUTH} dall'ambiente: la chiave non si vede in ps
  linear) export LINEAR_AUTH="Bearer $(k LINEAR_API_KEY)"; set -- "$@" --header 'Authorization:${LINEAR_AUTH}' ;;
  # token dell'agente treg `hermes` (tetto 200 chiamate/giorno)
  treg) export TREG_AUTH="Bearer $(k TREG_HERMES_TOKEN)"; set -- "$@" --header 'Authorization:${TREG_AUTH}' ;;
  *) echo "server sconosciuto: $nome" >&2; exit 2 ;;
esac
exec "$QUI/mcp_pigro.py" "$nome" -- "$@"
