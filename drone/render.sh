#!/bin/bash
# render semua frame, 4 proses paralel; aman dijalankan ulang (frame jadi dilewati)
cd "$(dirname "$0")/.."; PY=${PY:-python3}; mkdir -p out/drone_frames
for o in 0 1 2 3; do THR=1 $PY drone/scene.py anim 1 1440 out/drone_frames 66.667 5 4 $o > out/drone_$o.log 2>&1 & done; wait
ls out/drone_frames/*.jpg | wc -l
