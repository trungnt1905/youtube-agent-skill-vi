#!/usr/bin/env python3
"""clean_audio.py - Tự động cắt khoảng lặng, từ đệm và câu đọc lại khỏi file thu âm bằng FFmpeg.

    python tools/clean_audio.py raw_audio.mp3 raw_audio.srt
    python tools/clean_audio.py raw_audio.mp3 raw_audio.srt --floor 0.45 --out-dir output/
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "skills", "yt-edit"))
from deadair import FILLER_ONLY, load as load_cues, norm  # noqa: E402


def find_ffmpeg() -> str:
    exe = shutil.which("ffmpeg")
    if exe:
        return exe
    winget_root = os.path.join(os.environ.get("LOCALAPPDATA", ""), "Microsoft", "WinGet", "Packages")
    if os.path.isdir(winget_root):
        for root, _, files in os.walk(winget_root):
            if "ffmpeg.exe" in files:
                return os.path.join(root, "ffmpeg.exe")
    raise FileNotFoundError("Không tìm thấy ffmpeg.exe trên hệ thống.")


def find_ffprobe(ffmpeg_exe: str) -> str:
    candidate = os.path.join(os.path.dirname(ffmpeg_exe), "ffprobe.exe")
    if os.path.exists(candidate):
        return candidate
    return shutil.which("ffprobe") or "ffprobe"


def audio_duration(ffprobe_exe: str, path: str) -> float:
    out = subprocess.check_output(
        [ffprobe_exe, "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", path],
        text=True,
    ).strip()
    return float(out)


def fmt_srt_ts(seconds: float) -> str:
    ms = max(0, int(round(seconds * 1000)))
    h, rem = divmod(ms, 3_600_000)
    m, rem = divmod(rem, 60_000)
    s, ms = divmod(rem, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def compute_cuts(cues, floor: float):
    cuts = []
    for i, (s, e, t) in enumerate(cues):
        if FILLER_ONLY.match(t):
            cuts.append({"kind": "FILLER", "start": s, "end": e, "why": t.strip()[:48]})
        if i:
            gap = s - cues[i - 1][1]
            if gap > floor:
                keep = floor / 2
                cuts.append({"kind": "DEAD", "start": round(cues[i - 1][1] + keep, 3), "end": round(s - keep, 3), "why": f"{gap:.2f}s gap"})
        if t.strip() and not FILLER_ONLY.match(t):
            j = i - 1
            while j >= 0 and (FILLER_ONLY.match(cues[j][2]) or not cues[j][2].strip()):
                j -= 1
            if j >= 0:
                a1, b1 = norm(cues[j][2])[:5], norm(t)[:5]
                if len(a1) >= 3 and a1 == b1:
                    cuts.append({"kind": "REPEAT", "start": cues[j][0], "end": cues[j][1], "why": f'restart of "{" ".join(a1)}"'})
    cuts = [c for c in cuts if c["end"] > c["start"]]
    cuts.sort(key=lambda c: c["start"])
    # Merge overlapping cuts
    merged = []
    for c in cuts:
        if not merged or c["start"] > merged[-1][1]:
            merged.append([c["start"], c["end"]])
        else:
            merged[-1][1] = max(merged[-1][1], c["end"])
    return cuts, merged


def invert_intervals(merged_cuts, duration: float, min_keep: float = 0.08):
    kept = []
    cur = 0.0
    for cs, ce in merged_cuts:
        if cs - cur >= min_keep:
            kept.append((round(cur, 3), round(cs, 3)))
        cur = max(cur, ce)
    if duration - cur >= min_keep:
        kept.append((round(cur, 3), round(duration, 3)))
    return kept


def remap_cues(cues, kept):
    out = []
    offset = 0.0
    for ks, ke in kept:
        klen = ke - ks
        for s, e, t in cues:
            if FILLER_ONLY.match(t):
                continue
            ov_s = max(s, ks)
            ov_e = min(e, ke)
            if ov_e - ov_s >= 0.08:
                ns = round(offset + (ov_s - ks), 3)
                ne = round(offset + (ov_e - ks), 3)
                out.append((ns, ne, t))
        offset += klen
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description="Cut DEAD/FILLER/REPEAT segments from audio using FFmpeg.")
    parser.add_argument("audio", help="File thu âm gốc")
    parser.add_argument("srt", help="File phụ đề .srt/.vtt/.json của bản thu âm gốc")
    parser.add_argument("--floor", type=float, default=0.45, help="Ngưỡng cắt khoảng lặng (giây). Mặc định: 0.45")
    parser.add_argument("--out-dir", default=None, help="Thư mục lưu file sau khi cắt")
    parser.add_argument("--dry-run", action="store_true", help="Chỉ in kế hoạch cắt, không render audio")
    args = parser.parse_args()

    ffmpeg_exe = find_ffmpeg()
    ffprobe_exe = find_ffprobe(ffmpeg_exe)
    dur = audio_duration(ffprobe_exe, args.audio)
    cues = load_cues(args.srt)
    raw_cuts, merged_cuts = compute_cuts(cues, args.floor)
    kept = invert_intervals(merged_cuts, dur)

    if not kept:
        print("Không còn đoạn âm thanh nào để giữ lại.", file=sys.stderr)
        sys.exit(1)

    kept_total = sum(e - s for s, e in kept)
    print(f"Thời lượng gốc: {dur:.2f}s -> Sau khi cắt ({len(raw_cuts)} điểm cắt): {kept_total:.2f}s (giảm {dur - kept_total:.2f}s)")
    if args.dry_run:
        for c in raw_cuts:
            print(f"  {c['kind']:<7} {c['start']:7.2f} -> {c['end']:7.2f}  ({c['why']})")
        return

    out_dir = args.out_dir or os.path.dirname(os.path.abspath(args.audio))
    os.makedirs(out_dir, exist_ok=True)
    stem = os.path.splitext(os.path.basename(args.audio))[0]
    cleaned_audio = os.path.join(out_dir, f"{stem}_clean.m4a")
    cleaned_srt = os.path.join(out_dir, f"{stem}_clean.srt")

    tmp_dir = os.path.join(out_dir, f".tmp_clean_{os.getpid()}")
    os.makedirs(tmp_dir, exist_ok=True)
    concat_txt = os.path.join(tmp_dir, "concat.txt")
    try:
        seg_paths = []
        for idx, (ks, ke) in enumerate(kept):
            seg_dur = ke - ks
            fade = min(0.012, seg_dur / 4)
            seg_wav = os.path.join(tmp_dir, f"seg_{idx:04d}.wav")
            seg_paths.append(seg_wav)
            af = (
                f"afade=t=in:st=0:d={fade:.3f},"
                f"afade=t=out:st={max(0.0, seg_dur - fade):.3f}:d={fade:.3f}"
            )
            subprocess.run(
                [
                    ffmpeg_exe, "-y", "-ss", f"{ks:.3f}", "-to", f"{ke:.3f}", "-i", args.audio,
                    "-af", af, "-c:a", "pcm_s16le", seg_wav,
                ],
                check=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.STDOUT,
            )

        with open(concat_txt, "w", encoding="utf-8") as fh:
            for sp in seg_paths:
                safe_p = sp.replace("\\", "/")
                fh.write(f"file '{safe_p}'\n")

        subprocess.run(
            [
                ffmpeg_exe, "-y", "-f", "concat", "-safe", "0", "-i", concat_txt,
                "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
                "-c:a", "aac", "-b:a", "192k", cleaned_audio,
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.STDOUT,
        )
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)

    remapped = remap_cues(cues, kept)
    with open(cleaned_srt, "w", encoding="utf-8") as fh:
        for idx, (s, e, t) in enumerate(remapped, start=1):
            fh.write(f"{idx}\n{fmt_srt_ts(s)} --> {fmt_srt_ts(e)}\n{t}\n\n")

    print(f"Đã xuất audio sạch: {cleaned_audio}")
    print(f"Đã xuất phụ đề khớp timeline mới: {cleaned_srt}")


if __name__ == "__main__":
    main()
