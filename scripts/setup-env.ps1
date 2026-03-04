# Setup environment for OpenClaw from source.
# Requires: Node.js (any 22.x) - install from https://nodejs.org/ or: winget install OpenJS.NodeJS.LTS
# Run from repo root: .\scripts\setup-env.ps1

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
Set-Location $root

$requiredNode = "22.12.0"

function Get-NodeVersion {
    try {
        $v = (node -v 2>$null) -replace '^v', ''
        return [version]$v
    } catch {
        return $null
    }
}

function Get-RequiredVersion {
    return [version]$requiredNode
}

# 1. Check Node.js
$nodeVer = Get-NodeVersion
$reqVer = Get-RequiredVersion

if (-not $nodeVer) {
    Write-Host ("Node.js not found. Please install Node >= " + $requiredNode + ":") -ForegroundColor Yellow
    Write-Host "  - Download: https://nodejs.org/ (choose LTS or Current 22.x)" -ForegroundColor Gray
    Write-Host "  - Or run: winget install OpenJS.NodeJS.LTS" -ForegroundColor Gray
    Write-Host "  - Or use nvm-windows / fnm and run: nvm install 22" -ForegroundColor Gray
    exit 1
}

if ($nodeVer -lt $reqVer) {
    Write-Host ("Node.js " + $nodeVer + " is below required " + $requiredNode + ". Please upgrade.") -ForegroundColor Yellow
    exit 1
}

Write-Host "Node.js: $nodeVer" -ForegroundColor Green

# 2. Enable corepack and prepare pnpm
Write-Host "Enabling corepack and preparing pnpm@10.23.0..."
corepack enable
if ($LASTEXITCODE -ne 0) {
    Write-Host "corepack enable failed. Try: npm install -g pnpm@10.23.0" -ForegroundColor Yellow
    exit 1
}
corepack prepare pnpm@10.23.0 --activate
if ($LASTEXITCODE -ne 0) {
    Write-Host "corepack prepare failed. Try: npm install -g pnpm@10.23.0" -ForegroundColor Yellow
    exit 1
}

$pnpmVer = pnpm -v 2>$null
Write-Host "pnpm: $pnpmVer" -ForegroundColor Green
Write-Host "Environment ready. Next: pnpm install && pnpm ui:build && pnpm build" -ForegroundColor Cyan
