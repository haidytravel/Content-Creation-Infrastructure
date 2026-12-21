#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""تحويل نص عادي لملف ترجمة .srt

بياخد ملف نص (سكريبت الفيديو)، ويقسّمه لسطور قصيرة، ويطلع ملف .srt
بتوقيت تقديري على أساس سرعة الكلام.

الاستخدام:
    python Scripts/make_srt_from_text.py script.txt
    python Scripts/make_srt_from_text.py script.txt --out script.srt --wpm 130 --max-chars 42

ملاحظة: التوقيت تقديري. لو هتحرق الترجمة على فيديو فيه تعليق صوتي،
الأفضل تظبط التوقيت في برنامج مونتاج أو تستخدم Whisper على الصوت نفسه.
"""

import argparse
import pathlib
import re
import sys

SENTENCE_END = re.compile(r"(?<=[.!?؟…])\s+")


def split_lines(text: str, max_chars: int) -> list[str]:
    """يقسّم النص لسطور قصيرة مناسبة للترجمة."""
    text = re.sub(r"\r\n?", "\n", text).strip()
    blocks = [b.strip() for b in re.split(r"\n\s*\n", text) if b.strip()]
    if not blocks:
        blocks = [text]

    lines: list[str] = []
    for block in blocks:
        for sentence in SENTENCE_END.split(block):
            sentence = " ".join(sentence.split())
            if not sentence:
                continue
            if len(sentence) <= max_chars:
                lines.append(sentence)
                continue
            # جملة طويلة: نقسمها على الفواصل أو المسافات
            words, current = sentence.split(" "), ""
            for word in words:
                candidate = f"{current} {word}".strip()
                if len(candidate) <= max_chars:
                    current = candidate
                else:
                    if current:
                        lines.append(current)
                    current = word
            if current:
                lines.append(current)
    return lines


def to_timestamp(seconds: float) -> str:
    if seconds < 0:
        seconds = 0
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def build_srt(lines: list[str], wpm: int, min_seconds: float, gap: float) -> str:
    chars_per_second = max(wpm * 5.5 / 60.0, 1.0)
    out, t = [], 0.0
    for i, line in enumerate(lines, start=1):
        duration = max(len(line) / chars_per_second, min_seconds)
        out.append(str(i))
        out.append(f"{to_timestamp(t)} --> {to_timestamp(t + duration)}")
        out.append(line)
        out.append("")
        t += duration + gap
    return "\n".join(out)


def main() -> int:
    parser = argparse.ArgumentParser(description="تحويل نص لملف ترجمة SRT")
    parser.add_argument("text_file", help="ملف النص اللي هيتحوّل")
    parser.add_argument("--out", help="ملف الناتج (افتراضي: نفس الاسم بـ .srt)")
    parser.add_argument("--wpm", type=int, default=140, help="سرعة الكلام بالكلمة في الدقيقة (افتراضي 140)")
    parser.add_argument("--max-chars", type=int, default=42, help="أقصى طول للسطر الواحد (افتراضي 42)")
    parser.add_argument("--min-seconds", type=float, default=1.2, help="أقل مدة للسطر بالثواني (افتراضي 1.2)")
    parser.add_argument("--gap", type=float, default=0.08, help="فاصل صغير بين السطور (افتراضي 0.08)")
    args = parser.parse_args()

    src = pathlib.Path(args.text_file)
    if not src.exists():
        print(f"✘ الملف مش موجود: {src}")
        return 1

    text = src.read_text(encoding="utf-8", errors="replace")
    lines = split_lines(text, args.max_chars)
    if not lines:
        print("✘ النص فاضي.")
        return 1

    srt = build_srt(lines, args.wpm, args.min_seconds, args.gap)
    out = pathlib.Path(args.out) if args.out else src.with_suffix(".srt")
    out.write_text(srt, encoding="utf-8")

    total = len(lines)
    print(f"✅ اتكتب: {out}")
    print(f"   عدد السطور: {total}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
