# Audio — الصوت

| الملف | بيعمل إيه | محتاج إيه |
|---|---|---|
| `tts_edge.py` | بيحوّل النص المكتوب لصوت عربي طبيعي | `pip install edge-tts` + إنترنت |
| `normalize_audio.sh` | بيظبط مستوى الصوت على -14 LUFS | FFmpeg |
| `mix_voice_music.sh` | بيحط موسيقى تحت الكلام وبيوطّيها وقت الكلام | FFmpeg |

## الترتيب المعتاد

```bash
# 1) نص ← صوت
pip install edge-tts
python Audio/tts_edge.py --file script.txt --out voice.mp3

# 2) تظبيط مستوى الصوت
bash Audio/normalize_audio.sh voice.mp3

# 3) خلط مع موسيقى (اختياري)
bash Audio/mix_voice_music.sh voice_normalized.m4a music.mp3 final_audio.mp3
```

## الأصوات العربية في edge-tts

| الاسم | مين |
|---|---|
| `ar-EG-SalmaNeural` | بنت — مصري |
| `ar-EG-ShakirNeural` | ولد — مصري |
| `ar-SA-ZariyahNeural` | بنت — سعودي |
| `ar-SA-HamedNeural` | ولد — سعودي |

كل الأصوات: `edge-tts --list-voices`

## لو مش عايز إنترنت

استخدم **Piper** (مجاني ومفتوح المصدر): بينزّل موديل عربي مرة واحدة، وبعدها بيشتغل أوفلاين.
`https://github.com/rhasspy/piper`
