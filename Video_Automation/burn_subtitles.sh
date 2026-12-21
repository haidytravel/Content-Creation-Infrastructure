#!/usr/bin/env bash
# حرق الترجمة (SRT) جوه صورة الفيديو بخط عربي
#
# الاستخدام:
#   bash Video_Automation/burn_subtitles.sh video.mp4 script.srt out.mp4
#   bash Video_Automation/burn_subtitles.sh video.mp4 script.srt out.mp4 "Cairo"
#
# بيثبّت الترجمة على الصورة نفسها، يعني بتظهر في أي مشغل وعلى أي منصة.
# محتاج FFmpeg متثبت ومعه دعم libass (النسخ العادية فيه).

set -euo pipefail

if [ $# -lt 3 ]; then
  echo "الاستخدام: bash Video_Automation/burn_subtitles.sh <الفيديو> <الترجمة.srt> <الناتج>"
  exit 1
fi

video="$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"
srt="$(cd "$(dirname "$2")" && pwd)/$(basename "$2")"
out_dir="$(cd "$(dirname "$3")" 2>/dev/null && pwd || pwd)"
out="${out_dir}/$(basename "$3")"

[ -f "$video" ] || { echo "✘ الفيديو مش موجود: $video"; exit 1; }
[ -f "$srt" ]   || { echo "✘ الترجمة مش موجودة: $srt"; exit 1; }

if ! command -v ffmpeg >/dev/null 2>&1; then
  echo "✘ FFmpeg مش متثبت."
  exit 1
fi

# بنشتغل من مجلد الترجمة عشان مسار الملف يبقى بسيط
srt_dir="$(dirname "$srt")"
srt_name="$(basename "$srt")"

FONT="${4:-}"

# حجم الترجمة نسبي لمقاس الفيديو: 13 ≈ 4.5% من ارتفاع الفيديو.
# لو عايزها أكبر خليها 15، أصغر خليها 11.
SUBTITLE_SIZE=13
MARGIN_BOTTOM=14

STYLE="FontSize=${SUBTITLE_SIZE},PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=1,Shadow=0,Alignment=2,MarginV=${MARGIN_BOTTOM}"
# لو حددت خط بالاسم، بنستخدمه. من غير كده FFmpeg بيختار خط النظام اللي بيدعم العربي
if [ -n "$FONT" ]; then
  STYLE="FontName=${FONT},${STYLE}"
fi

echo "… جاري حرق الترجمة"
cd "$srt_dir"
ffmpeg -hide_banner -loglevel error -y -i "$video" \
  -vf "subtitles='${srt_name}':force_style='${STYLE}'" \
  -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p \
  -c:a copy -movflags +faststart "$out"

echo "✅ اتكتب: $out"
