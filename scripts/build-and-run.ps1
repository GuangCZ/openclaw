# Build and run OpenClaw from source.
# Requires: Node >= 22.12.0, pnpm (npm install -g pnpm@10.23.0 or corepack enable)
# Run from repo root: .\scripts\build-and-run.ps1

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
Set-Location $root

function Assert-Command($name) {
    if (-not (Get-Command $name -ErrorAction SilentlyContinue)) {
        Write-Error "Required command not found: $name. Install Node >= 22.12.0 and pnpm (e.g. npm install -g pnpm@10.23.0)."
    }
}

Assert-Command "node"
Assert-Command "pnpm"

Write-Host "Step 1/4: pnpm install"
pnpm install
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "Step 2/4: pnpm ui:build"
pnpm ui:build
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "Step 3/4: pnpm build"
pnpm build
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

Write-Host "Step 4/4: Starting gateway (Ctrl+C to stop)"
pnpm openclaw gateway --port 18789 --verbose
