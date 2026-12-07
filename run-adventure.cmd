@echo off
setlocal
set "WORKBENCH=%~dp0.workbench"
if not exist "%WORKBENCH%\SETUP.cmd" (
    echo Extract Adventure-Student.zip into the .workbench folder first.
    pause
    exit /b 1
)

robocopy "%~dp0src\student" "%WORKBENCH%\src\student" *.py /S /NFL /NDL /NJH /NJS /NP
if errorlevel 8 (
    echo Could not copy the student code.
    pause
    exit /b 1
)

if not exist "%WORKBENCH%\.venv\Scripts\python.exe" (
    call "%WORKBENCH%\SETUP.cmd"
    if errorlevel 1 exit /b 1
)

call "%WORKBENCH%\START.cmd"
exit /b %errorlevel%
