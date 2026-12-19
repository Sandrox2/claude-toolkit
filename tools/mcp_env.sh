#!/bin/bash
# Lancia un server MCP con le sole chiavi che gli servono, lette da ~/ceo-vault/_system/.env (unica fonte).
# Uso: mcp_env.sh <NOME_SERVER> -- comando args...   (usato da ~/.hermes/config.yaml, 09/10/2026)
set -e
ENV=~/ceo-vault/_system/.env
k() { grep "^$1=" "$ENV" | head -1 | cut -d= -f2- | sed 's/^"//;s/"$//'; }
case "$1" in
  # 19/12/2026: JSON costruito da python (una chiave con virgolette o barre rompeva l'intestazione scritta a mano)
  notion) export OPENAPI_MCP_HEADERS="$(K="$(k NOTION_API_KEY)" python3 -c 'import json,os; print(json.dumps({"Authorization": "Bearer " + os.environ["K"], "Notion-Version": "2022-06-28"}))')" ;;
  # 03/12/2026: browser_task (Haiku pianifica, Jev clicca) usa una chiave Anthropic dedicata dell'org «Lemons»
  jev) export TYPESAFE_API_KEY="$(k TYPESAFE_API_KEY)"; export JEV_PLANNER_API_KEY="$(k JEV_ANTHROPIC_API_KEY)" ;;
  # 15/10/2026: Linear via chiave API (niente OAuth che scade). mcp-remote espande ${LINEAR_AUTH} dall'ambiente:
  # la chiave non finisce negli argomenti visibili in ps.
  linear) export LINEAR_AUTH="Bearer $(k LINEAR_API_KEY)"; shift; [ "$1" = "--" ] && shift
          exec "$@" --header 'Authorization:${LINEAR_AUTH}' ;;
  # 28/10/2026: treg (ricerca web e catalogo) al posto di exa; token dell'agente treg `hermes` (tetto 200 chiamate/giorno)
  treg) export TREG_AUTH="Bearer $(k TREG_HERMES_TOKEN)"; shift; [ "$1" = "--" ] && shift
        exec "$@" --header 'Authorization:${TREG_AUTH}' ;;
  *) echo "server sconosciuto: $1" >&2; exit 2 ;;
esac
shift; [ "$1" = "--" ] && shift
exec "$@"
