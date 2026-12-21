# Scripts — قوالب السكريبت وتجهيز المشروع

| الملف | بيعمل إيه |
|---|---|
| `new_video_project.py` | بيعمل مجلد مشروع جديد بكل الدرج اللي هتحتاجه |
| `check_tools.py` | بيتأكد إن Python و FFmpeg وكل الأدوات الاختيارية متثبتة |
| `make_srt_from_text.py` | بيحوّل نص عادي لملف ترجمة `.srt` بتوقيت تقديري |

## أمثلة

```bash
python Scripts/new_video_project.py "فيديو عن الإسكندرية"
python Scripts/check_tools.py
python Scripts/make_srt_from_text.py path/to/script.txt --out path/to/script.srt
```

كل ملف جواه شرح في أول ١٠ سطور، وكل الأوامر بتشتغل بـ `--help`:

```bash
python Scripts/new_video_project.py --help
```
