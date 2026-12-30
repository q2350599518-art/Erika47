@echo off
setlocal
pushd "%~dp0"
set "PYTHONUTF8=1"
set "PYTHONDONTWRITEBYTECODE=1"
if exist ".venv\Scripts\python.exe" (
  ".venv\Scripts\python.exe" -B launcher.py %*
) else (
  py -3.12 -c "import sys" >nul 2>nul
  if errorlevel 1 (
    python -B launcher.py %*
  ) else (
    py -3.12 -B launcher.py %*
  )
)
set "returncode=%errorlevel%"
popd
if not "%returncode%"=="0" (
  echo Could not finish the render. See the error above.
  if "%~1"=="" pause
)
exit /b %returncode%
