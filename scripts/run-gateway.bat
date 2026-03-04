@echo off
REM Start OpenClaw gateway (for scheduled task or manual run).
REM No PowerShell required - avoids execution policy issues.

set "REPO_ROOT=%~dp0.."
cd /d "%REPO_ROOT%"

REM Add common Node/npm paths for Task Scheduler
set "PATH=%ProgramFiles%\nodejs;%APPDATA%\npm;%PATH%"

pnpm openclaw gateway run
