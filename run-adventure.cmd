@echo off
setlocal DisableDelayedExpansion
set "WORKBENCH=%~dp0."
if exist "%WORKBENCH%\SETUP.cmd" if exist "%WORKBENCH%\.setup-payload\python\python.exe" goto ready

set "WORKBENCH=%~dp0.workbench"
if not exist "%WORKBENCH%\SETUP.cmd" goto missing
if not exist "%WORKBENCH%\.setup-payload\python\python.exe" goto missing

robocopy "%~dp0src\student" "%WORKBENCH%\src\student" *.py /S /NFL /NDL /NJH /NJS /NP
if errorlevel 8 (
    echo Could not copy the student code.
    if /I not "%~1"=="--check" pause
    exit /b 1
)

:ready
set "BUNDLED_PYTHON=%WORKBENCH%\.setup-payload\python\python.exe"
if /I "%~1"=="--check" goto check
if not exist "%WORKBENCH%\.venv\Scripts\python.exe" goto setup
if not exist "%WORKBENCH%\.setup\environment-ready.json" goto setup
goto launch

:missing
echo Clone or download the full repository so the supplied Windows runtime is included.
if /I not "%~1"=="--check" pause
exit /b 1

:setup
call "%WORKBENCH%\SETUP.cmd"
if errorlevel 1 exit /b %errorlevel%

:launch
call "%WORKBENCH%\START.cmd"
exit /b %errorlevel%

:check
"%BUNDLED_PYTHON%" -B "%WORKBENCH%\workbench.py" check
exit /b %errorlevel%
