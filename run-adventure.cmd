@echo off
setlocal DisableDelayedExpansion
set "WORKBENCH=%~dp0.workbench"
set "BUNDLED_PYTHON=%WORKBENCH%\.setup-payload\python\python.exe"
if not exist "%WORKBENCH%\SETUP.cmd" goto missing
if not exist "%BUNDLED_PYTHON%" goto missing

robocopy "%~dp0src\student" "%WORKBENCH%\src\student" *.py /S /NFL /NDL /NJH /NJS /NP
if errorlevel 8 (
    echo Could not copy the student code.
    if /I not "%~1"=="--check" pause
    exit /b 1
)

if /I "%~1"=="--check" goto check
if not exist "%WORKBENCH%\.venv\Scripts\python.exe" goto setup
if not exist "%WORKBENCH%\.setup\environment-ready.json" goto setup
goto launch

:missing
echo Extract the complete Adventure-Student.zip into the .workbench folder first.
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
