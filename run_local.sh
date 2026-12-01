#!/usr/bin/env bash
# ==============================================================================
# CareerOS 2.0 — 1-Click Local Studio Launcher (macOS / Linux)
# ==============================================================================
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

if command -v python3 >/dev/null 2>&1; then
    PYTHON_CMD="python3"
elif command -v python >/dev/null 2>&1; then
    PYTHON_CMD="python"
else
    echo "❌ Python was not found. Please install Python 3.9+."
    exit 1
fi

exec "$PYTHON_CMD" run_local.py "$@"
