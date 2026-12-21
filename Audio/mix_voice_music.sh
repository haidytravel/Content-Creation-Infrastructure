#!/usr/bin/env bash
# خلط التعليق الصوتي مع موسيقى خلفية
#
# الموسيقى بتفضل تحت الكلام، وبتوطّي لوحدها وقت الكلام (ducking)،
# وبترجع تاني في السكتات. لو الموسيقى أقصر من الكلام بتتكرر تلقائيًا.
#
# الاستخدام:
#   bash Audio/mix_voice_music.sh voice.mp3 music.mp3 out.mp3
#   bash Audio/mix_voice_music.sh voice.mp3 music.mp3 out.mp3 0.15   # مستوى الموسيقى

set -euo pipefail

if [ $# -lt 3 ]; then
  echo "الاستخدام: bash Audio/mix_voice_music.sh <التعليق> <الموسيقى> <الناتج> [مستوى-الموسيقى]"
  exit 1
fi

voice="$1"
music="$2"
out="$3"
music_volume="${4:-0.18}"

for f in "$voice" "$music"; do
  if [ ! -f "$f" ]; then
    echo "✘ الملف مش موجود: $f"
    exit 1
  fi
done

if ! command -v ffmpeg >/dev/null 2>&1; then
  echo "✘ FFmpeg مش متثبت."
  exit 1
fi

echo "… جاري الخلط (مستوى الموسيقى: ${music_volume})"
ffmpeg -hide_banner -loglevel error -y \
  -i "$voice" -stream_loop -1 -i "$music" \
  -filter_complex "\
[1:a]volume=${music_volume}[bg];\
[bg][0:a]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=300[duck];\
[0:a][duck]amix=inputs=2:duration=first:dropout_transition=0:normalize=0[a]" \
  -map "[a]" -c:a aac -b:a 192k "$out"

echo "✅ اتكتب: $out"
