#!/bin/bash
# render 2880 frame (60 fps) ke out/frames60; aman dijalankan ulang (frame jadi dilewati), proses yang mati dinyalakan lagi
# dirender 160% (1728x3072) lalu dikecilkan di grade.txt: detail jauh tajam
# 2 proses x 2 inti: tiap proses butuh +-3,5 GB, 4 proses membuat memori 16 GB habis
cd "$(dirname "$0")/.."; PY=${PY:-python3}; mkdir -p out/frames60; export PF=FAST DQ=BALANCED THR=2
for o in 0 1; do ( for coba in 1 2 3 4 5 6 7 8; do $PY drone/scene.py anim60 out/frames60 160 3 2 $o >> out/r60_$o.log 2>&1 && break; echo "ULANG proses $o ke-$coba $(date)" >> out/r60_$o.log; sleep 5; done ) & done; wait
echo "SELESAI $(ls out/frames60/?????.jpg | wc -l) $(date)"
