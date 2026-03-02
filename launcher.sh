#!/usr/bin/env bash
set -euo pipefail

MODE="${1:-local}"      # local | prod
ACTION="${2:-up}"       # up | down | restart | logs | ps
BUILD="${3:-}"          # --build (optional)

if [[ "$MODE" != "local" && "$MODE" != "prod" ]]; then
  echo "Invalid mode: $MODE (use local|prod)"
  exit 1
fi

if [[ "$ACTION" != "up" && "$ACTION" != "down" && "$ACTION" != "restart" && "$ACTION" != "logs" && "$ACTION" != "ps" ]]; then
  echo "Invalid action: $ACTION (use up|down|restart|logs|ps)"
  exit 1
fi

backend_template="backend/.env.local.example"
frontend_template="frontend/.env.local.example"
backend_mode_file="backend/.env.local"
frontend_mode_file="frontend/.env.local"
compose_files=(-f docker-compose.yml)

if [[ "$MODE" == "prod" ]]; then
  backend_template="backend/.env.prod.example"
  frontend_template="frontend/.env.prod.example"
  backend_mode_file="backend/.env.prod"
  frontend_mode_file="frontend/.env.prod"
  compose_files+=(-f docker-compose.prod.yml)
fi

[[ -f "$backend_mode_file" ]] || cp "$backend_template" "$backend_mode_file"
[[ -f "$frontend_mode_file" ]] || cp "$frontend_template" "$frontend_mode_file"
cp "$backend_mode_file" backend/.env
cp "$frontend_mode_file" frontend/.env

case "$ACTION" in
  up)
    docker compose "${compose_files[@]}" up -d ${BUILD:-}
    ;;
  down)
    docker compose "${compose_files[@]}" down
    ;;
  restart)
    docker compose "${compose_files[@]}" down
    docker compose "${compose_files[@]}" up -d ${BUILD:-}
    ;;
  logs)
    docker compose "${compose_files[@]}" logs -f --tail=100
    ;;
  ps)
    docker compose "${compose_files[@]}" ps
    ;;
esac
