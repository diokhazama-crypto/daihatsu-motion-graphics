#!/usr/bin/env bash
# Potong bagian bersih (tanpa transisi bawaan, teks, atau UI kamera) dari 2 video Ayla
# -> public/clips/ayla_*.mp4 (H.264 1080x1920 30fps, tanpa audio).
# Pemakaian: scripts/prep_ayla.sh <video_ayla_merah.mp4> <video_ayla_hitam.mp4>
set -e
RED=${1:?video Ayla merah (showroom, 20 dtk)}
BLK=${2:?video Ayla hitam (parkiran, 58 dtk)}
OUT=public/clips; mkdir -p $OUT
# enc <src> <mulai> <durasi> <nama> [filter_tambahan]
enc() {
  ffmpeg -v error -y -ss "$2" -t "$3" -i "$1" -an \
    -vf "scale=1080:1920:flags=lanczos${5:+,$5},fps=30,format=yuv420p" \
    -c:v libx264 -preset veryfast -crf 17 -g 10 "$OUT/$4.mp4"
  echo "ok $4"
}
# Ayla merah (showroom)
enc "$RED" 1.6 4.0 ayla_red_wide
enc "$RED" 6.1 2.3 ayla_red_front
enc "$RED" 9.0 2.3 ayla_red_rear
enc "$RED" 12.1 2.2 ayla_red_side
enc "$RED" 15.2 2.3 ayla_red_door
enc "$RED" 18.0 1.3 ayla_red_dash
# Ayla hitam (parkiran) - sumber 720p, sedikit dipertajam setelah diperbesar
SH="unsharp=5:5:0.6"
enc "$BLK" 3.6 3.0 ayla_blk_headlamp "$SH"
enc "$BLK" 7.1 2.7 ayla_blk_front "$SH"
enc "$BLK" 10.5 2.7 ayla_blk_wheel "$SH"
enc "$BLK" 14.0 2.8 ayla_blk_mirror "$SH"
enc "$BLK" 17.6 2.6 ayla_blk_handle "$SH"
enc "$BLK" 21.0 2.7 ayla_blk_interior "$SH"
enc "$BLK" 24.5 1.4 ayla_blk_gear "$SH"
enc "$BLK" 35.3 2.5 ayla_blk_tail "$SH"
enc "$BLK" 38.1 2.5 ayla_blk_badge "$SH"
enc "$BLK" 51.6 3.2 ayla_blk_hero "$SH"
