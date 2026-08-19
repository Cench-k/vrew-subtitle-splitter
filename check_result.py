import os
import json
import zipfile

path = r"C:\Users\USER\Desktop\쇼츠\야담\곰보라 놀림받던 산골 처녀, 대감 댁 탕약에 손을 댄 진짜 이유\영상_1줄_10자.vrew"

if not os.path.exists(path):
    print("파일이 존재하지 않습니다.")
    exit(1)

print(f"파일 존재 확인: {path}")
print(f"파일 크기: {os.path.getsize(path):,} bytes")

with zipfile.ZipFile(path, 'r') as z:
    for name in z.namelist():
        if name.endswith('.json'):
            data = json.loads(z.read(name).decode('utf-8'))
            clips = []
            if 'scenes' in data:
                for s in data['scenes']:
                    clips.extend(s.get('clips', []))
            elif 'clips' in data:
                clips = data.get('clips', [])
            
            print(f"\n[검사 결과]")
            print(f"총 클립 수: {len(clips)}개")
            print(f"\n[실제 분할된 클립 미리보기 (처음 8개)]")
            for i, c in enumerate(clips[:8]):
                txt = c.get('transcript') or c.get('text') or ''
                start = c.get('start', 0)
                end = c.get('end', 0)
                print(f"  클립 {i+1:02d}: [{txt}] (글자수: {len(txt)}자, 시간: {start:.2f}s ~ {end:.2f}s)")
            break
