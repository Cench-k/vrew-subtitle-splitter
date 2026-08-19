@echo off
setlocal
cd /d "%~dp0"

if "%~1"=="" (
    start "" pythonw app_gui.py
) else (
    start "" pythonw app_gui.py "%~1"
)

exit
