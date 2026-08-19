import os
import json
import zipfile
from vrew_engine import VrewEngine

def test_engine():
    test_dir = os.path.dirname(os.path.abspath(__file__))
    sample_vrew = os.path.join(test_dir, "sample_test.vrew")
    
    # 가상 project.json 생성 (폰트 170pt, 긴 자막 포함 테스트 케이스)
    project_json = {
        "version": "2.0.0",
        "projectMeta": {
            "title": "테스트 프로젝트",
            "resolution": {"width": 1920, "height": 1080}
        },
        "scenes": [
            {
                "id": "scene_1",
                "clips": [
                    {
                        "id": "clip_1",
                        "start": 0.0,
                        "end": 4.5,
                        "duration": 4.5,
                        "transcript": "안녕하세요 오늘은 브루 자막을 한 줄로 만드는 자동화 도구를 테스트합니다.",
                        "words": [
                            {"id": "w1", "text": "안녕하세요", "start": 0.0, "end": 0.8, "duration": 0.8},
                            {"id": "w2", "text": "오늘은", "start": 0.9, "end": 1.4, "duration": 0.5},
                            {"id": "w3", "text": "브루", "start": 1.5, "end": 1.9, "duration": 0.4},
                            {"id": "w4", "text": "자막을", "start": 2.0, "end": 2.5, "duration": 0.5},
                            {"id": "w5", "text": "한", "start": 2.6, "end": 2.8, "duration": 0.2},
                            {"id": "w6", "text": "줄로", "start": 2.9, "end": 3.2, "duration": 0.3},
                            {"id": "w7", "text": "만드는", "start": 3.3, "end": 3.8, "duration": 0.5},
                            {"id": "w8", "text": "자동화", "start": 3.9, "end": 4.5, "duration": 0.6}
                        ],
                        "audio": {
                            "start": 0.0,
                            "end": 4.5,
                            "duration": 4.5
                        }
                    },
                    {
                        "id": "clip_2",
                        "start": 4.6,
                        "end": 6.0,
                        "duration": 1.4,
                        "transcript": "짧은 자막입니다.",
                        "words": [
                            {"id": "w9", "text": "짧은", "start": 4.6, "end": 5.1, "duration": 0.5},
                            {"id": "w10", "text": "자막입니다.", "start": 5.2, "end": 6.0, "duration": 0.8}
                        ]
                    }
                ]
            }
        ]
    }
    
    # zip(.vrew)으로 패키징
    with zipfile.ZipFile(sample_vrew, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("project.json", json.dumps(project_json, ensure_ascii=False, indent=2))
        
    print(f"[1] 가상 샘플 생성 완료: {sample_vrew}")
    
    # 폰트 170pt 기준 (최대 글자수 10자) 분할 실행
    engine = VrewEngine(max_chars_per_line=10)
    output_vrew, stats = engine.split_vrew_file(sample_vrew)
    
    print(f"[2] 분할 완료: {output_vrew}")
    print(f"[3] 통계 결과: {stats}")
    
    # 결과 파일 내부 확인
    with zipfile.ZipFile(output_vrew, "r") as z:
        res_json = json.loads(z.read("project.json").decode("utf-8"))
        
    print("\n[4] 분할된 클립 목록 확인:")
    for scene in res_json.get("scenes", []):
        for idx, clip in enumerate(scene.get("clips", [])):
            print(f"  클립 {idx+1}: [{clip.get('transcript')}] (글자수: {len(clip.get('transcript'))}자, 시작: {clip.get('start')}s ~ 끝: {clip.get('end')}s)")

if __name__ == "__main__":
    test_engine()
