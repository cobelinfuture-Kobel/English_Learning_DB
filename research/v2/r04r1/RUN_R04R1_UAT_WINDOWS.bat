@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>&1
if errorlevel 1 (set "PY=python") else (set "PY=py -3")
if exist ".uat_venv\Scripts\python.exe" set "PY=.uat_venv\Scripts\python.exe"
%PY% -c "import playwright" >nul 2>&1
if errorlevel 1 (
 %PY% -m venv .uat_venv
 if errorlevel 1 goto failed
 ".uat_venv\Scripts\python.exe" -m pip install playwright==1.51.0
 if errorlevel 1 goto failed
 set "PY=.uat_venv\Scripts\python.exe"
)
%PY% run_uat_r1.py %*
set "RC=%ERRORLEVEL%"
echo Exit code: %RC%
pause
exit /b %RC%
:failed
echo Setup blocked. No browser PASS claimed.
pause
exit /b 1
