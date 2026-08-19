import json
import zipfile

path = r"C:\Users\USER\Desktop\쇼츠\야담\곰보라 놀림받던 산골 처녀, 대감 댁 탕약에 손을 댄 진짜 이유\영상_1줄_10자.vrew"

with zipfile.ZipFile(path, 'r') as z:
    data = json.loads(z.read('project.json').decode('utf-8'))
    clips = data['transcript']['clips']
    
    print("--- 클립 10개 상세 확인 ---")
    for i, c in enumerate(clips[:10]):
        words_txt = " ".join([w.get('text', '') for w in c.get('words', [])])
        captions = c.get('captions', [])
        cap_texts = []
        for cap in captions:
            for t_obj in cap.get('text', []):
                cap_texts.append(t_obj.get('insert', '').strip())
        cap_str = " | ".join(cap_texts)
        print(f"[{i+1}] words: [{words_txt}]")
        print(f"    captions: [{cap_str}]")
