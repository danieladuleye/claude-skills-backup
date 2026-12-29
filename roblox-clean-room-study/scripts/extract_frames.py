#!/usr/bin/env python3
"""1-FPS Frame-by-Frame Capture & UI Study Tool for Clean-Room Reference Analysis.

Modes:
  1) video : Extract 1-fps (or custom fps) frames & timestamped 3x3 contact sheets from a local video OR yt-dlp URL.
  2) live  : Capture the live Windows screen at 1 fps while playing a reference game, then build contact sheets.
  3) crop  : Pull a single full-resolution frame (with optional crop + 2x upscale) to read tiny UI text/prices.

Examples:
  py -3 scripts/extract_frames.py video "https://youtube.com/watch?v=..." --fps 1 --start 0 --duration 120 --out ./study_vid
  py -3 scripts/extract_frames.py video ./my_playthrough.mp4 --fps 1 --out ./study_local
  py -3 scripts/extract_frames.py live --seconds 60 --fps 1 --out ./study_live
  py -3 scripts/extract_frames.py crop ./my_playthrough.mp4 --time 42.5 --out ./shop_ui.png
"""
import argparse
import math
import pathlib
import shutil
import subprocess
import sys
import time

from PIL import Image, ImageDraw, ImageFont


def find_exe(name: str) -> str:
    hit = shutil.which(name)
    if hit:
        return hit
    raise RuntimeError(f"Required executable not found on PATH: {name}")


def build_contact_sheets(frame_paths: list[pathlib.Path], out_dir: pathlib.Path, cols: int = 3, rows: int = 3, thumb_w: int = 640):
    if not frame_paths:
        return []
    per_sheet = cols * rows
    sheets = []
    # Measure aspect ratio from first frame
    with Image.open(frame_paths[0]) as sample:
        sw, sh = sample.size
    thumb_h = max(120, int(round(thumb_w * (sh / max(1, sw)))))

    try:
        font = ImageFont.truetype("arialbd.ttf", 22)
    except Exception:
        font = ImageFont.load_default()

    total_sheets = math.ceil(len(frame_paths) / per_sheet)
    for s_idx in range(total_sheets):
        chunk = frame_paths[s_idx * per_sheet : (s_idx + 1) * per_sheet]
        canvas = Image.new("RGB", (cols * thumb_w, rows * thumb_h), (12, 14, 18))
        draw = ImageDraw.Draw(canvas)
        for i, fp in enumerate(chunk):
            r = i // cols
            c = i % cols
            with Image.open(fp) as im:
                resized = im.convert("RGB").resize((thumb_w, thumb_h), Image.Resampling.LANCZOS)
            ox, oy = c * thumb_w, r * thumb_h
            canvas.paste(resized, (ox, oy))
            label = fp.stem
            draw.rectangle([ox + 6, oy + 6, ox + 175, oy + 36], fill=(0, 0, 0))
            draw.text((ox + 12, oy + 9), label, fill=(255, 224, 92), font=font)
        sheet_path = out_dir / f"sheet_{s_idx + 1:02d}.jpg"
        canvas.save(sheet_path, quality=88)
        sheets.append(sheet_path)
    return sheets


def cmd_video(args):
    ffmpeg = find_exe("ffmpeg")
    out_dir = pathlib.Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    frames_dir = out_dir / "frames"
    frames_dir.mkdir(exist_ok=True)

    src = args.source
    video_path = pathlib.Path(src)
    if src.startswith("http://") or src.startswith("https://"):
        ytdlp = find_exe("yt-dlp")
        dl_template = str(out_dir / "source_video.%(ext)s")
        cmd = [ytdlp, "-f", "bv*[height<=720][ext=mp4]+ba[ext=m4a]/b[height<=720]/b", "--merge-output-format", "mp4", "-o", dl_template, src]
        subprocess.run(cmd, check=True)
        matches = list(out_dir.glob("source_video.*"))
        if not matches:
            raise RuntimeError("yt-dlp finished but no source_video file was created")
        video_path = matches[0]
    elif not video_path.exists():
        raise FileNotFoundError(f"Video file not found: {video_path}")

    ff_cmd = [ffmpeg, "-y", "-hide_banner", "-loglevel", "error"]
    if args.start > 0:
        ff_cmd += ["-ss", str(args.start)]
    ff_cmd += ["-i", str(video_path)]
    if args.duration > 0:
        ff_cmd += ["-t", str(args.duration)]
    ff_cmd += ["-vf", f"fps={args.fps}", str(frames_dir / "t_%04d.png")]
    subprocess.run(ff_cmd, check=True)

    raw_frames = sorted(frames_dir.glob("t_*.png"))
    # Rename frames with actual timestamp seconds for unmistakable reference
    renamed = []
    step_sec = 1.0 / max(1e-6, float(args.fps))
    for idx, fp in enumerate(raw_frames):
        sec = args.start + idx * step_sec
        new_name = frames_dir / f"{int(sec // 60):02d}m{sec % 60:05.2f}s.png"
        if new_name.exists():
            new_name.unlink()
        fp.rename(new_name)
        renamed.append(new_name)

    sheets = build_contact_sheets(renamed, out_dir)
    print(f"VIDEO_OK frames={len(renamed)} sheets={len(sheets)} out={out_dir}")


def cmd_live(args):
    from PIL import ImageGrab

    out_dir = pathlib.Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    frames_dir = out_dir / "frames"
    frames_dir.mkdir(exist_ok=True)

    interval = 1.0 / max(0.1, float(args.fps))
    total = max(1, int(round(args.seconds * args.fps)))
    captured = []
    t0 = time.monotonic()
    for i in range(total):
        target_t = t0 + i * interval
        wait = target_t - time.monotonic()
        if wait > 0:
            time.sleep(wait)
        elapsed = time.monotonic() - t0
        img = ImageGrab.grab()
        fp = frames_dir / f"{int(elapsed // 60):02d}m{elapsed % 60:05.2f}s.png"
        img.save(fp)
        captured.append(fp)

    sheets = build_contact_sheets(captured, out_dir)
    print(f"LIVE_OK frames={len(captured)} sheets={len(sheets)} out={out_dir}")


def cmd_crop(args):
    ffmpeg = find_exe("ffmpeg")
    video_path = pathlib.Path(args.video)
    if not video_path.exists():
        raise FileNotFoundError(f"Video file not found: {video_path}")
    out_path = pathlib.Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    vf_parts = []
    if args.box:
        # Format: w:h:x:y (normalized or pixels, passed straight to ffmpeg crop)
        vf_parts.append(f"crop={args.box}")
    if args.scale > 1:
        vf_parts.append(f"scale={args.scale}*iw:-2")

    cmd = [ffmpeg, "-y", "-hide_banner", "-loglevel", "error", "-ss", str(args.time), "-i", str(video_path), "-frames:v", "1"]
    if vf_parts:
        cmd += ["-vf", ",".join(vf_parts)]
    cmd.append(str(out_path))
    subprocess.run(cmd, check=True)
    print(f"CROP_OK out={out_path}")


def main():
    ap = argparse.ArgumentParser(description="1-FPS capture & contact-sheet builder for Roblox clean-room reference studies.")
    sub = ap.add_subparsers(dest="mode", required=True)

    p_vid = sub.add_parser("video", help="Extract 1-fps frames + contact sheets from a local video or URL")
    p_vid.add_argument("source", help="Local video path or YouTube/TikTok/X URL")
    p_vid.add_argument("--fps", type=float, default=1.0, help="Frames per second (default: 1.0)")
    p_vid.add_argument("--start", type=float, default=0.0, help="Start offset seconds")
    p_vid.add_argument("--duration", type=float, default=180.0, help="Duration seconds (0 = full video)")
    p_vid.add_argument("--out", required=True, help="Output directory")
    p_vid.set_defaults(func=cmd_video)

    p_live = sub.add_parser("live", help="Capture live screen at 1 fps while playing a reference game")
    p_live.add_argument("--seconds", type=float, default=60.0, help="Capture duration in seconds")
    p_live.add_argument("--fps", type=float, default=1.0, help="Frames per second (default: 1.0)")
    p_live.add_argument("--out", required=True, help="Output directory")
    p_live.set_defaults(func=cmd_live)

    p_crop = sub.add_parser("crop", help="Extract a single full-resolution frame/crop from a video")
    p_crop.add_argument("video", help="Local video path")
    p_crop.add_argument("--time", type=float, required=True, help="Timestamp in seconds")
    p_crop.add_argument("--box", default="", help="Optional ffmpeg crop box w:h:x:y")
    p_crop.add_argument("--scale", type=int, default=1, help="Optional integer upscale factor (e.g. 2)")
    p_crop.add_argument("--out", required=True, help="Output PNG path")
    p_crop.set_defaults(func=cmd_crop)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
