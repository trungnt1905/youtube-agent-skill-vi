#!/usr/bin/env python3
"""transcribe.py - Tách phụ đề tiếng Việt (.srt và .json) chạy 100% local bằng faster-whisper.

    python tools/transcribe.py raw_audio.mp3
    python tools/transcribe.py raw_audio.wav --model small --language vi
"""
import argparse
import json
import os
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def fmt_srt_ts(seconds: float) -> str:
    ms = max(0, int(round(seconds * 1000)))
    h, rem = divmod(ms, 3_600_000)
    m, rem = divmod(rem, 60_000)
    s, ms = divmod(rem, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main() -> None:
    parser = argparse.ArgumentParser(description="Transcribe audio to .srt and .json locally using faster-whisper.")
    parser.add_argument("audio", help="Đường dẫn file thu âm (.mp3, .wav, .m4a, ...)")
    parser.add_argument("--model", default="small", help="Model faster-whisper (tiny, base, small, medium). Mặc định: small")
    parser.add_argument("--language", default="vi", help="Mã ngôn ngữ (mặc định: vi)")
    parser.add_argument("--out-dir", default=None, help="Thư mục lưu kết quả (mặc định cùng thư mục với file audio)")
    args = parser.parse_args()

    if not os.path.exists(args.audio):
        print(f"Không tìm thấy file: {args.audio}", file=sys.stderr)
        sys.exit(1)

    from faster_whisper import WhisperModel

    out_dir = args.out_dir or os.path.dirname(os.path.abspath(args.audio))
    os.makedirs(out_dir, exist_ok=True)
    stem = os.path.splitext(os.path.basename(args.audio))[0]
    srt_path = os.path.join(out_dir, f"{stem}.srt")
    json_path = os.path.join(out_dir, f"{stem}.json")

    print(f"Đang nạp model faster-whisper ({args.model}, CPU int8)...")
    model = WhisperModel(args.model, device="cpu", compute_type="int8")

    segments_gen, info = model.transcribe(
        args.audio,
        language=args.language,
        vad_filter=True,
        vad_parameters={"min_silence_duration_ms": 350},
    )

    segments = []
    srt_lines = []
    for idx, seg in enumerate(segments_gen, start=1):
        text = seg.text.strip()
        if not text:
            continue
        start = round(float(seg.start), 3)
        end = round(float(seg.end), 3)
        segments.append({"id": idx, "start": start, "end": end, "text": text})
        srt_lines.append(f"{idx}\n{fmt_srt_ts(start)} --> {fmt_srt_ts(end)}\n{text}\n")

    with open(srt_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(srt_lines))

    with open(json_path, "w", encoding="utf-8") as fh:
        json.dump(
            {"language": info.language, "duration": round(float(info.duration), 3), "segments": segments},
            fh,
            indent=2,
            ensure_ascii=False,
        )

    print(f"Đã tạo: {srt_path} ({len(segments)} đoạn, tổng {info.duration:.2f}s)")
    print(f"Đã tạo: {json_path}")


if __name__ == "__main__":
    main()
