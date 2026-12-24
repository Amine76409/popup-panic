@echo off
rem ==========================================
rem  Popup Panic - lanceur (double-clic)
rem  Pour arreter : tape  stop
rem ==========================================
chcp 65001 >nul
title Popup Panic
rem On se place dans le dossier du .bat
cd /d "%~dp0"

rem 1) On cherche Python (py ou python)
set PY=python
where py >nul 2>nul
if %errorlevel%==0 set PY=py

%PY% --version >nul 2>nul
if errorlevel 1 (
    echo [ERREUR] Python n'est pas installe.
    pause
    exit /b
)

rem 2) On installe keyboard si besoin
rem    keyboard = le code stop marche partout
%PY% -c "import keyboard" >nul 2>nul
if errorlevel 1 (
    echo Installation de keyboard...
    %PY% -m pip install keyboard
)

rem 3) On lance la demo
echo.
echo ==========================================
echo   POPUP PANIC - demo sans danger
echo   Pour tout arreter : tape  stop
echo ==========================================
echo.
%PY% popup_panic.py %*

rem 4) On garde la fenetre ouverte pour lire le message de fin
echo.
pause
