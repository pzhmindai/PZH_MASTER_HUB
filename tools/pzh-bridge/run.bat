@echo off
setlocal
cd /d "%~dp0"
if not exist ".env" (
  echo Missing .env. Run setup.bat first.
  pause
  exit /b 1
)
where py >nul 2>nul
if errorlevel 1 (
  echo Python launcher 'py' was not found. Install Python 3.11 or newer.
  pause
  exit /b 1
)
py -3 bridge.py
if errorlevel 1 (
  echo.
  echo PZH Bridge stopped with an error. Review the message above.
  pause
)
