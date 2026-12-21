# Video_Automation — تجميع الفيديو

| الملف | بيعمل إيه |
|---|---|
| `images_to_video.py` | بيحوّل مجلد صور + ملف صوت لفيديو واحد |
| `burn_subtitles.sh` | بيثبّت الترجمة (SRT) جوه صورة الفيديو بخط عربي |
| `batch_convert.sh` | بيحوّل كل الفيديوهات في مجلد لـ MP4 قياسي مرة واحدة |

## صور + صوت = فيديو

```bash
python Video_Automation/images_to_video.py \
  --images projects/اسم-المشروع/03_visuals/images \
  --audio  projects/اسم-المشروع/02_audio/voice/voice.mp3 \
  --out    projects/اسم-المشروع/04_video/output/final.mp4
```

- المقاس الافتراضي **1080×1920** (ريلز/تيك توك). ليوتيوب: `--size 1920x1080`.
- لو مفيش `--seconds`، مدة كل صورة بتتحسب أوتوماتيك عشان الفيديو يطلع بنفس طول الصوت.
- عايز كل صورة تقعد مدة ثابتة؟ `--seconds 3`
- عايز تحرق الترجمة في نفس الخطوة؟ `--srt script.srt`

## حرق الترجمة على فيديو موجود

```bash
bash Video_Automation/burn_subtitles.sh final.mp4 script.srt final_subtitled.mp4
```

بيستخدم خط النظام العربي الافتراضي، وحجم نسبي (حوالي ٤.٥٪ من ارتفاع الفيديو) عشان يبان على أي مقاس، وحدود سودا عشان الكلام يبان على أي خلفية.

عايز خط معين؟

```bash
bash Video_Automation/burn_subtitles.sh final.mp4 script.srt out.mp4 "Cairo"
```

> **ملاحظة مهمة:** سيب اسم الخط فاضي لو مش متأكد. بعض الخطوط العربية (زي Noto Sans Arabic على لينكس) بتطلع مربعات مكان حرف "لا" لما تتحط بالاسم في FFmpeg. لو حصل ده، شيل اسم الخط أو جرّب خط تاني.

## تحويل دفعة فيديوهات

```bash
bash Video_Automation/batch_convert.sh ./raw ./ready
```

بيحوّل كل `mp4/mov/mkv/avi/webm` في مجلد `raw` لـ MP4 (H.264 + AAC) بمقاس أقصى 1080، جاهز للرفع على أي منصة.
