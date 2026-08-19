import json
import zipfile

orig_path = r"C:\Users\USER\Desktop\쇼츠\야담\곰보라 놀림받던 산골 처녀, 대감 댁 탕약에 손을 댄 진짜 이유\영상.vrew"

with zipfile.ZipFile(orig_path, 'r') as z:
    data = json.loads(z.read('project.json').decode('utf-8'))

clips = data['transcript']['clips']
print(f"총 {len(clips)}개 원본 클립 중 처음 3개 클립의 words 타입과 assetIds:")
for i, c in enumerate(clips[:3]):
    print(f"\n[Clip {i+1}] ID: {c.get('id')}, assetIds: {c.get('assetIds')}")
    for j, w in enumerate(c.get('words', [])):
        print(f"  w{j}: id={w.get('id')}, text='{w.get('text')}', type={w.get('type')}, dur={w.get('duration')}, origStart={w.get('originalStartTime')}, assetIds={w.get('assetIds')}")
