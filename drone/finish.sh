#!/bin/bash
# frame -> video dasar 1080p (warna hangat) -> tambah teks & musik
set -e; cd "$(dirname "$0")/.."; mkdir -p public/drone out
(cd drone && python3 make_overlay.py && python3 make_audio.py)
ffmpeg -v error -y -i public/drone/audio.wav -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 public/drone/a2.wav && mv public/drone/a2.wav public/drone/audio.wav
ffmpeg -v error -y -framerate 30 -i out/drone_frames/%05d.jpg -vf "hqdn3d=0.6:0.6:2.5:2.5,scale=1920:1080:flags=lanczos,unsharp=5:5:0.55:3:3:0,eq=contrast=1.09:saturation=1.20:gamma=1.01,colorbalance=rm=.03:bm=-.035:rh=.02:bh=-.03" -c:v libx264 -crf 13 -preset fast -pix_fmt yuv420p public/drone/base.mp4
npx remotion render DroneKlandasan out/drone_klandasan.mp4 --codec=h264 --crf=19 --audio-bitrate=256k --log=error
