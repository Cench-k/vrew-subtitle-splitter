import os
import json
import zipfile
import shutil
import uuid
import copy
from typing import List, Dict, Any, Tuple, Optional

class VrewEngine:
    """
    Vrew (.vrew) 스마트 호흡(숨쉬는 구간 / 쉼표 / 구두점 / 어미) 기반 1줄 자막 자동 분할 엔진
    - 무조건 글자 수로 기계적 분할 X
    - 1줄 안전 길이(18~20자) 이내면 온전히 1줄 유지
    - 긴 문장은 화자의 숨쉬는 지점(쉼표, pause, 연결 어미)에서 자연스럽게 분할
    - type: 2 (엔드 마커) 타임스탬프 100% 보존으로 음성 싱크 완벽 일치
    """
    def __init__(self, max_chars_per_line: int = 18):
        self.max_chars_per_line = max(10, max_chars_per_line)

    def split_vrew_file(self, input_vrew_path: str, output_vrew_path: Optional[str] = None) -> Tuple[str, Dict[str, Any]]:
        if not os.path.exists(input_vrew_path):
            raise FileNotFoundError(f"파일을 찾을 수 없습니다: {input_vrew_path}")

        if output_vrew_path is None:
            base, ext = os.path.splitext(input_vrew_path)
            output_vrew_path = f"{base}_스마트1줄_{self.max_chars_per_line}자{ext}"

        temp_dir = os.path.join(os.path.dirname(os.path.abspath(input_vrew_path)), f"_temp_vrew_{uuid.uuid4().hex[:8]}")
        os.makedirs(temp_dir, exist_ok=True)

        try:
            with zipfile.ZipFile(input_vrew_path, 'r') as zip_ref:
                zip_ref.extractall(temp_dir)

            json_rel_path = self._find_project_json(temp_dir)
            if not json_rel_path:
                raise ValueError("Vrew 프로젝트 내부 JSON 데이터를 찾을 수 없습니다.")

            json_path = os.path.join(temp_dir, json_rel_path)
            with open(json_path, 'r', encoding='utf-8') as f:
                project_data = json.load(f)

            stats = self._process_project_data(project_data)

            with open(json_path, 'w', encoding='utf-8') as f:
                json.dump(project_data, f, ensure_ascii=False, indent=2)

            self._create_vrew_zip(temp_dir, output_vrew_path)

            return output_vrew_path, stats

        finally:
            if os.path.exists(temp_dir):
                shutil.rmtree(temp_dir, ignore_errors=True)

    def _find_project_json(self, base_dir: str) -> Optional[str]:
        if os.path.exists(os.path.join(base_dir, "project.json")):
            return "project.json"
        for fname in os.listdir(base_dir):
            if fname.endswith(".json"):
                return fname
        for root, _, files in os.walk(base_dir):
            for fname in files:
                if fname.endswith(".json"):
                    return os.path.relpath(os.path.join(root, fname), base_dir)
        return None

    def _process_project_data(self, data: Dict[str, Any]) -> Dict[str, Any]:
        stats = {
            "original_clips": 0,
            "result_clips": 0,
            "split_count": 0
        }

        if "transcript" in data and isinstance(data["transcript"], dict) and "clips" in data["transcript"]:
            orig_clips = data["transcript"]["clips"]
            stats["original_clips"] = len(orig_clips)
            new_clips, split_cnt = self._split_clip_list(orig_clips)
            data["transcript"]["clips"] = new_clips
            stats["result_clips"] = len(new_clips)
            stats["split_count"] = split_cnt
            return stats

        if "scenes" in data and isinstance(data["scenes"], list):
            for scene in data["scenes"]:
                if isinstance(scene, dict) and "clips" in scene:
                    stats["original_clips"] += len(scene["clips"])
                    new_clips, split_cnt = self._split_clip_list(scene["clips"])
                    scene["clips"] = new_clips
                    stats["result_clips"] += len(new_clips)
                    stats["split_count"] += split_cnt
        elif "clips" in data and isinstance(data["clips"], list):
            stats["original_clips"] = len(data["clips"])
            new_clips, split_cnt = self._split_clip_list(data["clips"])
            data["clips"] = new_clips
            stats["result_clips"] = len(new_clips)
            stats["split_count"] = split_cnt

        return stats

    def _split_clip_list(self, clips: List[Dict[str, Any]]) -> Tuple[List[Dict[str, Any]], int]:
        new_clips = []
        split_count = 0

        for clip in clips:
            if not isinstance(clip, dict):
                new_clips.append(clip)
                continue

            words = clip.get("words", [])
            meaningful = [w for w in words if isinstance(w, dict) and w.get("type") == 0 and w.get("text", "").strip()]
            
            if len(meaningful) > 1:
                full_text = " ".join([w.get("text", "").strip() for w in meaningful])
                if len(full_text) > self.max_chars_per_line:
                    split_res = self._split_single_clip_smart(clip)
                    if len(split_res) > 1:
                        split_count += 1
                        new_clips.extend(split_res)
                        continue

            new_clips.append(clip)

        return new_clips, split_count

    def _split_single_clip_smart(self, clip: Dict[str, Any]) -> List[Dict[str, Any]]:
        """스마트 호흡/숨쉬는 구간 기반 분할"""
        words = clip.get("words", [])
        if not words:
            return [clip]

        content_words = [w for w in words if isinstance(w, dict) and w.get("type") in (0, 1)]
        if not content_words:
            return [clip]

        meaningful = [w for w in content_words if w.get("type") == 0 and w.get("text", "").strip()]
        full_text = " ".join([w.get("text", "").strip() for w in meaningful])

        # 1줄 안전 길이 이하면 유지
        if len(full_text) <= self.max_chars_per_line:
            return [clip]

        word_groups: List[List[Dict[str, Any]]] = []
        current_group: List[Dict[str, Any]] = []

        connective_endings = ['고', '며', '는데', '은데', '지만', '면', '으면', '서', '어서', '아서', '하여', '록', '도록']

        for i, w in enumerate(content_words):
            current_group.append(w)
            grp_text = " ".join([x.get("text", "").strip() for x in current_group if x.get("type") == 0])

            # 너무 짧으면 (7자 미만) 계속 누적
            if len(grp_text) < 7:
                continue

            is_pause = False
            w_text = w.get("text", "").strip()

            # 1. 쉼표, 마침표, 구두점
            if any(w_text.endswith(p) for p in [',', '.', '!', '?', '~']):
                is_pause = True

            # 2. 뒤에 오는 무음(type: 1 pause)
            if i + 1 < len(content_words) and content_words[i+1].get("type") == 1:
                is_pause = True

            # 3. 자연스러운 연결 어미
            for ending in connective_endings:
                if w_text.endswith(ending) and len(w_text) >= 2:
                    is_pause = True
                    break

            # 다음 남은 단어가 있는지 확인
            remaining = content_words[i+1:]
            rem_meaningful = [x for x in remaining if x.get("type") == 0 and x.get("text", "").strip()]

            if rem_meaningful:
                # 숨쉬는 구간에서 끊거나, 최대 길이(max_chars_per_line) 도달 시 끊기
                if (is_pause and len(grp_text) <= self.max_chars_per_line) or (len(grp_text) >= self.max_chars_per_line):
                    word_groups.append(current_group)
                    current_group = []

        if current_group:
            rem_text = " ".join([x.get("text", "").strip() for x in current_group if x.get("type") == 0])
            if word_groups and len(rem_text) <= 4:
                word_groups[-1].extend(current_group)
            else:
                word_groups.append(current_group)

        if len(word_groups) <= 1:
            return [clip]

        orig_id = clip.get("id", uuid.uuid4().hex)
        result_clips = []

        for i, group in enumerate(word_groups):
            new_clip = copy.deepcopy(clip)
            new_clip["id"] = f"{orig_id}_{i+1}"

            # 텍스트 재구성
            group_texts = [w.get("text", "").strip() for w in group if w.get("type") == 0 and w.get("text", "").strip()]
            reconstructed_text = " ".join(group_texts).strip()

            # 마지막 단어의 끝 시간 계산
            last_end_time = 0.0
            for w in group:
                s = float(w.get("originalStartTime", 0.0) or 0.0)
                d = float(w.get("duration", 0.0) or 0.0)
                if s + d > last_end_time:
                    last_end_time = s + d

            # 필수 type: 2 (엔드 마커) 삽입
            end_marker = {
                "id": uuid.uuid4().hex[:10],
                "text": "",
                "playbackRate": 1,
                "duration": 0,
                "aligned": False,
                "type": 2,
                "originalDuration": 0,
                "originalStartTime": round(last_end_time, 4),
                "truncatedWords": [],
                "assetIds": []
            }
            new_clip["words"] = copy.deepcopy(group) + [end_marker]

            # captions 갱신 (화면 1줄 표시)
            new_clip["captions"] = [
                {
                    "text": [
                        {
                            "insert": reconstructed_text + "\n"
                        }
                    ]
                },
                {
                    "text": [
                        {
                            "insert": "\n"
                        }
                    ]
                }
            ]

            if "transcript" in new_clip:
                new_clip["transcript"] = reconstructed_text
            if "text" in new_clip:
                new_clip["text"] = reconstructed_text

            result_clips.append(new_clip)

        return result_clips

    def _create_vrew_zip(self, source_dir: str, output_path: str):
        os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
        temp_zip_path = output_path + ".tmp"
        with zipfile.ZipFile(temp_zip_path, 'w', compression=zipfile.ZIP_DEFLATED) as zip_out:
            for root, _, files in os.walk(source_dir):
                for file in files:
                    file_path = os.path.join(root, file)
                    rel_path = os.path.relpath(file_path, source_dir)
                    zip_out.write(file_path, rel_path)
        if os.path.exists(output_path):
            os.remove(output_path)
        shutil.move(temp_zip_path, output_path)

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        engine = VrewEngine(max_chars_per_line=18)
        out_file, stats = engine.split_vrew_file(sys.argv[1])
        print(f"변환 완료: {out_file}")
        print(f"통계: {stats}")
