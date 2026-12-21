#!/usr/bin/env bash
# تحويل كل الفيديوهات في مجلد لـ MP4 قياسي (H.264 + AAC)
#
# الاستخدام:
#   bash Video_Automation/batch_convert.sh ./raw ./ready
#   bash Video_Automation/batch_convert.sh ./raw ./ready 720     # أقصى ارتفاع 720
#
# المقاس بيتظبط بالطول: العرض بيتحسب أوتوماتيك عشان الصورة متتطش.

set -euo pipefail

if [ $# -lt 2 ]; then
  echo "الاستخدام: bash Video_Automation/batch_convert.sh <مجلد-الدخل> <مجلد-الخرج> [أقصى-ارتفاع]"
  exit 1
fi

src="$1"
dst="$2"
max_h="${3:-1080}"

[ -d "$src" ] || { echo "✘ مجلد الدخل مش موجود: $src"; exit 1; }
mkdir -p "$dst"

if ! command -v ffmpeg >/dev/null 2>&1; then
  echo "✘ FFmpeg مش متثبت."
  exit 1
fi

count=0
failed=0

shopt -s nullglob nocaseglob
for f in "$src"/*.mp4 "$src"/*.mov "$src"/*.mkv "$src"/*.avi "$src"/*.webm "$src"/*.m4v; do
  name="$(basename "${f%.*}")"
  out="$dst/${name}.mp4"
  echo "→ $name"
  if ffmpeg -hide_banner -loglevel error -y -i "$f" \
      -vf "scale=-2:${max_h}:force_original_aspect_ratio=decrease" \
      -c:v libx264 -preset medium -crf 22 -pix_fmt yuv420p \
      -c:a aac -b:a 160k -movflags +faststart "$out"; then
    count=$((count + 1))
  else
    echo "  ✘ فشل: $f"
    failed=$((failed + 1))
  fi
done

echo ""
echo "✅ اتحوّل $count ملف. فشل $failed ملف."
[ "$failed" -eq 0 ]
