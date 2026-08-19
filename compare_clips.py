import json
import zipfile

orig_p = r"C:\Users\USER\Desktop\쇼츠\야담\곰보라 놀림받던 산골 처녀, 대감 댁 탕약에 손을 댄 진짜 이유\영상.vrew"
split_p = r"C:\Users\USER\Desktop\쇼츠\야담\곰보라 놀림받던 산골 처녀, 대감 댁 탕약에 손을 댄 진짜 이유\영상_1줄_10자.vrew"

with zipfile.ZipFile(orig_p, 'r') as z1:
    orig_data = json.loads(z1.read('project.json').decode('utf-8'))

with zipfile.ZipFile(split_p, 'r') as z2:
    split_data = json.loads(z2.read('project.json').decode('utf-8'))

orig_c1 = orig_data['transcript']['clips'][0]
split_c1 = split_data['transcript']['clips'][0]
split_c2 = split_data['transcript']['clips'][1]

print("=== 원본 Clip 1 ===")
print("words count:", len(orig_c1['words']))
for w in orig_c1['words']:
    print(" ", w)
print("captions:", orig_c1['captions'])

print("\n=== 분할 Clip 1 ===")
print("words count:", len(split_c1['words']))
for w in split_c1['words']:
    print(" ", w)
print("captions:", split_c1['captions'])

print("\n=== 분할 Clip 2 ===")
print("words count:", len(split_c2['words']))
for w in split_c2['words']:
    print(" ", w)
print("captions:", split_c2['captions'])
