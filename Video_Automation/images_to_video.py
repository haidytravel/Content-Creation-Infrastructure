#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""صور + صوت = فيديو.

بياخد مجلد صور مرتبة بالأسماء، وملف صوت (اختياري)، ويطلع فيديو MP4
كل صورة فيه مشهد. لو فيه صوت، مدة كل صورة بتتحسب أوتوماتيك عشان
الفيديو يطلع بنفس طول الصوت.

الاستخدام:
    python Video_Automation/images_to_video.py --images images/ --out video.mp4
    python Video_Automation/images_to_video.py --images images/ --audio voice.mp3 --out video.mp4
    python Video_Automation/images_to_video.py --images images/ --seconds 3 --size 1920x1080 --out video.mp4

محتاج FFmpeg متثبت.
"""

import argparse
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile

IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tif", ".tiff"}


def require_ffmpeg() -> None:
    for tool in ("ffmpeg", "ffprobe"):
        if shutil.which(tool) is None:
            print(f"✘ {tool} مش متثبت. نزّل FFmpeg الأول.")
            print("  ويندوز: winget install Gyan.FFmpeg | لينكس: sudo apt install ffmpeg")
            sys.exit(1)


def media_duration(path: pathlib.Path) -> float:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "json", str(path)],
        capture_output=True, text=True,
    )
    try:
        return float(json.loads(out.stdout)["format"]["duration"])
    except Exception:
        return 0.0


def collect_images(folder: pathlib.Path) -> list[pathlib.Path]:
    return [p for p in sorted(folder.iterdir()) if p.suffix.lower() in IMAGE_EXTS]


def concat_escape(path: pathlib.Path) -> str:
    return str(path.resolve()).replace("'", "'\\''")


def parse_size(text: str) -> tuple[int, int]:
    try:
        w, h = text.lower().split("x")
        return int(w), int(h)
    except Exception:
        raise SystemExit("✘ المقاس لازم يكون بالشكل 1080x1920")


def main() -> int:
    parser = argparse.ArgumentParser(description="تجميع صور وصوت في فيديو")
    parser.add_argument("--images", required=True, help="مجلد الصور")
    parser.add_argument("--audio", help="ملف الصوت (اختياري)")
    parser.add_argument("--out", default="video.mp4", help="ملف الفيديو الناتج")
    parser.add_argument("--seconds", type=float, help="مدة كل صورة بالثواني (افتراضي: حسب طول الصوت)")
    parser.add_argument("--size", default="1080x1920", help="المقاس (افتراضي 1080x1920)")
    parser.add_argument("--fps", type=int, default=30, help="عدد الإطارات في الثانية (افتراضي 30)")
    parser.add_argument("--srt", help="ملف ترجمة SRT تتحرق على الفيديو (اختياري)")
    parser.add_argument("--subtitle-font", help="اسم خط الترجمة (اختياري، مثال: Arial أو Cairo)")
    parser.add_argument("--crf", type=int, default=20, help="جودة الضغط: أقل = أوضح وأكبر (افتراضي 20)")
    args = parser.parse_args()

    require_ffmpeg()

    folder = pathlib.Path(args.images)
    if not folder.is_dir():
        print(f"✘ المجلد مش موجود: {folder}")
        return 1

    images = collect_images(folder)
    if not images:
        print(f"✘ مفيش صور في: {folder}")
        print("  الصيغ المدعومة: jpg, png, webp, bmp, tif")
        return 1

    w, h = parse_size(args.size)
    audio = pathlib.Path(args.audio) if args.audio else None
    if audio and not audio.exists():
        print(f"✘ ملف الصوت مش موجود: {audio}")
        return 1

    audio_len = media_duration(audio) if audio else 0.0
    if args.seconds:
        seconds = args.seconds
    elif audio_len > 0:
        seconds = max(audio_len / len(images), 0.5)
    else:
        seconds = 3.0

    print(f"… {len(images)} صورة × {seconds:.2f} ثانية = {seconds * len(images):.1f} ثانية")

    out = pathlib.Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory() as tmp:
        list_file = pathlib.Path(tmp) / "list.txt"
        lines = []
        for img in images:
            lines.append(f"file '{concat_escape(img)}'")
            lines.append(f"duration {seconds:.3f}")
        # آخر صورة بتتكرر من غير مدة عشان تفضل ظاهرة للآخر
        lines.append(f"file '{concat_escape(images[-1])}'")
        list_file.write_text("\n".join(lines) + "\n", encoding="utf-8")

        vf = (
            f"scale={w}:{h}:force_original_aspect_ratio=decrease,"
            f"pad={w}:{h}:(ow-iw)/2:(oh-ih)/2:color=black,setsar=1,fps={args.fps}"
        )
        if args.srt:
            srt = pathlib.Path(args.srt).resolve()
            if not srt.exists():
                print(f"✘ ملف الترجمة مش موجود: {srt}")
                return 1
            escaped = str(srt).replace("\\", "/").replace(":", "\\:").replace("'", "\\'")
            style = "FontSize=13,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=1,Shadow=0,Alignment=2,MarginV=14"
            if args.subtitle_font:
                style = f"FontName={args.subtitle_font}," + style
            vf += f",subtitles='{escaped}':force_style='{style}'"

        cmd = [
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "warning",
            "-f", "concat", "-safe", "0", "-i", str(list_file),
        ]
        if audio:
            cmd += ["-i", str(audio)]
        cmd += ["-vf", vf, "-c:v", "libx264", "-preset", "medium", "-crf", str(args.crf),
                "-pix_fmt", "yuv420p"]
        if audio:
            cmd += ["-c:a", "aac", "-b:a", "192k", "-shortest"]
        cmd += ["-movflags", "+faststart", str(out)]

        print("… جاري تجميع الفيديو")
        result = subprocess.run(cmd, capture_output=True, text=True)
        if result.returncode != 0:
            print("✘ FFmpeg فشل:")
            print(result.stderr[-1500:])
            return 1

    length = media_duration(out)
    size_mb = out.stat().st_size / (1024 * 1024)
    print(f"✅ اتكتب: {args.out}  ({length:.1f} ثانية، {size_mb:.1f} ميجا، {w}×{h})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
