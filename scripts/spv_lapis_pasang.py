"""Pindahkan lapisan hasil blender/spv_lapis.py ke Remotion: python scripts/spv_lapis_pasang.py <folder>
-> public/spv-kambing/lapis/<shot>/*.webp dan src/spv/lapis.json (posisi pada kanvas 1240x2204)"""
import sys, os, json, glob
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = {}; K = []
for f in sorted(glob.glob(sys.argv[1]+'/*.json')):
    n = os.path.basename(f)[:-5]; J = json.load(open(f)); s = 1240/J['w']; o = f"{A}/public/spv-kambing/lapis/{n.replace('@', '_')}"; os.makedirs(o, exist_ok=True)
    D[n] = {q: {a: [round(x*s, 2) for x in b] for a, b in v.items()} for q, v in J['lapis'].items()}; K += [(f'{sys.argv[1]}/{n}_{q}.png', f'{o}/{q}') for q in J['lapis']]
def pindah(k):
    g = Image.open(k[0])
    if k[1].endswith('/latar'): g.convert('RGB').save(k[1]+'.jpg', quality=93)
    else: g.save(k[1]+'.webp', quality=93, alpha_quality=100, method=4)
with ThreadPoolExecutor(4) as e: list(e.map(pindah, K))
json.dump(D, open(A+'/src/spv/lapis.json', 'w'), separators=(',', ':')); print(len(D), 'shot', len(K), 'lapisan')
