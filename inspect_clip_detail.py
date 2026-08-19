import json
import zipfile

path = r"C:\Users\USER\Desktop\쇼츠\야담\곰보라 놀림받던 산골 처녀, 대감 댁 탕약에 손을 댄 진짜 이유\영상_1줄_10자.vrew"

with zipfile.ZipFile(path, 'r') as z:
    data = json.loads(z.read('project.json').decode('utf-8'))
    transcript = data.get('transcript', {})
    clips = transcript.get('clips', [])
    print(f"총 클립 수: {len(clips)}")
    if clips:
        print("\n--- 첫번째 클립 전체 구조 ---")
        print(json.dumps(clips[0], ensure_ascii=False, indent=2))
        print("\n--- 두번째 클립 전체 구조 ---")
        print(json.dumps(clips[1], ensure_ascii=False, indent=2))
