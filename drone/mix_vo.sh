#!/bin/bash
# mix_vo.sh <narasi.wav> <musik.wav> <keluar.wav> : potong narasi per kalimat, tempatkan di adegannya, musik mengecil saat narator bicara
# SEG = awal:akhir (detik di berkas narasi) @ detik di video. Bagian "luas bangunan" (13.62-16.88) sengaja dibuang supaya pas dengan adegan.
SEG=${SEG:-"0:6.40@0.5 6.42:10.24@6.95 10.32:13.60@10.75 16.86:18.40@14.0 18.70:24.60@18.8 24.72:29.30@24.95 29.62:38.15@29.75 38.50:41.67@41.9"}
f=""; m=""; i=0
for s in $SEG; do r=${s%@*}; a=${r%:*}; b=${r#*:}; at=$(python3 -c "print(round(${s#*@}*1000))"); fo=$(python3 -c "print(round($b-$a-.04,3))")
 f+="[0:a]atrim=$a:$b,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st=$fo:d=0.04,adelay=$at[v$i];"; m+="[v$i]"; i=$((i+1)); done
SFX=$(dirname "$0")/../public/drone/sfx.wav
ffmpeg -v error -y -i "$1" -i "$2" -i "$SFX" -filter_complex "${f}${m}amix=inputs=$i:normalize=0,aresample=48000,highpass=f=70,acompressor=threshold=0.1:ratio=2.5:attack=8:release=120,apad=whole_dur=48,loudnorm=I=-14.5:TP=-2:LRA=7,aresample=48000,asplit=3[v][k][k2];
[1:a]volume=-2dB,equalizer=f=2200:t=q:w=0.9:g=-3[mu];[mu][k]sidechaincompress=threshold=0.025:ratio=7:attack=60:release=500[d];
[2:a][k2]sidechaincompress=threshold=0.03:ratio=2.5:attack=80:release=400,volume=${SFXDB:-5}dB[s];
[d][v][s]amix=inputs=3:normalize=0,volume=2.2dB,alimiter=limit=0.84:level=false,atrim=0:48,afade=t=out:st=45.6:d=2.3[o]" -map "[o]" -ar 48000 -ac 2 "$3"
