import json
import zipfile

path = r"C:\Users\USER\Desktop\쇼츠\야담\곰보라 놀림받던 산골 처녀, 대감 댁 탕약에 손을 댄 진짜 이유\영상_1줄_10자.vrew"

with zipfile.ZipFile(path, 'r') as z:
    data = json.loads(z.read('project.json').decode('utf-8'))
    props = data.get('props', {})
    print("props keys:", list(props.keys()))
    if 'tracks' in props:
        print("tracks count:", len(props['tracks']))
    if 'ttsClipInfosMap' in props:
        print("ttsClipInfosMap count:", len(props['ttsClipInfosMap']))
        first_k = list(props['ttsClipInfosMap'].keys())[0] if props['ttsClipInfosMap'] else None
        if first_k:
            print("ttsClipInfosMap first item:", first_k, props['ttsClipInfosMap'][first_k])
