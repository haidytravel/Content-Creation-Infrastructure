#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""نص ← صوت عربي مجاني باستخدام edge-tts

edge-tts بيستخدم أصوات مايكروسوفت المجانية (نفس أصوات قارئ Edge)،
من غير أي مفتاح ومن غير اشتراك. محتاج إنترنت وقت التحويل.

التنصيب مرة واحدة:
    pip install edge-tts

الاستخدام:
    python Audio/tts_edge.py --text "أهلاً بيكم" --out voice.mp3
    python Audio/tts_edge.py --file script.txt --out voice.mp3 --voice ar-EG-ShakirNeural
    python Audio/tts_edge.py --list

الأصوات المصرية: ar-EG-SalmaNeural (بنت) و ar-EG-ShakirNeural (ولد).
"""

import argparse
import asyncio
import pathlib
import sys


def load_edge_tts():
    try:
        import edge_tts  # noqa: F401
        return edge_tts
    except ImportError:
        print("✘ مكتبة edge-tts مش متثبتة.")
        print("  شغّل الأمر ده مرة واحدة:  pip install edge-tts")
        print("  ولو مش عايز إنترنت، استخدم Piper بدلها: https://github.com/rhasspy/piper")
        sys.exit(1)


async def list_voices(edge_tts) -> None:
    voices = await edge_tts.list_voices()
    for v in sorted(voices, key=lambda x: x["ShortName"]):
        if v["Locale"].startswith("ar"):
            print(f'{v["ShortName"]:<28} {v["Gender"]:<7} {v["Locale"]}')


async def synth(edge_tts, text: str, voice: str, rate: str, pitch: str, out: pathlib.Path) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    communicate = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch)
    await communicate.save(str(out))


def main() -> int:
    parser = argparse.ArgumentParser(description="تحويل نص لعربي لصوت مجاني")
    parser.add_argument("--text", help="النص المطلوب تحويله")
    parser.add_argument("--file", help="ملف نصي فيه الكلام (بدل --text)")
    parser.add_argument("--out", default="voice.mp3", help="ملف الصوت الناتج (افتراضي: voice.mp3)")
    parser.add_argument("--voice", default="ar-EG-SalmaNeural", help="اسم الصوت (افتراضي: ar-EG-SalmaNeural)")
    parser.add_argument("--rate", default="+0%", help="سرعة الكلام، مثال: -10%% أو +15%%")
    parser.add_argument("--pitch", default="+0Hz", help="درجة الصوت، مثال: -2Hz أو +3Hz")
    parser.add_argument("--list", action="store_true", help="اعرض كل الأصوات العربية واخرج")
    args = parser.parse_args()

    edge_tts = load_edge_tts()

    if args.list:
        asyncio.run(list_voices(edge_tts))
        return 0

    if args.file:
        src = pathlib.Path(args.file)
        if not src.exists():
            print(f"✘ الملف مش موجود: {src}")
            return 1
        text = src.read_text(encoding="utf-8", errors="replace").strip()
    elif args.text:
        text = args.text.strip()
    else:
        print("✘ لازم تحدد النص: --text \"...\" أو --file script.txt")
        return 1

    if not text:
        print("✘ النص فاضي.")
        return 1

    out = pathlib.Path(args.out)
    print(f"… جاري التحويل بصوت {args.voice}")
    try:
        asyncio.run(synth(edge_tts, text, args.voice, args.rate, args.pitch, out))
    except Exception as exc:  # الخدمة ممكن تفشل لو مفيش إنترنت أو مايكروسوفت غيّرت حاجة
        print(f"✘ فشل التحويل: {exc}")
        print("  اتأكد من الإنترنت، أو جرّب Piper بدل edge-tts.")
        return 1

    size_kb = out.stat().st_size / 1024
    print(f"✅ اتكتب: {out}  ({size_kb:.0f} KB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
