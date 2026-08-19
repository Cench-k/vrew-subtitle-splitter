@echo off
setlocal
cd /d "%~dp0"

if "%~1"=="" (
    echo [사용법] .vrew 파일을 이 파일 위로 드래그 앤 드롭하세요.
    pause
    exit /b 1
)

python cli.py "%~1" --limit 10

echo.
pause
