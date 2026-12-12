@echo off
title Casino V8
cd /d "%~dp0"
if "%~1"=="run" goto run
where wt >nul 2>nul && (
    wt --size 38,36 -d "%~dp0." --title "Casino V8" cmd /c "%~f0" run
    exit /b
)
:run
py main.py
pause