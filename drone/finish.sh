#!/bin/bash
# MUSIC=lagu.mp4 [VO=narasi.wav] drone/finish.sh : frame -> video dasar 1080x1920 (warna cerah) -> tambah teks & musik
set -e; cd "$(dirname "$0")/.."; mkdir -p public/drone out
(cd drone && python3 make_overlay.py && python3 make_sfx.py)
if [ -n "$MUSIC" ]; then ffmpeg -v error -y -i "$MUSIC" -vn -t 48 -af "afade=t=in:d=0.15,afade=t=out:st=45.2:d=2.7,loudnorm=I=-14:TP=-1.5:LRA=9" -ar 48000 -ac 2 public/drone/audio.wav
else ffmpeg -v error -y -f lavfi -i anullsrc=r=48000:cl=stereo -t 48 public/drone/audio.wav; fi   # bawaan: tanpa musik (aman hak cipta), hanya narasi + suara suasana
VO=${VO:-public/drone/vo.wav}; if [ -f "$VO" ]; then bash drone/mix_vo.sh "$VO" public/drone/audio.wav public/drone/mix.wav && mv public/drone/mix.wav public/drone/audio.wav; fi
ffmpeg -v error -y -framerate 60 -i out/frames60/%05d.jpg -filter_complex "$(cat drone/grade.txt),scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -crf 13 -preset fast -threads 4 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv public/drone/base.mp4
npx remotion render DroneKlandasan out/drone_klandasan.mp4 --codec=h264 --crf=22 --audio-bitrate=256k --log=error
