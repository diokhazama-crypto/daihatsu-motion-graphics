#!/bin/bash
# video.sh <folder frame> [skala%] [spp] : render semua frame 30 fps; aman dijalankan ulang (frame jadi dilewati), hidup lagi sendiri bila proses mati
export MALLOC_ARENA_MAX=2; cd "$(dirname "$0")/.."; F=$1; P=${2:-160}; N=${3:-3}; mkdir -p "$F"
daftar(){ python3 - "$F" <<'P'
import os,sys
F=sys.argv[1]; J=2400; ada={n[:-4] for n in os.listdir(F) if n.endswith('.jpg') and os.path.getsize(F+'/'+n)>50000}; nm=lambda k:'d%.4f'%(k/30)
u=list(range(0,J,30))+[k for k in range(J) if k%30]      # satu frame tiap detik dulu (pratinjau), lalu sisanya berurutan
print(','.join(nm(k) for k in u if nm(k) not in ada))
P
}
for u in $(seq 40); do L=$(daftar); [ -z "$L" ] && break; echo "MULAI $u $(date)"; PF=FAST DQ=BALANCED python3 kandilo/scene.py still "$L" "$F" $P $N; done; echo SELESAI
