#!/usr/bin/env bash
# Build and run OpenClaw from source.
# Requires: Node >= 22.12.0, pnpm (npm install -g pnpm@10.23.0 or corepack enable)
# Run from repo root: bash scripts/build-and-run.sh

set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

command -v node >/dev/null 2>&1 || { echo "Required: node (>= 22.12.0)."; exit 1; }
command -v pnpm >/dev/null 2>&1 || { echo "Required: pnpm. Install with: npm install -g pnpm@10.23.0"; exit 1; }

echo "Step 1/4: pnpm install"
pnpm install

echo "Step 2/4: pnpm ui:build"
pnpm ui:build

echo "Step 3/4: pnpm build"
pnpm build

echo "Step 4/4: Starting gateway (Ctrl+C to stop)"
pnpm openclaw gateway --port 18789 --verbose
