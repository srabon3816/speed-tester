@echo off
title Speed Tester
cd /d "%~dp0"
where py >nul 2>nul
if not errorlevel 1 (
    py server.py
) else (
    python server.py
)
pause
