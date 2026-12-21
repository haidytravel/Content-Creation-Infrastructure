#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""فحص الأدوات المتاحة على الجهاز.

بيشوف كل أداة مهمة موجودة ولا لأ، وبيقولك إزاي تنزّل الناقص.
شغّله الأول قبل أي حاجة تانية:

    python Scripts/check_tools.py
"""

import importlib.util
import platform
import shutil
import subprocess
import sys

# (اسم الأمر, اسم الأداة, مهم ولا اختياري, طريقة التنزيل)
TOOLS = [
    ("ffmpeg", "FFmpeg", True, "ويندوز: winget install Gyan.FFmpeg | لينكس: sudo apt install ffmpeg | ماك: brew install ffmpeg"),
    ("ffprobe", "FFprobe", True, "بييجي مع FFmpeg"),
    ("git", "Git", False, "https://git-scm.com/downloads"),
]

PY_PACKAGES = [
    ("PIL", "Pillow", "pip install pillow"),
    ("edge_tts", "edge-tts", "pip install edge-tts"),
]

OPTIONAL_BINARIES = [
    ("piper", "Piper (صوت من غير إنترنت)", "https://github.com/rhasspy/piper/releases"),
    ("whisper", "Whisper (كلام ← نص)", "pip install -U openai-whisper"),
    ("ollama", "Ollama (موديل ذكاء اصطناعي محلي)", "https://ollama.com/download"),
]


def has_binary(name: str) -> bool:
    return shutil.which(name) is not None


def binary_version(name: str) -> str:
    try:
        out = subprocess.run(
            [name, "-version"] if name.startswith("ff") else [name, "--version"],
            capture_output=True,
            text=True,
            timeout=10,
        )
        first = (out.stdout or out.stderr).splitlines()[0]
        return first.strip()[:70]
    except Exception:
        return ""


def has_package(module: str) -> bool:
    return importlib.util.find_spec(module) is not None


def main() -> int:
    print("=" * 60)
    print("فحص الأدوات")
    print(f"النظام: {platform.system()} {platform.release()} | Python {sys.version.split()[0]}")
    print("=" * 60)

    missing_required = 0

    print("\n[الأدوات الأساسية]")
    for cmd, label, required, hint in TOOLS:
        ok = has_binary(cmd)
        mark = "✔" if ok else "✘"
        print(f"  {mark} {label:<22}", end="")
        if ok:
            print(binary_version(cmd))
        else:
            print("ناقص")
            print(f"      التنزيل: {hint}")
            if required:
                missing_required += 1

    print("\n[مكتبات بايثون]")
    for module, label, hint in PY_PACKAGES:
        ok = has_package(module)
        mark = "✔" if ok else "✘"
        print(f"  {mark} {label:<22}", "موجودة" if ok else f"ناقصة — {hint}")

    print("\n[أدوات اختيارية]")
    for cmd, label, hint in OPTIONAL_BINARIES:
        ok = has_binary(cmd)
        mark = "✔" if ok else "○"
        print(f"  {mark} {label:<40}", "موجودة" if ok else f"اختيارية — {hint}")

    print("\n" + "=" * 60)
    if missing_required:
        print(f"⚠️  ناقص {missing_required} أداة أساسية. نزّلها الأول وبعدين شغّل الفحص تاني.")
        return 1

    print("✅ كل الأدوات الأساسية موجودة. تقدر تبدأ.")
    print("   أول خطوة: python Scripts/new_video_project.py \"اسم الفيديو\"")
    return 0


if __name__ == "__main__":
    sys.exit(main())
