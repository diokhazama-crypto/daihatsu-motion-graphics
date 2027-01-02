#!/bin/bash
# gabung.sh <folder frame> <suara.wav> <keluar.mp4> : 1980 frame 30 fps -> 1080x1920, warna sinematik, muncul pelan & meredup, suara -16 LUFS
cd "$(dirname "$0")"; L=$(mktemp); python3 - "$1" > $L <<'P'
import os,sys
F=os.path.abspath(sys.argv[1]); n=0
for k in range(1980):
    f=f'{F}/d{k/30:.4f}.jpg'
    if not os.path.exists(f): sys.exit(f'kurang {f}')
    print(f"file '{f}'\nduration {1/30:.8f}")
P
[ $? = 0 ] || exit 1
ffmpeg -v error -y -r 30 -f concat -safe 0 -i $L -i "$2" -vf "$(cat ../grogot/grade.txt),fade=t=in:st=0:d=0.8,fade=t=out:st=62.5:d=3.5,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -af "loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000" -t 66 -r 30 -c:v libx264 -crf 17 -preset medium -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 256k -movflags +faststart "$3"
