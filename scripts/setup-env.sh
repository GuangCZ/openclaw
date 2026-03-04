#!/usr/bin/env bash
# Setup environment for OpenClaw from source.
# Requires: Node.js >= 22.12.0 (use nvm/fnm or install from https://nodejs.org/)
# Run from repo root: bash scripts/setup-env.sh

set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

REQUIRED_NODE="22.12.0"

# 1. Check Node.js
if ! command -v node >/dev/null 2>&1; then
  echo "Node.js not found. Please install Node >= $REQUIRED_NODE:"
  echo "  - nvm: nvm install 22 && nvm use 22"
  echo "  - fnm: fnm install 22 && fnm use 22"
  echo "  - Or: https://nodejs.org/"
  exit 1
fi

NODE_VER=$(node -v | sed 's/^v//')
# Simple semver compare: require 22.12.0 or higher
NEED_MAJOR=22
NEED_MINOR=12
MAJOR=$(echo "$NODE_VER" | cut -d. -f1)
MINOR=$(echo "$NODE_VER" | cut -d. -f2)
if [ "$MAJOR" -lt "$NEED_MAJOR" ] || { [ "$MAJOR" -eq "$NEED_MAJOR" ] && [ "$MINOR" -lt "$NEED_MINOR" ]; }; then
  echo "Node.js $NODE_VER is below required $REQUIRED_NODE. Please upgrade."
  exit 1
fi

echo "Node.js: $NODE_VER"

# 2. Enable corepack and prepare pnpm
echo "Enabling corepack and preparing pnpm@10.23.0..."
corepack enable
corepack prepare pnpm@10.23.0 --activate

echo "pnpm: $(pnpm -v)"
echo "Environment ready. Next: pnpm install && pnpm ui:build && pnpm build"
