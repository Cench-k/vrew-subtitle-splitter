import json
import zipfile

orig_path = r"C:\Users\USER\Desktop\쇼츠\야담\곰보라 놀림받던 산골 처녀, 대감 댁 탕약에 손을 댄 진짜 이유\영상.vrew"

with zipfile.ZipFile(orig_path, 'r') as z:
    data = json.loads(z.read('project.json').decode('utf-8'))

print("=== 원본 project.json 구조 정밀 분석 ===")
clips = data['transcript']['clips']
print(f"원본 클립 수: {len(clips)}")
print("\n[클립 1 구조]:")
print(json.dumps(clips[0], ensure_ascii=False, indent=2))
print("\n[클립 2 구조]:")
print(json.dumps(clips[1], ensure_ascii=False, indent=2))

tracks = data.get('props', {}).get('tracks', [])
print(f"\n원본 tracks 수: {len(tracks)}")
if tracks:
    print("\n[Track 0 구조]:")
    print(json.dumps(tracks[0], ensure_ascii=False, indent=2))
    print("\n[Track 1 구조]:")
    print(json.dumps(tracks[1], ensure_ascii=False, indent=2))

files = data.get('files', [])
print(f"\nfiles 수: {len(files)}")
if files:
    print("\n[File 0 구조]:")
    print(json.dumps(files[0], ensure_ascii=False, indent=2))
