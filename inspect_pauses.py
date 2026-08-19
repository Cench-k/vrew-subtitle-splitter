import sys
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except: pass

import json
import zipfile

orig_p = r"C:\Users\USER\Desktop\쇼츠\야담\곰보라 놀림받던 산골 처녀, 대감 댁 탕약에 손을 댄 진짜 이유\영상.vrew"

with zipfile.ZipFile(orig_p, 'r') as z:
    orig_data = json.loads(z.read('project.json').decode('utf-8'))

clips = orig_data['transcript']['clips']

print(f"총 {len(clips)}개 클립의 단어 구조 및 숨쉬는 구간(쉼표, type: 1 등) 분석:\n")

for i, c in enumerate(clips[:15]):
    words = c.get('words', [])
    word_descs = []
    for w in words:
        t = w.get('text', '')
        w_type = w.get('type')
        dur = w.get('duration', 0)
        if w_type == 0:
            word_descs.append(f"{t}")
        elif w_type == 1:
            word_descs.append(f"[숨 {dur:.2f}s]")
        elif w_type == 2:
            word_descs.append(f"[끝]")
    print(f"클립 {i+1}: {' '.join(word_descs)}")
