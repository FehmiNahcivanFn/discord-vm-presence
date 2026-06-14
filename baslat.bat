@echo off
title VM Presence for Discord
cd /d "%~dp0"

echo ================================================
echo   VM Presence for Discord - Baslatiliyor...
echo ================================================
echo.

:: Virtual environment varsa kullan, yoksa sistem Python'unu kullan
if exist "venv\Scripts\python.exe" (
    echo [INFO] Virtual environment bulundu, kullaniliyor...
    "venv\Scripts\python.exe" src\main.py
) else (
    echo [INFO] Sistem Python kullaniliyor...
    python src\main.py
)

echo.
echo [INFO] Program sonlandi. Kapatmak icin bir tuse basin...
pause > nul
