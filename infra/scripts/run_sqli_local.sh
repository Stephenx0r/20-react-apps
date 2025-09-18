#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR=$(cd "$(dirname "$0")" && pwd)
REPO_ROOT=$(cd "$SCRIPT_DIR/../.." && pwd)
APP_DIR="$REPO_ROOT/challenges/web-sql-injection/challenge"
FLAG_VALUE=${FLAG:-FLAG{baby_sqli_basics}}
cd "$APP_DIR"
python3 -m venv .venv >/dev/null 2>&1 || true
source .venv/bin/activate
pip install -q -r requirements.txt
export FLAG="$FLAG_VALUE"
exec python app.py
