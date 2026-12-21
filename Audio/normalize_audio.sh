#!/usr/bin/env bash
# تظبيط مستوى الصوت على -14 LUFS (المستوى اللي يوتيوب وتيك توك وسبوتيفاي بيستخدموه)
#
# الاستخدام:
#   bash Audio/normalize_audio.sh voice.mp3
#   bash Audio/normalize_audio.sh voice.mp3 out.m4a
#
# بيشتغل على مرحلتين: الأول بيقيس الصوت، وبعدين بيظبطه على القياس.
# محتاج FFmpeg متثبت.

set -euo pipefail

TARGET_I=-14      # مستوى الصوت المستهدف
TARGET_TP=-1.5    # أقصى قمة مسموحة
TARGET_LRA=11     # مدى الارتفاع

if [ $# -lt 1 ]; then
  echo "الاستخدام: bash Audio/normalize_audio.sh <ملف-الصوت> [ملف-الناتج]"
  exit 1
fi

in="$1"
if [ ! -f "$in" ]; then
  echo "✘ الملف مش موجود: $in"
  exit 1
fi

if ! command -v ffmpeg >/dev/null 2>&1; then
  echo "✘ FFmpeg مش متثبت. نزّله الأول (winget install Gyan.FFmpeg أو sudo apt install ffmpeg)"
  exit 1
fi

if [ $# -ge 2 ]; then
  out="$2"
else
  base="${in%.*}"
  out="${base}_normalized.m4a"
fi

tmp="$(mktemp)"
trap 'rm -f "$tmp"' EXIT

echo "… قياس مستوى الصوت"
ffmpeg -hide_banner -nostats -i "$in" \
  -af "loudnorm=I=${TARGET_I}:TP=${TARGET_TP}:LRA=${TARGET_LRA}:print_format=json" \
  -f null - 2> "$tmp" || true

stats="$(tr -d ' \n' < "$tmp" | tr -d '\r')"

field() {
  printf '%s' "$stats" | sed -n "s/.*\"$1\":\"\([-0-9.]*\)\".*/\1/p"
}

I="$(field input_i)"
TP="$(field input_tp)"
LRA="$(field input_lra)"
THRESH="$(field input_thresh)"
OFFSET="$(field target_offset)"

if [ -z "$I" ] || [ -z "$TP" ]; then
  echo "✘ مقدرتش أقيس الصوت. اتأكد إن الملف سليم."
  exit 1
fi

echo "… تظبيط الصوت (المقاس: ${I} LUFS)"
ffmpeg -hide_banner -loglevel error -y -i "$in" \
  -af "loudnorm=I=${TARGET_I}:TP=${TARGET_TP}:LRA=${TARGET_LRA}:measured_I=${I}:measured_TP=${TP}:measured_LRA=${LRA}:measured_thresh=${THRESH}:offset=${OFFSET}:linear=true" \
  -c:a aac -b:a 192k "$out"

echo "✅ اتكتب: $out  (المستوى بقى ${TARGET_I} LUFS)"
