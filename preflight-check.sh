#!/usr/bin/env bash
set -e
echo "[StackSlash Pre-Flight Check]"
python3 --version || python --version
if [ -z "$OPENROUTER_API_KEY" ]; then
  echo "INFO: OPENROUTER_API_KEY not set in shell (dry-run works without it; live mode reads env or ops/.env)."
else
  echo "OK: OPENROUTER_API_KEY detected."
fi
echo "OK: Ready to run python src/run_eval.py --dry-run"
