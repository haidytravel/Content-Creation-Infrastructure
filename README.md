# البنية التحتية لصناعة المحتوى

مستودع فيه أدوات وقوالب مجانية بنستخدمها لعمل فيديو من أوله لآخره: السكريبت، الصوت، الصور والثمبنيل، وتجميع الفيديو.

كل اللي هنا **مجاني ومفتوح المصدر**. مفيش أداة مدفوعة، ومفيش أي مفتاح (API key) أو رقم سري مكتوب في أي ملف.

---

## إيه ده بالظبط؟

تخيل عندك ورشة مرتبة، كل حاجة ليها درج:

| المجلد | فيه إيه |
|---|---|
| `Scripts/` | قوالب بتكتب بيها السكريبت وبتجهز المشروع وبتطلع ملف الترجمة (SRT) |
| `Audio/` | تحويل النص لصوت مجاني، وظبط مستوى الصوت، وخلط التعليق مع موسيقى |
| `Visuals/` | عمل الثمبنيل والكروت المكتوب عليها بالعربي |
| `Video_Automation/` | تجميع الصور والصوت في فيديو واحد، وحرق الترجمة، وتحويل دفعة فيديوهات مرة واحدة |

كل قالب جواه شرح بالعربي في أول الملف، ومكتوب في آخر الـ README ده إذا كان متجرب ولا لأ.

---

## أول مرة على جيت هاب: ٤ خطوات

**١) نزّل المشروع على جهازك**

- افتح صفحة المستودع، دوس على الزرار الأخضر **Code** فوق على اليمين.
- اختار **Download ZIP**.
- فك الضغط في أي مكان على الجهاز، مثلاً `D:\Content-Creation-Infrastructure`.

**٢) نزّل الأدوات الأساسية (مرة واحدة بس)**

- **Python 3**: من `https://www.python.org/downloads/` — وقت التنصيب علّم على ✅ **Add Python to PATH**.
- **FFmpeg** (البرنامج اللي بيقص ويلزق الصوت والفيديو):
  - ويندوز: افتح PowerShell واكتب `winget install Gyan.FFmpeg` وبعدها اقفل النافذة وافتحها تاني.
  - لينكس: `sudo apt install ffmpeg`
  - ماك: `brew install ffmpeg`

**٣) اتأكد إن كل حاجة تمام**

افتح نافذة أوامر جوه مجلد المشروع واكتب:

```bash
python Scripts/check_tools.py
```

هيطلعلك جدول: كل أداة موجودة (✔) ولا ناقصة (✘) وإزاي تنزلها. لو FFmpeg ناقص، كل القوالب الباقية مش هتشتغل.

**٤) اعمل أول مشروع**

```bash
python Scripts/new_video_project.py "تجربة أول فيديو"
```

هيتعمل مجلد جديد جوه `projects/` فيه درج لكل مرحلة. حطّ السكريبت في `01_script`، والصوت في `02_audio`، وهكذا.

> **مش عارف تشغّل الأوامر منين؟** افتح مجلد المشروع، دوس على شريط العنوان فوق، اكتب `powershell` ودوس Enter. هتفتح نافذة أوامر جوه المجلد على طول.

---

## الأدوات المجانية اللي بنستخدمها

| الأداة | رخصة | بنستخدمها في إيه | مجانية؟ |
|---|---|---|---|
| [FFmpeg](https://ffmpeg.org/) | LGPL/GPL | قص ولزق الصوت والفيديو، تحويل الصيغ، حرق الترجمة | ✅ مجانية بالكامل |
| [Python](https://www.python.org/) | PSF | تشغيل كل القوالب | ✅ |
| [Pillow](https://python-pillow.org/) | MIT | رسم الثمبنيل والكروت بالعربي | ✅ |
| [edge-tts](https://github.com/rany2/edge-tts) | GPL-3.0 | تحويل النص لصوت عربي طبيعي (أصوات مايكروسوفت) | ✅ مجاني، محتاج إنترنت |
| [Piper](https://github.com/rhasspy/piper) | MIT | تحويل النص لصوت **من غير إنترنت** | ✅ |
| [Whisper](https://github.com/openai/whisper) | MIT | تحويل الكلام لترجمة مكتوبة (تلقائي) | ✅ يشتغل على جهازك |
| [Ollama](https://ollama.com/) | MIT | موديل ذكاء اصطناعي على جهازك لكتابة أفكار وسكريبتات | ✅ |
| [Kdenlive](https://kdenlive.org/) | GPL | مونتاج الفيديو بالماوس | ✅ |
| [Shotcut](https://shotcut.org/) | GPL | مونتاج بديل | ✅ |
| [Audacity](https://www.audacityteam.org/) | GPL | تنقية الصوت | ✅ |
| [GIMP](https://www.gimp.org/) | GPL | تعديل الصور | ✅ |
| [Inkscape](https://inkscape.org/) | GPL | رسم الشعارات والأشكال | ✅ |
| [OBS Studio](https://obsproject.com/) | GPL | تسجيل الشاشة والبث | ✅ |
| [HandBrake](https://handbrake.fr/) | GPL | ضغط الفيديوهات | ✅ |

كلها تنزيل مباشر من موقعها الرسمي، من غير كريدت كارد ومن غير اشتراك.

---

## القوالب الجاهزة

### `Scripts/new_video_project.py` — تجهيز مشروع جديد

```bash
python Scripts/new_video_project.py "رحلة شرم الشيخ"
```

بيعمل مجلد باسم `projects/2026-12-21-رحلة-شرم-الشيخ/` جواه:

```
01_script/            السكريبت والملاحظات
02_audio/voice/       التعليق الصوتي
02_audio/music/       الموسيقى
03_visuals/images/    الصور اللي هتتحرك في الفيديو
03_visuals/thumbnails/ الثمبنيل
04_video/output/      الفيديو النهائي
project.json          بيانات المشروع
```

### `Scripts/check_tools.py` — فحص الأدوات

```bash
python Scripts/check_tools.py
```

بيقولك كل أداة موجودة ولا ناقصة، وإزاي تنزّل الناقص.

### `Scripts/make_srt_from_text.py` — ترجمة من نص

```bash
python Scripts/make_srt_from_text.py projects/2026-12-21-رحلة-شرم-الشيخ/01_script/script.txt
```

بياخد ملف نص عادي، ويقسمه جمل، ويطلع ملف `.srt` بتوقيت تقديري على أساس سرعة الكلام. بعدين تظبط التوقيت في أي برنامج مونتاج لو حبيت.

### `Audio/tts_edge.py` — نص عربي ← صوت

```bash
pip install edge-tts
python Audio/tts_edge.py --file projects/2026-12-21-رحلة-شرم-الشيخ/01_script/script.txt --out projects/2026-12-21-رحلة-شرم-الشيخ/02_audio/voice/voice.mp3
```

أصوات عربية جاهزة: `ar-EG-SalmaNeural` (بنت) و `ar-EG-ShakirNeural` (ولد). تشوف كل الأصوات بالأمر `edge-tts --list-voices`.

### `Audio/normalize_audio.sh` — تظبيط مستوى الصوت

```bash
bash Audio/normalize_audio.sh voice.mp3
```

بيخلي مستوى الصوت ثابت على `-14 LUFS`، وهو المستوى اللي يوتيوب وتيك توك وسبوتيفاي بيستخدموه، يعني مش هيطلع واطي ولا بيزعق.

### `Audio/mix_voice_music.sh` — التعليق + الموسيقى

```bash
bash Audio/mix_voice_music.sh voice.mp3 music.mp3 out.mp3
```

بيحط الموسيقى تحت الكلام، وبيوطّيها لوحدها وقت الكلام (ducking) وبيرجّعها في السكتات.

### `Visuals/make_thumbnail.py` — ثمبنيل بالعربي

```bash
python Visuals/make_thumbnail.py --title "شرم الشيخ" --subtitle "٥ أيام بـ ٤٠٠٠ جنيه" --out thumb.png
```

مقاس ١٢٨٠×٧٢٠ جاهز ليوتيوب. لو عايز مقاس تيك توك/ريلز استخدم `--size 1080x1920`. وتقدر تحط صورة خلفية بـ `--bg image.jpg`.

### `Video_Automation/images_to_video.py` — صور + صوت = فيديو

```bash
python Video_Automation/images_to_video.py --images projects/2026-12-21-رحلة-شرم-الشيخ/03_visuals/images --audio projects/2026-12-21-رحلة-شرم-الشيخ/02_audio/voice/voice.mp3 --out video.mp4
```

بيحوّل كل صورة لمشهد، وبيحط الصوت فوقهم، وبيمدّ الفيديو على قد الصوت.

### `Video_Automation/burn_subtitles.sh` — حرق الترجمة

```bash
bash Video_Automation/burn_subtitles.sh video.mp4 script.srt video_sub.mp4
```

بيثبّت الترجمة جوه الصورة بخط عربي واضح، يعني بتظهر في أي مشغل.

### `Video_Automation/batch_convert.sh` — تحويل دفعة فيديوهات

```bash
bash Video_Automation/batch_convert.sh ./raw ./ready
```

بياخد كل الفيديوهات في مجلد، ويطلعها MP4 قياسي (H.264 + AAC) بمقاس أقصى 1080، جاهزة للرفع.

---

## اللي مش موجود هنا وليه

سألنا نفسنا عن أدوات مشهورة كتير، وشيلناها لأنها **مش مجانية فعلًا**:

| الأداة | ليه مش موجودة |
|---|---|
| ElevenLabs / Murf / Play.ht | أصوات مدفوعة بالاشتراك، والنسخة المجانية محدودة جدًا |
| OpenAI (ChatGPT API) / Claude API | كل استخدام بيتحاسب بالتوكن |
| Canva Pro | المميزات اللي بتفرق (خلفيات، مقاسات، إزالة خلفية) بفلوس |
| Adobe Premiere / After Effects / Photoshop | اشتراك شهري |
| HeyGen / Synthesia (أفاتار) | اشتراك شهري |
| Remotion | مجاني للأفراد بس، والشركات لازم ترخيص مدفوع |
| Descript | النسخة المجانية محدودة الساعات |

البديل المجاني لكل واحدة فيهم موجود في الجدول فوق: `edge-tts` و `Piper` بدل الأصوات المدفوعة، `Ollama` بدل الـ API، `GIMP` و `Inkscape` بدل أدوبي، `Kdenlive` بدل بريمير.

---

## المفاتيح والأسرار

- **مفيش أي مفتاح في المستودع ده.** مش هتلاقي توكن ولا باسورد في أي ملف.
- لو حبيت تستخدم خدمة محتاجة مفتاح، حطّ المفتاح في ملف اسمه `.env` جوه جهازك (مش على جيت هاب)، والمستودع متظبط إنه يتجاهله.
- فيه ملف `.env.example` بيوريك شكل الملف من غير أي قيم حقيقية.
- **قاعدة:** أي حاجة فيها مفتاح أو رقم شخصي أو بيانات عميل، متطلعش على مستودع عام.

---

## حالة الاختبار

| الملف | متجرب؟ | ملاحظات |
|---|---|---|
| `Scripts/new_video_project.py` | ✅ متجرب | اشتغل وطلع المجلدات وملف `project.json` |
| `Scripts/check_tools.py` | ✅ متجرب | اشتغل على لينكس |
| `Scripts/make_srt_from_text.py` | ✅ متجرب | طلع ملف SRT صالح |
| `Audio/tts_edge.py` | ✅ متجرب | طلع ملف MP3 بصوت `ar-EG-SalmaNeural`؛ محتاج إنترنت |
| `Audio/normalize_audio.sh` | ✅ متجرب | اشتغل على ملف تجربة |
| `Audio/mix_voice_music.sh` | ✅ متجرب | اشتغل على ملفين تجربة |
| `Visuals/make_thumbnail.py` | ✅ متجرب | طلع صورة ١٢٨٠×٧٢٠ بالعربي صح |
| `Video_Automation/images_to_video.py` | ✅ متجرب | طلع MP4 سليم |
| `Video_Automation/burn_subtitles.sh` | ✅ متجرب | الترجمة ظهرت جوه الفيديو |
| `Video_Automation/batch_convert.sh` | ✅ متجرب | حوّل ملفين مرة واحدة |

الاختبار اتعمل على لينكس بـ Python 3 و FFmpeg 8. على ويندوز الأوامر شغالة بنفس الشكل، بس استخدم `python` بدل `python3`.

---

## أمثلة على المخرج

ثمبنيل معمول بـ `Visuals/make_thumbnail.py`:

![مثال ثمبنيل](docs/examples/thumbnail-example.jpg)

فريم من فيديو اتجمّع بـ `images_to_video.py` والترجمة اتحرقت عليه:

![مثال ترجمة](docs/examples/subtitles-example.jpg)

## الرخصة

MIT — استخدم وعدّل وشارك براحتك. شوف ملف `LICENSE`.
