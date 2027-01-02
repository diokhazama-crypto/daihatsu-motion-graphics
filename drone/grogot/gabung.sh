#!/bin/bash
# Gabung bingkai + grading + suara: gabung.sh <dir bingkai> <suara.wav> <keluar.mp4> <fps>
# Matriks warna bt709 wajib ditulis, kalau tidak warnanya bergeser di pemutar.
set -e
D=$(dirname "$0"); T=$(mktemp -d); i=0
for f in "$1"/f?????.jpg; do ln -s "$(realpath "$f")" $T/$(printf %05d $i).jpg; i=$((i+1)); done
ffmpeg -v error -y -i "$2" -af "acompressor=threshold=-30dB:ratio=2:attack=80:release=900:makeup=2,alimiter=limit=.8,loudnorm=I=-16:TP=-1.5:LRA=9" -ar 48000 $T/s.wav
ffmpeg -v error -y -framerate ${4:-30} -i $T/%05d.jpg -i $T/s.wav \
  -vf "$(cat $D/grade.txt),scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" \
  -c:v libx264 -preset medium -crf 18 -maxrate 18M -bufsize 36M -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
  -color_range tv -c:a aac -b:a 256k -movflags +faststart -t 45 "$3"
rm -r $T
