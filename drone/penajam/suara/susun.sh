#!/bin/bash
# narasi pengguna (Google TTS) dipotong per kalimat lalu diletakkan sesuai adegan video 60 detik; tanpa musik
# awal potong, akhir potong, detik mulai di video
cd "$(dirname "$0")"; K=("0 3.75 2.0" "4.20 10.05 8.4" "10.55 22.20 22.4" "22.80 31.75 35.5" "32.40 39.90 45.8" "40.46 43.76 54.0"); f=""; m=""; i=0
for k in "${K[@]}"; do set -- $k; f+="[0]atrim=$1:$2,asetpts=PTS-STARTPTS,afade=t=in:d=0.03,adelay=$(python3 -c "print(int($3*1000))"):all=1[a$i];"; m+="[a$i]"; i=$((i+1)); done
ffmpeg -v error -y -i narasi_asli.wav -filter_complex "$f${m}amix=inputs=$i:normalize=0,apad=whole_dur=60,atrim=0:60,highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=9,aresample=48000" narasi_60.wav
# penutup: gambar  fade=t=out:st=56.5:d=3.5  | suara suasana  afade=t=out:st=56.5:d=3.5
