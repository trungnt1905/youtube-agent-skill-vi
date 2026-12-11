#!/usr/bin/env python3
"""render_video.py - Ghép audio sạch + ảnh minh họa + nhân vật 2D + nhạc nền thành video .mp4 bằng FFmpeg.

    python tools/render_video.py storyboard.json -o output.mp4
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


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
    return candidate if os.path.exists(candidate) else (shutil.which("ffprobe") or "ffprobe")


def media_duration(ffprobe_exe: str, path: str) -> float:
    out = subprocess.check_output(
        [ffprobe_exe, "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", path],
        text=True,
    ).strip()
    return float(out)


def escape_drawtext(text: str) -> str:
    return text.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'").replace("%", "\\%")


def build_scene_filter(scene, w: int, h: int, fps: int, dur: float, avatar_cfg, has_avatar: bool) -> str:
    n_frames = max(1, int(round(dur * fps)))
    fit = scene.get("fit", "cover")
    motion = scene.get("motion", "zoom_in")

    if fit == "contain_blur":
        bg_chain = (
            f"[0:v]split=2[bg_raw][fg_raw];"
            f"[bg_raw]scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},boxblur=25:5,eq=brightness=-0.12[bg];"
            f"[fg_raw]scale={w}:{h}:force_original_aspect_ratio=decrease[fg];"
            f"[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1"
        )
    else:
        bg_chain = f"[0:v]scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},setsar=1"

    # Upscale before zoompan to prevent micro-jitter
    if motion == "zoom_in":
        motion_expr = f"scale=3840:-2,zoompan=z='min(zoom+0.0007,1.12)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n_frames}:s={w}x{h}:fps={fps}"
    elif motion == "zoom_out":
        motion_expr = f"scale=3840:-2,zoompan=z='if(lte(zoom,1.0),1.12,max(1.0,zoom-0.0007))':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n_frames}:s={w}x{h}:fps={fps}"
    elif motion == "pan_left":
        motion_expr = f"scale=3840:-2,zoompan=z='1.10':x='(iw-iw/zoom)*(1-on/{n_frames})':y='ih/2-(ih/zoom/2)':d={n_frames}:s={w}x{h}:fps={fps}"
    elif motion == "pan_right":
        motion_expr = f"scale=3840:-2,zoompan=z='1.10':x='(iw-iw/zoom)*(on/{n_frames})':y='ih/2-(ih/zoom/2)':d={n_frames}:s={w}x{h}:fps={fps}"
    else:
        motion_expr = f"fps={fps}"

    chain = f"{bg_chain},{motion_expr},format=yuv420p[base]"

    cur_label = "[base]"
    if has_avatar and avatar_cfg:
        scale_h = int(avatar_cfg.get("scale_height", 340))
        pos = avatar_cfg.get("position", "bottom-right")
        mx = int(avatar_cfg.get("margin_x", 36))
        my = int(avatar_cfg.get("margin_y", 20))
        x_expr = f"W-w-{mx}" if pos == "bottom-right" else f"{mx}"
        # Subtle breathing/talking bounce
        y_expr = f"H-h-{my}+4*sin(t*5)"
        chain += f";[1:v]scale=-1:{scale_h},format=rgba[av];{cur_label}[av]overlay=x={x_expr}:y='{y_expr}':shortest=1[with_av]"
        cur_label = "[with_av]"

    caption = (scene.get("caption") or "").strip()
    if caption:
        font_path = "C\\:/Windows/Fonts/arialbd.ttf"
        cap_esc = escape_drawtext(caption)
        chain += (
            f";{cur_label}drawbox=x=60:y=40:w={w-120}:h=72:color=black@0.58:t=fill,"
            f"drawtext=fontfile='{font_path}':text='{cap_esc}':fontcolor=white:fontsize=36:"
            f"x=(w-text_w)/2:y=58[with_cap]"
        )
        cur_label = "[with_cap]"

    fade_d = min(0.2, dur / 4)
    chain += f";{cur_label}fade=t=in:st=0:d={fade_d:.3f},fade=t=out:st={max(0.0, dur - fade_d):.3f}:d={fade_d:.3f}[vout]"
    return chain


def main() -> None:
    parser = argparse.ArgumentParser(description="Render video .mp4 từ storyboard.json bằng FFmpeg.")
    parser.add_argument("storyboard", help="Đường dẫn file storyboard.json")
    parser.add_argument("-o", "--output", default="output.mp4", help="File video đầu ra (.mp4)")
    args = parser.parse_args()

    with open(args.storyboard, encoding="utf-8") as fh:
        sb = json.load(fh)

    base_dir = os.path.dirname(os.path.abspath(args.storyboard))
    def resolve(p):
        return p if os.path.isabs(p) else os.path.normpath(os.path.join(base_dir, p))

    ffmpeg_exe = find_ffmpeg()
    ffprobe_exe = find_ffprobe(ffmpeg_exe)

    audio_path = resolve(sb["audio"])
    total_audio_dur = media_duration(ffprobe_exe, audio_path)
    w = int(sb.get("width", 1920))
    h = int(sb.get("height", 1080))
    fps = int(sb.get("fps", 30))
    avatar_cfg = sb.get("avatar") or {}
    avatar_states = avatar_cfg.get("states") or {}
    scenes = sb.get("scenes") or []
    if not scenes:
        raise ValueError("storyboard.json chưa có danh sách scenes.")

    # Ensure last scene covers the end of audio cleanly
    if scenes[-1]["end"] < total_audio_dur:
        scenes[-1]["end"] = round(total_audio_dur, 3)

    tmp_dir = tempfile.mkdtemp(prefix="yt_render_")
    seg_files = []
    try:
        for idx, sc in enumerate(scenes):
            dur = max(0.2, float(sc["end"]) - float(sc["start"]))
            img_path = resolve(sc["image"])
            av_key = sc.get("avatar_state")
            av_path = resolve(avatar_states[av_key]) if (av_key and av_key in avatar_states) else None
            has_av = bool(av_path and os.path.exists(av_path))

            seg_path = os.path.join(tmp_dir, f"seg_{idx:04d}.mp4")
            seg_files.append(seg_path)
            flt = build_scene_filter(sc, w, h, fps, dur, avatar_cfg, has_av)

            cmd = [ffmpeg_exe, "-y", "-loop", "1", "-t", f"{dur:.3f}", "-i", img_path]
            if has_av:
                cmd += ["-loop", "1", "-t", f"{dur:.3f}", "-i", av_path]
            cmd += [
                "-filter_complex", flt,
                "-map", "[vout]",
                "-t", f"{dur:.3f}",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-an",
                seg_path,
            ]
            print(f"[{idx+1}/{len(scenes)}] Đang render cảnh {sc['start']:.1f}s -> {sc['end']:.1f}s ({os.path.basename(img_path)})...")
            subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT)

        concat_txt = os.path.join(tmp_dir, "concat.txt")
        with open(concat_txt, "w", encoding="utf-8") as fh:
            for sf in seg_files:
                safe_p = sf.replace("\\", "/")
                fh.write(f"file '{safe_p}'\n")

        out_path = os.path.abspath(args.output)
        os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)

        bgm_path = resolve(sb["bgm"]) if sb.get("bgm") else None
        has_bgm = bool(bgm_path and os.path.exists(bgm_path))
        bgm_vol = float(sb.get("bgm_volume", 0.08))

        srt_path = resolve(sb["subtitle_srt"]) if (sb.get("burn_subtitles") and sb.get("subtitle_srt")) else None

        final_cmd = [ffmpeg_exe, "-y", "-f", "concat", "-safe", "0", "-i", concat_txt, "-i", audio_path]
        if has_bgm:
            final_cmd += ["-stream_loop", "-1", "-i", bgm_path]

        vf = None
        if srt_path and os.path.exists(srt_path):
            srt_esc = srt_path.replace("\\", "/").replace(":", "\\:")
            vf = f"subtitles='{srt_esc}':force_style='FontName=Arial,FontSize=20,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,Outline=2,MarginV=35'"

        if has_bgm:
            fade_out_st = max(0.0, total_audio_dur - 2.0)
            audio_flt = f"[2:a]volume={bgm_vol:.3f},afade=t=out:st={fade_out_st:.3f}:d=2.0[bgm];[1:a][bgm]amix=inputs=2:duration=first:dropout_transition=2[aout]"
            final_cmd += ["-filter_complex", audio_flt, "-map", "0:v", "-map", "[aout]"]
        else:
            final_cmd += ["-map", "0:v", "-map", "1:a"]

        if vf:
            final_cmd += ["-vf", vf, "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p"]
        else:
            final_cmd += ["-c:v", "copy"]

        final_cmd += ["-c:a", "aac", "-b:a", "192k", "-shortest", out_path]
        print("Đang ghép hoàn thiện video cuối cùng...")
        subprocess.run(final_cmd, check=True)
        print(f"Hoàn tất! Video đã xuất tại: {out_path}")
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


if __name__ == "__main__":
    main()
