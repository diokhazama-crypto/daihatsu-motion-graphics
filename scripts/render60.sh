#!/bin/bash
# Render 60 fps per bagian lalu sambung + suara. Pakai: scripts/render60.sh <KomposisiId60> <jumlahFrame> <suara.wav> <keluaran.mp4> [ukuranBagian=600]
# Bagian yang sudah jadi (out/bagian_<Id>/) dilewati, jadi aman dijalankan ulang; hapus satu bagian untuk merender ulang bagian itu saja.
set -e; cd "$(dirname "$0")/.."; ID=${1:?}; N=${2:?}; W=${3:?}; O=${4:?}; K=${5:-600}; D=out/bagian_$ID; mkdir -p "$D"
npx remotion bundle --out-dir "$D/bundle" >/dev/null 2>&1; : > "$D/daftar.txt"
for ((a=0, i=0; a<N; a+=K, i++)); do b=$((a+K-1)); [ $b -ge "$N" ] && b=$((N-1)); p=$(printf '%s/p%03d.mp4' "$D" $i)
  jml() { ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 "$1" 2>/dev/null | tr -d ', '; }
  for coba in 1 2 3; do [ "$(jml "$p")" = "$((b-a+1))" ] && break; npx remotion render "$D/bundle" "$ID" "$D/tmp.mp4" --frames=$a-$b --muted --gl=swangle --timeout=170000 --concurrency=4 --crf=17 --log=error && ffmpeg -v error -y -i "$D/tmp.mp4" -c copy -video_track_timescale 15360 "$p"; done
  [ "$(jml "$p")" = "$((b-a+1))" ] || { echo "GAGAL bagian $i"; exit 1; }; echo "file '$(basename "$p")'" >> "$D/daftar.txt"; echo "bagian $i selesai ($a-$b) $(date +%T)"; done
ffmpeg -v error -y -f concat -safe 0 -i "$D/daftar.txt" -i "$W" -map 0:v -map 1:a -c:v copy -video_track_timescale 15360 -c:a aac -b:a 256k -movflags +faststart "$O"; echo "JADI $O"
