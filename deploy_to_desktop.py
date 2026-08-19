import os
import shutil

desktop = os.path.join(os.environ['USERPROFILE'], 'Desktop')
target_folder = os.path.join(desktop, 'Vrew-자막1줄분할기')
src_folder = r'C:\Users\USER\.gemini\antigravity-ide\scratch\vrew-subtitle-splitter'

shutil.copytree(src_folder, target_folder, dirs_exist_ok=True)

f1 = os.path.join(desktop, '[드래그앤드롭] Vrew 1줄 변환.bat')
content1 = """@echo off
setlocal
cd /d "%~dp0Vrew-자막1줄분할기"
if "%~1"=="" (
    echo [사용법] .vrew 파일을 이 파일 아이콘 위로 드래그 앤 드롭하세요.
    echo.
    pause
    exit /b 1
)
python cli.py "%~1" --limit 18
echo.
pause
"""
with open(f1, 'w', encoding='cp949') as f:
    f.write(content1)

f2 = os.path.join(desktop, '[실행] Vrew 자막 분할 프로그램.bat')
content2 = """@echo off
setlocal
cd /d "%~dp0Vrew-자막1줄분할기"
start "" pythonw app_gui.py
exit
"""
with open(f2, 'w', encoding='cp949') as f:
    f.write(content2)

print("바탕화면 18자 최적화 배포 완료!")
