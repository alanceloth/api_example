#!/usr/bin/env sh
set -e

# Railway provides $PORT; default to 8000 for local usage
: "${PORT:=8000}"

exec uvicorn main:app --host 0.0.0.0 --port "$PORT"
