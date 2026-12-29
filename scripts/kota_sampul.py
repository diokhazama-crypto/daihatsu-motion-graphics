"""Judul sampul "Kota Tanpa Mobil Bensin" 1080x1920; tulisan di dalam area tengah 3:4 (y 240-1680).  python scripts/kota_sampul.py <gambar.png> <keluar.jpg> [baris 1] [baris 2] [gamma, <1 lebih terang]"""
import sys, os, re
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
import numpy as np
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); s = open(f'{A}/scripts/brosur_susun.py').read()
from PIL import ImageFont; import glob
for m in re.findall(r'^(?:FONT|FT) *= .*$', s, re.M): exec(m)
B1, B2 = sys.argv[3:5] if len(sys.argv) > 4 else ('SATU KOTA', 'MARAH SAMA SAYA'); G = float(sys.argv[5]) if len(sys.argv) > 5 else 1
im = Image.open(sys.argv[1]).convert('RGB').resize((1080, 1920), Image.LANCZOS).point(lambda q: int(255*(q/255)**G+.5)); im = ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.18)).enhance(1.08)
y, x = np.mgrid[0:1920, 0:1080]; v = 1-.62*np.clip((np.hypot((x-540)/760, (y-1080)/1080)-.62)/.6, 0, 1); v *= 1-.35*np.clip((640-y)/400, 0, 1); im = Image.fromarray((np.asarray(im)*v[..., None]).clip(0, 255).astype('u1'))
L = Image.new('RGBA', (1080, 480)); d = ImageDraw.Draw(L)
def muat(t, w):
    n = 60
    while d.textlength(t, font=FT(n+4)) < w: n += 4
    return FT(n)
for t, w, yy, c in ((B1, 800, 130, (255, 214, 40)), (B2, 900, 305, 'white')): d.text((540, yy), t, font=muat(t, w), anchor='mm', fill=c, stroke_width=16, stroke_fill=(10, 12, 26))
L = L.rotate(3, Image.BICUBIC); sh = Image.new('RGBA', L.size, (0, 0, 0, 0)); sh.putalpha(L.getchannel('A').filter(ImageFilter.GaussianBlur(14)).point(lambda q: int(q*.8)))
im.paste(sh, (0, 212), sh); im.paste(L, (0, 200), L); im.save(sys.argv[2], quality=94, subsampling=0); print(im.size, os.path.getsize(sys.argv[2])//1024, 'KB')
