#!/usr/bin/env bash
"""Install dependencies using uv if available, otherwise use pip and requirements.txt."""
set -euo pipefail

if command -v uv >/dev/null 2>&1; then
  echo "Found uv — installing dependencies via uv"
  uv install
else
  echo "uv not found — falling back to pip and requirements.txt"
  python -m pip install --upgrade pip
  pip install --no-cache-dir -r requirements.txt
fi
