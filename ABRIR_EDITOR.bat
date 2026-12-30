@echo off
chcp 65001 >nul
cd /d "%~dp0"
where py >nul 2>nul
if %errorlevel%==0 (
  py -3 editor_eventos.py
  goto fim
)
where python >nul 2>nul
if %errorlevel%==0 (
  python editor_eventos.py
  goto fim
)
echo.
echo Python nao foi encontrado neste PC.
echo Instale o Python 3 em https://www.python.org/downloads/
echo e marque a opcao "Add python.exe to PATH" durante a instalacao.
echo Depois, clique duas vezes neste arquivo de novo.
echo.
pause
exit /b 1
:fim
if %errorlevel% neq 0 (
  echo.
  echo O editor fechou com erro. Confira se o Python 3 esta instalado corretamente.
  pause
)
