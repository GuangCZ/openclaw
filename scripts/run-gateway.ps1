# OpenClaw Gateway - startup script for scheduled task
# Run at user logon so gateway stays up without an open terminal.

$ErrorActionPreference = "Stop"
$repoRoot = Split-Path -Parent $PSScriptRoot
$logDir = Join-Path $env:USERPROFILE ".openclaw"
$logFile = Join-Path $logDir "gateway-task.log"

# Ensure log dir exists
if (-not (Test-Path $logDir)) { New-Item -ItemType Directory -Path $logDir -Force | Out-Null }

function Log($msg) {
    $ts = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    "$ts $msg" | Add-Content -Path $logFile -Encoding UTF8
}

# Task Scheduler often has minimal PATH; add Node and pnpm locations
$pathsToAdd = @(
    "${env:ProgramFiles}\nodejs",
    "${env:APPDATA}\npm",
    "${env:LOCALAPPDATA}\Programs\node",
    (Join-Path $repoRoot "node_modules\.bin")
)
foreach ($p in $pathsToAdd) {
    if (Test-Path $p) { $env:PATH = "$p;$env:PATH" }
}

Set-Location $repoRoot
Log "Starting gateway from $repoRoot"
Log "PATH (first 200 chars): $($env:PATH.Substring(0, [Math]::Min(200, $env:PATH.Length)))..."

try {
    # Prefer pnpm from repo; fallback to npx/node
    $pnpmCmd = Get-Command pnpm -ErrorAction SilentlyContinue
    if ($pnpmCmd) {
        Log "Using pnpm: $($pnpmCmd.Source)"
        & pnpm openclaw gateway run
    } else {
        Log "pnpm not found, trying npx"
        & npx openclaw gateway run
    }
} catch {
    Log "Error: $_"
    throw
}
