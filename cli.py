import os
import sys
import argparse
from vrew_engine import VrewEngine

# Windows 콘솔 utf-8 강제
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

def main():
    parser = argparse.ArgumentParser(description="Vrew 1줄 자막 자동 분할 CLI")
    parser.add_argument("input_file", help="원본 .vrew 파일 경로")
    parser.add_argument("-l", "--limit", type=int, default=10, help="1줄 최대 글자 수 (기본: 10자, 폰트 170pt 맞춤)")
    parser.add_argument("-o", "--output", default=None, help="출력 .vrew 파일 경로")

    args = parser.parse_args()

    if not os.path.exists(args.input_file):
        print(f"[오류] 파일을 찾을 수 없습니다: {args.input_file}")
        sys.exit(1)

    print("==================================================")
    print("  Vrew 1줄 자막 자동 분할 시작")
    print(f"  - 대상 파일: {args.input_file}")
    print(f"  - 1줄 최대 글자 수: {args.limit}자 (폰트 170pt 맞춤)")
    print("==================================================")

    try:
        engine = VrewEngine(max_chars_per_line=args.limit)
        out_file, stats = engine.split_vrew_file(args.input_file, args.output)

        print("\n[변환 성공]")
        print(f"- 원본 클립 수: {stats['original_clips']}개")
        print(f"- 분할 후 클립 수: {stats['result_clips']}개 (+{stats['result_clips'] - stats['original_clips']}개 분할)")
        print(f"- 분할 발생 횟수: {stats['split_count']}회")
        print(f"- 생성된 결과 파일: {out_file}\n")
    except Exception as e:
        print(f"\n[오류 발생] {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
