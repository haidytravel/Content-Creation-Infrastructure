# Visuals — الصور والثمبنيل

| الملف | بيعمل إيه |
|---|---|
| `make_thumbnail.py` | بيعمل ثمبنيل مكتوب عليه بالعربي (يوتيوب أو ريلز) |

## ثمبنيل يوتيوب

```bash
python Visuals/make_thumbnail.py --title "شرم الشيخ" --subtitle "٥ أيام بـ ٤٠٠٠ جنيه" --out thumb.png
```

مقاس افتراضي ١٢٨٠×٧٢٠. لريلز/تيك توك:

```bash
python Visuals/make_thumbnail.py --title "شرم الشيخ" --out thumb_vertical.png --size 1080x1920
```

## مع صورة خلفية

```bash
python Visuals/make_thumbnail.py --title "شرم الشيخ" --bg photo.jpg --out thumb.png
```

الصورة بتتمدد وتتغطى، وبتتعمل blur خفيف، وبيتحط عليها طبقة غامقة عشان الكلام يبان.

## الخطوط

القالب بيدوّر لوحده على خط عربي في الجهاز. لو عايز خط معين:

```bash
python Visuals/make_thumbnail.py --title "عنوان" --font "C:\Windows\Fonts\arial.ttf" --out thumb.png
```

خطوط عربية مجانية: [Cairo](https://fonts.google.com/specimen/Cairo) و [Tajawal](https://fonts.google.com/specimen/Tajawal) و [Amiri](https://fonts.google.com/specimen/Amiri) — كلها مجانية ومفتوحة المصدر.

## مثال

![مثال](../../docs/examples/thumbnail-example.jpg)

## ملاحظة

القالب بيرسم العربي صح لو Pillow عندها **libraqm** (بتيجي مع نسخة pip الحديثة على ويندوز).
لو الحروف طلعت متقطعة، شغّل: `pip install --upgrade pillow arabic-reshaper python-bidi`
