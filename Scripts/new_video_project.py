#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""تجهيز مشروع فيديو جديد.

بياخد اسم الفيديو، وبيعمل مجلد جوه projects/ فيه كل الدرج:
    01_script            السكريبت
    02_audio/voice       التعليق الصوتي
    02_audio/music       الموسيقى
    03_visuals/images    الصور
    03_visuals/thumbnails الثمبنيل
    04_video/output      الفيديو النهائي
وملف project.json فيه بيانات المشروع.

الاستخدام:
    python Scripts/new_video_project.py "رحلة شرم الشيخ"
    python Scripts/new_video_project.py "تجربة" --root D:/work
"""

import argparse
import datetime
import json
import pathlib
import re
import sys

SUBFOLDERS = [
    "01_script",
    "02_audio/voice",
    "02_audio/music",
    "03_visuals/images",
    "03_visuals/thumbnails",
    "04_video/output",
]


def slugify(text: str) -> str:
    """ينضّف الاسم عشان يبقى اسم مجلد صالح."""
    text = text.strip()
    text = re.sub(r'[<>:"/\\|?*\x00-\x1f]+', "", text)
    text = re.sub(r"\s+", "-", text)
    text = text.strip(".-")
    return text[:60] or "video"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="إنشاء مشروع فيديو جديد بمجلداته الجاهزة",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="مثال:\n  python Scripts/new_video_project.py \"رحلة شرم الشيخ\"",
    )
    parser.add_argument("name", help="اسم المشروع (عربي أو إنجليزي)")
    parser.add_argument(
        "--root",
        default="projects",
        help="المجلد اللي هيتعمل جواه المشروع (افتراضي: projects)",
    )
    parser.add_argument(
        "--date",
        default=datetime.date.today().isoformat(),
        help="تاريخ المشروع بصيغة YYYY-MM-DD (افتراضي: النهارده)",
    )
    args = parser.parse_args()

    project_dir = pathlib.Path(args.root) / f"{args.date}-{slugify(args.name)}"

    if project_dir.exists():
        print(f"⚠️  المجلد موجود بالفعل: {project_dir}")
        print("    لو عايز تبدأ من جديد امسحه الأول، أو استخدم اسم تاني.")
        return 1

    for sub in SUBFOLDERS:
        (project_dir / sub).mkdir(parents=True, exist_ok=True)

    info = {
        "name": args.name,
        "created": datetime.datetime.now().isoformat(timespec="seconds"),
        "status": "new",
        "stages": {
            "script": "01_script",
            "voice": "02_audio/voice",
            "music": "02_audio/music",
            "images": "03_visuals/images",
            "thumbnails": "03_visuals/thumbnails",
            "output": "04_video/output",
        },
    }
    (project_dir / "project.json").write_text(
        json.dumps(info, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    print(f"✅ اتجهز المشروع: {project_dir}")
    print("")
    print("الخطوات الجاية:")
    print(f"  1) اكتب السكريبت في:      {project_dir / '01_script' / 'script.txt'}")
    print(f"  2) حوّل السكريبت لصوت:    python Audio/tts_edge.py --file {project_dir / '01_script' / 'script.txt'} --out {project_dir / '02_audio' / 'voice' / 'voice.mp3'}")
    print(f"  3) ظبط الصوت:             bash Audio/normalize_audio.sh {project_dir / '02_audio' / 'voice' / 'voice.mp3'}")
    print(f"  4) حط الصور في:           {project_dir / '03_visuals' / 'images'}")
    print(f"  5) اعمل الثمبنيل:         python Visuals/make_thumbnail.py --title \"{args.name}\" --out {project_dir / '03_visuals' / 'thumbnails' / 'thumb.png'}")
    print(f"  6) جمّع الفيديو:          python Video_Automation/images_to_video.py --images {project_dir / '03_visuals' / 'images'} --audio {project_dir / '02_audio' / 'voice' / 'voice.mp3'} --out {project_dir / '04_video' / 'output' / 'final.mp4'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
