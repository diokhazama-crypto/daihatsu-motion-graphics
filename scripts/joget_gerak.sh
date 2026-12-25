#!/bin/bash
# Rangkai gambar blender/joget_gerak.py menjadi public/joget-closing/gerak.mp4 (1260 frame, tanpa suara).
# bash scripts/joget_gerak.sh <folder gambar>      # peta.json: python blender/joget_gerak.py rencana <folder>/peta.json
set -e; D=$(realpath "$1"); cd "$(dirname "$0")/.."
python3 - "$D" <<'P'
import json, sys, os
D = sys.argv[1]; m = json.load(open(f'{D}/peta.json')); L = [m[str(f)] for f in range(1260)]; h = sorted({x for x in L if not os.path.exists(f'{D}/{x}.png')})
assert not h, f'{len(h)} gambar belum ada: {h[:5]}'
os.makedirs(f'{D}/urut', exist_ok=True)
for f, x in enumerate(L):
    p = f'{D}/urut/{f:04d}.png'; os.path.lexists(p) and os.remove(p); os.symlink(f'{D}/{x}.png', p)
P
ffmpeg -v error -y -framerate 30 -i "$D/urut/%04d.png" -c:v libx264 -preset slow -crf 14 -g 15 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf "scale=out_color_matrix=bt709:out_range=tv" -movflags +faststart public/joget-closing/gerak.mp4
