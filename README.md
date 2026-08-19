# 🎬 Vrew 1줄 자막 자동 분할기 (폰트 170pt 맞춤)

Vrew에서 AI 목소리 생성까지 완료한 프로젝트 파일(`.vrew`)을 넣으면, **폰트 사이즈 170pt(16:9 비율)** 기준에 맞추어 **음성-자막 싱크를 완벽히 유지하면서 모든 자막을 1줄 단위로 자동 분할**해 주는 도구입니다.

---

## 🌟 주요 특징

1. **AI 음성-자막 싱크 100% 보존**: Vrew 내부의 단어별 오디오 타임스탬프(`words` 데이터)를 분할 클립에 그대로 연동하여 음성과 자막 타이밍이 어긋나지 않습니다.
2. **폰트 170pt 최적화**: 16:9 화면에서 대형 폰트(170pt) 사용 시 1줄에 들어갈 수 있는 최적 글자 수(기본 10자, 8~14자 조절 가능)로 자연스럽게 분할합니다.
3. **간편한 GUI 및 드래그 앤 드롭 지원**:
   - `run_splitter.bat` 더블 클릭 ➜ 창이 열려 슬라이더로 조절 후 변환
   - `quick_convert.bat` 위로 `.vrew` 파일을 마우스로 끌어다 놓기 ➜ 1초 만에 즉시 변환

---

## 🚀 사용 방법

### 방법 1. GUI 프로그램 사용 (추천)
1. [`run_splitter.bat`](file:///C:/Users/USER/.gemini/antigravity-ide/scratch/vrew-subtitle-splitter/run_splitter.bat)을 더블 클릭하여 실행합니다.
2. **[파일 찾기]** 버튼으로 원본 `.vrew` 파일을 선택합니다.
3. **1줄 최대 글자 수**를 설정합니다. (폰트 170pt 기준: 8자~12자 권장)
4. **[✨ 1줄 자막으로 자동 변환 시작]** 버튼을 클릭합니다.
5. 변환 완료 후 생성된 `..._1줄_10자.vrew` 파일을 Vrew에서 열면 끝!

### 방법 2. 초간편 드래그 앤 드롭
- 탐색기에서 내 작업 파일(`.vrew`)을 [`quick_convert.bat`](file:///C:/Users/USER/.gemini/antigravity-ide/scratch/vrew-subtitle-splitter/quick_convert.bat) 아이콘 위로 끌어다 놓으면(Drag & Drop) 자동으로 10자 기준 변환이 완료됩니다.

### 방법 3. 명령 프롬프트(CLI) 사용
```bash
python cli.py "내프로젝트.vrew" --limit 10
```

---

## 📁 파일 구조
- [`vrew_engine.py`](file:///C:/Users/USER/.gemini/antigravity-ide/scratch/vrew-subtitle-splitter/vrew_engine.py): Vrew 프로젝트 파싱, 단어 타임스탬프 계산 및 클립 분할 코어 엔진
- [`app_gui.py`](file:///C:/Users/USER/.gemini/antigravity-ide/scratch/vrew-subtitle-splitter/app_gui.py): 직관적인 데스크톱 GUI 프로그램
- [`cli.py`](file:///C:/Users/USER/.gemini/antigravity-ide/scratch/vrew-subtitle-splitter/cli.py): 명령줄 실행기
- [`run_splitter.bat`](file:///C:/Users/USER/.gemini/antigravity-ide/scratch/vrew-subtitle-splitter/run_splitter.bat): GUI 런처
- [`quick_convert.bat`](file:///C:/Users/USER/.gemini/antigravity-ide/scratch/vrew-subtitle-splitter/quick_convert.bat): 드래그 앤 드롭 즉시 변환기
