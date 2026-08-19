import json
import zipfile

orig_path = r"C:\Users\USER\Desktop\쇼츠\야담\곰보라 놀림받던 산골 처녀, 대감 댁 탕약에 손을 댄 진짜 이유\영상.vrew"

with zipfile.ZipFile(orig_path, 'r') as z:
    data = json.loads(z.read('project.json').decode('utf-8'))

props = data.get('props', {})
print("props.originalClips:", type(props.get('originalClips')))
if 'originalClips' in props:
    orig_c = props['originalClips']
    if isinstance(orig_c, list):
        print("originalClips len:", len(orig_c))
        if orig_c:
            print("originalClips[0]:", orig_c[0])
    elif isinstance(orig_c, dict):
        print("originalClips keys:", list(orig_c.keys())[:5])

print("\nsceneNames:", data['transcript'].get('sceneNames'))
