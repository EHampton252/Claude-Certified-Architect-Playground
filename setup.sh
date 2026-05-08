#!/usr/bin/env bash
# Creates a virtualenv and installs dependencies for every domain folder.
# Usage: bash setup.sh
set -euo pipefail

DOMAINS=(
  01-core-api
  02-prompt-engineering
  03-tool-use
  04-agentic-systems
  05-rag-knowledge
  06-safety-guardrails
  07-production-optimization
)

for domain in "${DOMAINS[@]}"; do
  echo "==> Setting up $domain"
  cd "$domain"

  python3 -m venv .venv
  source .venv/bin/activate
  pip install --quiet --upgrade pip
  pip install --quiet -r requirements.txt
  deactivate

  # Copy .env.example → .env if not already present
  if [ ! -f .env ]; then
    cp .env.example .env
    echo "    Created .env (fill in your ANTHROPIC_API_KEY)"
  fi

  cd ..
done

echo ""
echo "Done. Activate a domain's environment with:"
echo "  source <domain>/.venv/bin/activate"
