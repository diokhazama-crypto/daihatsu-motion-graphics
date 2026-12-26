#!/bin/bash
# MUSIC=lagu.mp4 [VO=narasi.wav] drone/finish.sh : frame -> video dasar 1080x1920 (warna hangat) -> tambah teks & musik
set -e; cd "$(dirname "$0")/.."; mkdir -p public/drone out
(cd drone && python3 make_overlay.py)
if [ -n "$MUSIC" ]; then ffmpeg -v error -y -i "$MUSIC" -vn -t 48 -af "afade=t=in:d=0.15,afade=t=out:st=45.2:d=2.7,loudnorm=I=-14:TP=-1.5:LRA=9" -ar 48000 -ac 2 public/drone/audio.wav
else (cd drone && python3 make_audio.py); fi
VO=${VO:-public/drone/vo.wav}; if [ -f "$VO" ]; then bash drone/mix_vo.sh "$VO" public/drone/audio.wav public/drone/mix.wav && mv public/drone/mix.wav public/drone/audio.wav; fi
ffmpeg -v error -y -framerate 30 -i out/drone_frames/%05d.jpg -vf "hqdn3d=0.6:0.6:2.5:2.5,scale=1080:1920:flags=lanczos,unsharp=5:5:0.55:3:3:0,eq=contrast=1.09:saturation=1.20:gamma=1.01,colorbalance=rm=.02:bm=-.025:rh=.015:bh=-.025,selectivecolor=reds=0 0.05 -0.05 0,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -crf 13 -preset fast -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv public/drone/base.mp4
npx remotion render DroneKlandasan out/drone_klandasan.mp4 --codec=h264 --crf=22 --audio-bitrate=256k --log=error
