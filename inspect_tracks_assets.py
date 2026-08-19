import json
import zipfile

orig_path = r"C:\Users\USER\Desktop\쇼츠\야담\곰보라 놀림받던 산골 처녀, 대감 댁 탕약에 손을 댄 진짜 이유\영상.vrew"

with zipfile.ZipFile(orig_path, 'r') as z:
    data = json.loads(z.read('project.json').decode('utf-8'))

props = data.get('props', {})
tracks = props.get('tracks', {})
print(f"tracks type: {type(tracks)}, length: {len(tracks)}")
if isinstance(tracks, dict):
    first_track_keys = list(tracks.keys())[:5]
    print(f"tracks sample keys: {first_track_keys}")
    for k in first_track_keys:
        print(f"\nTrack '{k}':", json.dumps(tracks[k], ensure_ascii=False, indent=2))

assets = props.get('assets', {})
print(f"\nassets type: {type(assets)}, length: {len(assets)}")
if isinstance(assets, dict):
    first_asset_keys = list(assets.keys())[:3]
    for k in first_asset_keys:
        print(f"\nAsset '{k}':", json.dumps(assets[k], ensure_ascii=False, indent=2))
