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

def smart_split_clip(words, max_chars=18):
    content_words = [w for w in words if w.get('type') in (0, 1)]
    if not content_words:
        return [words]

    meaningful = [w for w in content_words if w.get('type') == 0 and w.get('text', '').strip()]
    full_text = " ".join([w.get('text', '').strip() for w in meaningful])
    
    if len(full_text) <= max_chars:
        return [content_words]

    groups = []
    current_group = []
    
    for i, w in enumerate(content_words):
        current_group.append(w)
        grp_text = " ".join([x.get('text', '').strip() for x in current_group if x.get('type') == 0])
        
        if len(grp_text) < 7:
            continue
            
        is_pause = False
        w_text = w.get('text', '').strip()
        
        # 1. 문장 부호
        if any(w_text.endswith(p) for p in [',', '.', '!', '?', '~']):
            is_pause = True
            
        # 2. 뒤에 type: 1 무음
        if i + 1 < len(content_words) and content_words[i+1].get('type') == 1:
            is_pause = True

        # 3. 연결 어미
        for ending in ['고', '며', '는데', '은데', '지만', '면', '으면', '서', '어서', '아서', '하여', '록', '도록']:
            if w_text.endswith(ending) and len(w_text) >= 2:
                is_pause = True
                break

        # 분할 판단
        remaining = content_words[i+1:]
        rem_meaningful = [x for x in remaining if x.get('type') == 0 and x.get('text', '').strip()]
        
        if rem_meaningful:
            if (is_pause and len(grp_text) <= max_chars) or (len(grp_text) >= max_chars):
                groups.append(current_group)
                current_group = []

    if current_group:
        rem_text = " ".join([x.get('text', '').strip() for x in current_group if x.get('type') == 0])
        if groups and len(rem_text) <= 4:
            groups[-1].extend(current_group)
        else:
            groups.append(current_group)

    return groups if groups else [content_words]

print("=== [스마트 호흡 기반 분할 결과] ===\n")
for i, c in enumerate(clips[:15]):
    words = c.get('words', [])
    m_words = [w for w in words if w.get('type') == 0 and w.get('text', '').strip()]
    full_text = " ".join([w.get('text', '').strip() for w in m_words])
    
    grps = smart_split_clip(words, max_chars=18)
    if len(grps) == 1:
        print(f"[클립 {i+1}] (유지 - 1줄 완벽) [{full_text}] ({len(full_text)}자)")
    else:
        print(f"[클립 {i+1}] (분할 {len(grps)}개) 원본: [{full_text}] ({len(full_text)}자)")
        for g_idx, g in enumerate(grps):
            g_text = " ".join([x.get('text', '').strip() for x in g if x.get('type') == 0])
            print(f"    -> {g_idx+1}: [{g_text}] ({len(g_text)}자)")
