import os
import json
import zipfile

path = r"C:\Users\USER\Desktop\쇼츠\야담\곰보라 놀림받던 산골 처녀, 대감 댁 탕약에 손을 댄 진짜 이유\영상_1줄_10자.vrew"

with zipfile.ZipFile(path, 'r') as z:
    for name in z.namelist():
        print("내부 파일:", name)
        if name.endswith('.json'):
            raw_data = z.read(name).decode('utf-8')
            data = json.loads(raw_data)
            print("최상위 키 목록:", list(data.keys()))
            if isinstance(data, dict):
                for k, v in list(data.items())[:10]:
                    if isinstance(v, list):
                        print(f"  키: {k}, 리스트 길이: {len(v)}, 첫번째 요소 타입: {type(v[0]) if v else 'Empty'}")
                        if v and isinstance(v[0], dict):
                            print(f"    요소 내부 키: {list(v[0].keys())}")
                    elif isinstance(v, dict):
                        print(f"  키: {k}, 딕셔너리 내부 키: {list(v.keys())}")
                    else:
                        print(f"  키: {k}, 값: {str(v)[:50]}")
