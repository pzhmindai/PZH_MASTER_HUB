@echo off
setlocal
cd /d "%~dp0"
if not exist ".env" (
  copy /Y ".env.example" ".env" >nul
  echo Created .env from .env.example.
  echo Open .env in Notepad and enter credentials locally. Do not share them.
) else (
  echo .env already exists; leaving it unchanged.
)
if not exist "workspace" mkdir "workspace"
echo.
echo Setup files are ready. Edit .env, then run run.bat.
pause
