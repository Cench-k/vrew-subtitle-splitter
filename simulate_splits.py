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

def test_split_lengths(max_len):
    samples = []
    for c in clips:
        m_words = [w for w in c.get('words', []) if w.get('type') == 0 and w.get('text', '').strip()]
        full_text = " ".join([w.get('text', '').strip() for w in m_words])
        if len(full_text) > max_len:
            groups = []
            curr = []
            curr_l = 0
            for w in m_words:
                t = w.get('text', '').strip()
                add_l = len(t) + (1 if curr else 0)
                if curr and curr_l + add_l > max_len:
                    groups.append(" ".join([x.get('text', '').strip() for x in curr]))
                    curr = [w]
                    curr_l = len(t)
                else:
                    curr.append(w)
                    curr_l += add_l
            if curr:
                groups.append(" ".join([x.get('text', '').strip() for x in curr]))
            samples.append((full_text, groups))
            if len(samples) >= 3:
                break
    return samples

for limit in [14, 16, 18, 20]:
    print(f"\n================ [ {limit}자 기준 분할 예시 ] ================")
    for orig, grps in test_split_lengths(limit):
        print(f"원본 ({len(orig)}자): {orig}")
        for i, g in enumerate(grps):
            print(f"  -> [{i+1}] ({len(g)}자): {g}")
