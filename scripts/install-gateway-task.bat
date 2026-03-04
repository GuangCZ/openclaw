@echo off
REM Install OpenClaw Gateway as scheduled task (runs at user logon).
REM Run this batch as Administrator: right-click -> Run as administrator.

set "SCRIPT_DIR=%~dp0"
set "BAT_PATH=%SCRIPT_DIR%run-gateway.bat"
set "TASK_NAME=OpenClaw Gateway"

echo Creating scheduled task: %TASK_NAME%
echo Trigger: At user logon
echo Script: %BAT_PATH%
echo.

schtasks /create /tn "%TASK_NAME%" /tr "cmd.exe /c \"%BAT_PATH%\"" /sc onlogon /ru "%USERNAME%" /f

if %ERRORLEVEL% equ 0 (
    echo.
    echo Task created. Gateway will start when you log in.
    echo To start now: schtasks /run /tn "%TASK_NAME%"
    echo To remove:    schtasks /delete /tn "%TASK_NAME%" /f
) else (
    echo Task creation failed. Run this batch as Administrator.
    exit /b 1
)
