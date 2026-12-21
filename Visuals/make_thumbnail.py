#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""عمل ثمبنيل مكتوب عليه بالعربي.

بيشتغل بـ Pillow بس (مجانية ومفتوحة المصدر). بيعمل خلفية متدرجة أو
بيستخدم صورة عندك، وبيكتب العنوان بخط عربي كبير في النص.

الاستخدام:
    python Visuals/make_thumbnail.py --title "شرم الشيخ" --subtitle "٥ أيام" --out thumb.png
    python Visuals/make_thumbnail.py --title "عنوان" --bg photo.jpg --out thumb.png
    python Visuals/make_thumbnail.py --title "عنوان" --size 1080x1920 --out thumb.png

محتاج:  pip install pillow
"""

import argparse
import pathlib
import sys

try:
    from PIL import Image, ImageDraw, ImageFilter, ImageFont
except ImportError:
    print("✘ مكتبة Pillow مش متثبتة. شغّل:  pip install pillow")
    sys.exit(1)


FONT_CANDIDATES = [
    # ويندوز
    r"C:\Windows\Fonts\arialbd.ttf",
    r"C:\Windows\Fonts\arial.ttf",
    r"C:\Windows\Fonts\tahomabd.ttf",
    # لينكس
    "/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf",
    "/usr/share/fonts/truetype/noto/NotoSansArabic-Regular.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    # ماك
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "/Library/Fonts/Arial.ttf",
]


def find_font(explicit: str | None) -> str:
    if explicit:
        if pathlib.Path(explicit).exists():
            return explicit
        print(f"⚠️  الخط مش موجود: {explicit} — هدوّر على خط تاني.")
    for candidate in FONT_CANDIDATES:
        if pathlib.Path(candidate).exists():
            return candidate
    raise SystemExit(
        "✘ مفيش خط عربي موجود. نزّل خط Cairo من Google Fonts "
        "واستخدم --font مسار-الخط"
    )


def parse_size(text: str) -> tuple[int, int]:
    try:
        w, h = text.lower().split("x")
        return int(w), int(h)
    except Exception:
        raise SystemExit("✘ المقاس لازم يكون بالشكل 1280x720")


def gradient(size: tuple[int, int], top: tuple[int, int, int], bottom: tuple[int, int, int]) -> Image.Image:
    w, h = size
    img = Image.new("RGB", size)
    draw = ImageDraw.Draw(img)
    for y in range(h):
        ratio = y / max(h - 1, 1)
        color = tuple(int(top[i] + (bottom[i] - top[i]) * ratio) for i in range(3))
        draw.line([(0, y), (w, y)], fill=color)
    return img


def cover_resize(img: Image.Image, size: tuple[int, int]) -> Image.Image:
    w, h = size
    src_ratio = img.width / img.height
    dst_ratio = w / h
    if src_ratio > dst_ratio:
        new_h, new_w = h, int(h * src_ratio)
    else:
        new_w, new_h = w, int(w / src_ratio)
    img = img.resize((new_w, new_h), Image.LANCZOS)
    left = (new_w - w) // 2
    top = (new_h - h) // 2
    return img.crop((left, top, left + w, top + h))


def draw_rtl(draw: ImageDraw.ImageDraw, xy, text, font, fill, rtl: bool):
    if rtl:
        try:
            draw.text(xy, text, font=font, fill=fill, direction="rtl", language="ar")
            return
        except Exception:
            pass
    draw.text(xy, text, font=font, fill=fill)


def measure(draw: ImageDraw.ImageDraw, text: str, font, rtl: bool):
    if rtl:
        try:
            return draw.textbbox((0, 0), text, font=font, direction="rtl", language="ar")
        except Exception:
            pass
    return draw.textbbox((0, 0), text, font=font)


def wrap(draw, text: str, font, max_width: int, rtl: bool) -> list[str]:
    words = text.split()
    lines, current = [], ""
    for word in words:
        candidate = f"{current} {word}".strip()
        box = measure(draw, candidate, font, rtl)
        if box[2] - box[0] <= max_width or not current:
            current = candidate
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def fit_font(draw, text, font_path, start_size, max_width, max_lines, rtl):
    size = start_size
    while size > 18:
        font = ImageFont.truetype(font_path, size)
        lines = wrap(draw, text, font, max_width, rtl)
        widest = max(measure(draw, line, font, rtl)[2] for line in lines) if lines else 0
        if len(lines) <= max_lines and widest <= max_width:
            return font, lines
        size -= 4
    font = ImageFont.truetype(font_path, 18)
    return font, wrap(draw, text, font, max_width, rtl)


def hex_to_rgb(value: str) -> tuple[int, int, int]:
    value = value.lstrip("#")
    return tuple(int(value[i : i + 2], 16) for i in (0, 2, 4))  # type: ignore[return-value]


def main() -> int:
    parser = argparse.ArgumentParser(description="عمل ثمبنيل بالعربي")
    parser.add_argument("--title", required=True, help="العنوان الكبير")
    parser.add_argument("--subtitle", default="", help="سطر تحت العنوان (اختياري)")
    parser.add_argument("--out", default="thumb.png", help="ملف الصورة الناتج")
    parser.add_argument("--size", default="1280x720", help="المقاس، مثال 1280x720 أو 1080x1920")
    parser.add_argument("--bg", help="صورة خلفية (اختياري)")
    parser.add_argument("--font", help="مسار خط عربي (اختياري)")
    parser.add_argument("--color1", default="#0f2027", help="لون الخلفية الأول")
    parser.add_argument("--color2", default="#2c5364", help="لون الخلفية التاني")
    parser.add_argument("--accent", default="#ffd166", help="لون الخط الصغير والشرطة")
    parser.add_argument("--text-color", default="#ffffff", help="لون العنوان")
    parser.add_argument("--no-rtl", action="store_true", help="لو الكلام إنجليزي")
    args = parser.parse_args()

    size = parse_size(args.size)
    rtl = not args.no_rtl
    font_path = find_font(args.font)

    if args.bg:
        bg_path = pathlib.Path(args.bg)
        if not bg_path.exists():
            print(f"✘ الصورة مش موجودة: {bg_path}")
            return 1
        base = cover_resize(Image.open(bg_path).convert("RGB"), size).filter(
            ImageFilter.GaussianBlur(6)
        )
        overlay = Image.new("RGB", size, (0, 0, 0))
        img = Image.blend(base, overlay, 0.45)
    else:
        img = gradient(size, hex_to_rgb(args.color1), hex_to_rgb(args.color2))

    draw = ImageDraw.Draw(img)
    w, h = size
    margin = int(w * 0.08)
    max_width = w - margin * 2

    title_font, title_lines = fit_font(
        draw, args.title, font_path, int(min(w, h) * 0.16), max_width, 3, rtl
    )
    line_height = int(title_font.size * 1.25)
    title_height = line_height * len(title_lines)

    bar_w = int(w * 0.12)
    bar_h = max(6, int(h * 0.012))
    gap_title_bar = int(h * 0.04)
    gap_bar_sub = int(h * 0.04)

    sub_font = None
    sub_lines: list[str] = []
    sub_line_height = 0
    sub_height = 0
    if args.subtitle:
        sub_font, sub_lines = fit_font(
            draw, args.subtitle, font_path, int(min(w, h) * 0.07), max_width, 2, rtl
        )
        sub_line_height = int(sub_font.size * 1.45)
        sub_height = sub_line_height * len(sub_lines)

    # بنرسم الكلام على طبقة شفافة، وبعدين نوسّطها بالظبط على الصورة
    layer = Image.new("RGBA", size, (0, 0, 0, 0))
    ldraw = ImageDraw.Draw(layer)

    y = 0
    bottom = 0
    for line in title_lines:
        box = measure(ldraw, line, title_font, rtl)
        x = (w - (box[2] - box[0])) // 2 - box[0]
        draw_rtl(ldraw, (x, y), line, title_font, hex_to_rgb(args.text_color) + (255,), rtl)
        bottom = max(bottom, y + box[3])
        y += line_height

    y = bottom + gap_title_bar
    ldraw.rounded_rectangle(
        [(w - bar_w) // 2, y, (w + bar_w) // 2, y + bar_h],
        radius=bar_h // 2,
        fill=hex_to_rgb(args.accent) + (255,),
    )
    y += bar_h + gap_bar_sub

    if sub_font:
        for line in sub_lines:
            box = measure(ldraw, line, sub_font, rtl)
            x = (w - (box[2] - box[0])) // 2 - box[0]
            draw_rtl(ldraw, (x, y), line, sub_font, hex_to_rgb(args.accent) + (255,), rtl)
            y += sub_line_height

    bbox = layer.getbbox()
    if bbox:
        dx = (w - (bbox[2] - bbox[0])) // 2 - bbox[0]
        dy = (h - (bbox[3] - bbox[1])) // 2 - bbox[1]
        img.paste(layer, (dx, dy), layer)

    out = pathlib.Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, quality=95)
    print(f"✅ اتكتب: {out}  ({w}×{h})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
