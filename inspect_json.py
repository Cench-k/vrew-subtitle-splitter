import json
import zipfile

path = r"C:\Users\USER\Desktop\쇼츠\야담\곰보라 놀림받던 산골 처녀, 대감 댁 탕약에 손을 댄 진짜 이유\영상_1줄_10자.vrew"

with zipfile.ZipFile(path, 'r') as z:
    json_files = [n for n in z.namelist() if n.endswith('.json')]
    print("JSON 파일 목록:", json_files)
    for jf in json_files:
        print(f"\n--- {jf} ---")
        data = json.loads(z.read(jf).decode('utf-8'))
        if isinstance(data, dict):
            for k in data.keys():
                v = data[k]
                if isinstance(v, list):
                    print(f"Key '{k}': list of {len(v)} items")
                    if v and isinstance(v[0], dict):
                        print(f"  Item 0 keys: {list(v[0].keys())}")
                        # 클립/단어/자막 관련 내용 출력
                        for sub_k in ["text", "words", "clips", "paragraphs", "subtitles", "lines"]:
                            if sub_k in v[0]:
                                print(f"    v[0]['{sub_k}']: {str(v[0][sub_k])[:100]}")
                elif isinstance(v, dict):
                    print(f"Key '{k}': dict with keys {list(v.keys())}")
                else:
                    print(f"Key '{k}': {str(v)[:50]}")
