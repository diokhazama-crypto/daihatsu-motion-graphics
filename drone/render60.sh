#!/bin/bash
# render 2880 frame (60 fps) ke out/frames60, 4 proses; aman dijalankan ulang (frame jadi dilewati)
cd "$(dirname "$0")/.."; PY=${PY:-python3}; mkdir -p out/frames60
for o in 0 1 2 3; do THR=1 $PY drone/scene.py anim60 out/frames60 100 5 4 $o > out/r60_$o.log 2>&1 & done; wait
ls out/frames60/?????.jpg | wc -l
