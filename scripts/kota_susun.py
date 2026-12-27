"""Menyusun video "Kota Tanpa Mobil Bensin": potongan gambar, efek, takarir, transisi, suara. Tanpa blur.
python scripts/kota_susun.py <folder render> <suara.wav> <keluaran.mp4> [mulai] [selesai]"""
import sys, os, re, glob, json, math, subprocess, numpy as np
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont, ImageFilter
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); D = sys.argv[1]; W, H, N = 1080, 1920, 2646; S, pi = math.sin, math.pi; w, h = 810, 1440
src = open(f'{A}/blender/kota_gerak.py').read(); KAL = json.load(open(f'{A}/src/kota/kalimat.json')); exec(src[src.index('def W_('):src.index("CK = 1.5")])
io = lambda x: (lambda u: u*u*(3-2*u))(min(1, max(0, x))); seg = lambda t, a, d: min(1, max(0, (t-a)/d)); lerp = lambda a, b, u: a+(b-a)*u
URUT = list(SHOT); _c = {}
def simpan(k, f, n=8):
    if k not in _c:
        while len(_c) > n: _c.pop(next(iter(_c)))
        _c[k] = f()
    return _c[k]
def potongan(n, f, g=30):
    F = [p for p in glob.glob(f'{D}/{n}/{f:04d}_*.png') if '.tmp' not in p]; assert os.path.exists(f'{D}/{n}/{f:04d}.ok'), (n, f); ls = fase(n, f/30); im = simpan((n, ls), lambda: Image.open(f'{D}/{n}/'+(f'latar_{ls}.png' if ls else 'penuh.png')).convert('RGB')).copy()
    for p in sorted(F):
        x, y = map(int, re.findall(r'_(\d+)_(\d+)\.png', p)[0]); q = Image.open(p).convert('RGB'); a, b = q.size; I, J = np.arange(a), np.arange(b); gg = g if ls else 10
        i = np.minimum(I/gg if x > 0 else 9e9, I[::-1]/gg if x+a < w else 9e9)*np.ones(a); j = np.minimum(J/gg if y > 0 else 9e9, J[::-1]/gg if y+b < h else 9e9)*np.ones(b); im.paste(q, (x, y), Image.fromarray((np.clip(np.minimum(i[None], j[:, None]), 0, 1)*255).astype('u1')))
    return im.resize((W, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.4, 55, 2))
# ---------------------------------------------------------------- efek gambar (gaya kartun, tepi tegas)
def kepulan(im, L, warna, tepi, g=1):
    """gumpalan awan kartun: L = (x, y, r)"""
    if not L or g <= 0: return
    M = Image.new('RGBA', im.size); d = ImageDraw.Draw(M); [d.ellipse((x-r-5, y-r-5, x+r+5, y+r+5), fill=tepi) for x, y, r in L if r > 1]; [d.ellipse((x-r, y-r, x+r, y+r), fill=warna) for x, y, r in L if r > 1]; [d.ellipse((x-r*.62, y-r*.72, x+r*.18, y+r*.05), fill=tuple(min(255, c+26) for c in warna[:3])+(255,)) for x, y, r in L if r > 6]
    M.putalpha(M.getchannel('A').point(lambda v: int(v*g))); im.paste(M, (0, 0), M)
def kentut(im, t, a, x, y, s=1, arah=1):
    u = (t-a)/1.7
    if 0 < u < 1: e = 1-(1-u)**2; kepulan(im, [(x+arah*(40+190*e)*s+q*e*s, y-(30+p)*e*s, r*s*(.35+.65*min(1, u*5))*(1-.35*u)) for q, p, r in ((0, 0, 52), (62, 26, 42), (-52, 32, 40), (20, 66, 44), (74, 78, 30))], (176, 214, 92), (108, 146, 48), 1-io(seg(u, .6, .4)))
def asap(im, t, a, b, x, y, dx, n=9, r=46, c=(74, 78, 88), lj=.62, naik=330):
    if t < a: return
    L = []
    for i in range(int((min(t, b)-a)*n)+1):
        t0 = a+i/n; u = (t-t0)*lj
        if 0 <= u < 1: L.append((x+dx*u+26*S(i*2.4)*u, y-naik*u**1.25+14*S(i*1.7), r*(.35+.95*u)*(1-io((u-.72)/.28))))
    L.sort(key=lambda q: q[1]); kepulan(im, L, c, tuple(max(0, v-34) for v in c))
def siram(im, t, a, x0, y0, x1, y1, n=34):
    if not a < t < a+1.1: return
    d = ImageDraw.Draw(im)
    for i in range(n):
        r = np.random.default_rng(i); t0 = a+r.uniform(0, .28); u = (t-t0)/.55
        if 0 < u < 1: x = lerp(x0, x1+r.uniform(-110, 110), u); y = lerp(y0, y1+r.uniform(-50, 70), u)-r.uniform(90, 190)*S(pi*u); q = r.uniform(9, 24)*(1-.3*u); d.ellipse((x-q-3, y-q-3, x+q+3, y+q+3), fill=(58, 132, 206)); d.ellipse((x-q, y-q, x+q, y+q), fill=(128, 205, 250)); d.ellipse((x-q*.5, y-q*.6, x, y-q*.1), fill=(225, 246, 255))
def konfeti(im, t, a):
    if t < a: return
    d = ImageDraw.Draw(im); C = ((226, 40, 54), (255, 205, 48), (52, 128, 230), (44, 178, 108), (250, 250, 250))
    for i in range(90):
        r = np.random.default_rng(i+7); t0 = a+r.uniform(0, 1.6); u = t-t0
        if u < 0: continue
        x = r.uniform(0, W)+34*S(u*3+i); y = -40+u*r.uniform(420, 620); q, p = r.uniform(11, 19), r.uniform(6, 11)*abs(S(u*7+i))+2; k = u*4+i; c, s = math.cos(k), S(k); d.polygon([(x+q*c-p*s, y+q*s+p*c), (x-q*c-p*s, y-q*s+p*c), (x-q*c+p*s, y-q*s-p*c), (x+q*c+p*s, y+q*s-p*c)], fill=C[i % 5])
def garis_suara(im, t, a, b, x, y, sud, s=1):
    """garis lengkung suara dari toa"""
    if not a < t < b: return
    d = ImageDraw.Draw(im)
    for i in range(3): u = (t*1.8+i/3) % 1; r = (70+150*u)*s; k = int(255*(1-u)); L = Image.new('RGBA', im.size); ImageDraw.Draw(L).arc((x-r, y-r, x+r, y+r), sud-32, sud+32, fill=(255, 226, 74, k), width=max(3, int(13*(1-u*.6)*s))); im.paste(L, (0, 0), L)
def dering(im, t, x, y):
    if not (72.7 < t < 73.95 and (t*1.25) % 1 < .7): return
    d = ImageDraw.Draw(im); [d.line((x+r0*math.cos(a), y+r0*S(a), x+(r0+44)*math.cos(a), y+(r0+44)*S(a)), fill=(255, 214, 60), width=11) for a in (-2.7, -2.2, -1.57, -.95, -.45) for r0 in (92+10*S(t*50),)]
FT = lambda s: ImageFont.truetype(f'{A}/blender/fonts/Inter-900.ttf', s)
def label(im, t, a, b, tx, x, y, s=54, c=(212, 28, 44)):
    u = io(seg(t, a, .25))*(1-io(seg(t, b, .25)))
    if u <= 0: return
    f = FT(s); L = Image.new('RGBA', (int(f.getlength(tx))+60, s+44)); d = ImageDraw.Draw(L); d.rounded_rectangle((0, 0, L.width-1, L.height-1), 22, fill=c+(255,)); d.text((L.width/2, L.height/2), tx, font=f, anchor='mm', fill='white'); L.putalpha(L.getchannel('A').point(lambda v: int(v*u))); im.paste(L, (int(x-L.width/2), int(y+26*(1-u))), L)
def Z(im, z, cx=.5, cy=.5, dx=0, dy=0): a, b = W/z, H/z; return im.transform((W, H), Image.AFFINE, (1/z, 0, (W-a)*cx+dx, 0, 1/z, (H-b)*cy+dy), Image.BICUBIC)
ZOOM = dict(k1=(1, 1.09, .52, .40), k2=(1, 1.05, .5, .5), k3=(1, 1.10, .5, .60), k4=(1, 1.08, .28, .60), k5=(1.02, 1.08, .5, .72), k6=(1, 1.06, .5, .5), k8=(1, 1.08, .5, .60), k9=(1, 1.10, .5, .36), k10=(1, 1.08, .5, .60), k11=(1, 1.10, .5, .72), k12=(1, 1.07, .55, .6), k13=(1, 1.07, .5, .62), k14=(1, 1.09, .5, .60), k15=(1, 1.16, .5, .42), k16=(1, 1.05, .5, .5), k17=(1, 1.10, .5, .60))
KT = W_('kentut')+.12
def adegan(n, f):
    t = f/30; a, b = SHOT[n]; u = seg(t, a-.3, b-a+.6); im = potongan(n, f); dx = dy = 0
    if n == 'k1': garis_suara(im, t, .05, 1.95, 545, 790, 90, .9)
    if n == 'k3': kentut(im, t, KT, 555, 1580, 1.15, 1)
    if n == 'k4': g = W_('nyalakan')+.45; asap(im, t, g, 99, 330, 1250, -300, 8, 44); e = seg(t, g, .2); dx, dy = 1.2*e*S(t*30), 1.2*e*S(t*26)
    if n == 'k5': e = seg(t, 18.6, .2)*(1-seg(t, 20.0, 1.0)); dx, dy = 4*e*S(t*21), 3*e*S(t*26)
    if n == 'k6': garis_suara(im, t, W_('jangan', 1), 27.8, 535, 700, 90, .9)
    if n == 'k12': konfeti(im, t, 53.5)
    if n == 'k13': a1 = W_('knalpotnya')-.05; asap(im, t, 57.3, a1, 395, 1150, -90, 4, 22, naik=200); q = im.copy(); asap(q, t, a1, 61.4, 395, 1150, -30, 11, 62, naik=560); yb = H if t < 60.2 else 985; im.paste(q.crop((0, 0, W, yb)), (0, 0)); siram(im, t, 60.80, 520, 1050, 640, 1230); siram(im, t, 60.92, 870, 1090, 690, 1240)
    if n == 'k15': dering(im, t, 690, 1140)
    if n == 'k17': kentut(im, t, W_('bunyi', 1)+.1, 1000, 840, .62, -1)
    z0, z1, cx, cy = ZOOM[n]; im = Z(im, max(1.006 if dx or dy else 1, lerp(z0, z1, u*.6+.4*io(u))), cx, cy, dx, dy)
    if n == 'k12': label(im, t, W_('seratus')+1.35, 57.5, '100 SPK!', 540, 330, 96)
    if n == 'k14' and t > W_('meninggal')-.35: label(im, t, W_('meninggal')-.35, 73, 'MASIH HIDUP', 600, 640, 74, (30, 120, 66))
    return im
# ---------------------------------------------------------------- takarir
def bagi():
    O = []
    for k in KAL:
        ws = k['kata']; grp = []; n = 0
        for i, q in enumerate(ws):
            grp.append(q); n += len(q['t'])+1; sisa = len(' '.join(v['t'] for v in ws[i+1:]))
            if i == len(ws)-1 or (n >= 9 and q['t'][-1] in ',.') or q['t'].lower() not in ('satu', 'pak', 'mas') and (n >= 20 and sisa > 9 or n >= 27): O.append([grp[0]['a'], grp[-1]['b'], ' '.join(v['t'] for v in grp)]); grp = []; n = 0
    for i, o in enumerate(O): o[1] = min(o[1]+.45, O[i+1][0] if i+1 < len(O) else 88.1); o[0] = max(0, o[0]-.04)
    return O
TK = bagi(); POKOK = ('jangan beli', 'mobil listrik!', 'dikira', 'gempa', 'perang', 'curhat', 'kebakaran', 'demam', 'meninggal', 'kentut', 'mobil bensin.', 'koper', '100', 'seratus spk', 'pom bensin.')
def takarir(im, t):
    o = next((o for o in TK if o[0] <= t < o[1]), None)
    if not o: return
    def buat():
        x = o[2]; f = FT(64); L = Image.new('RGBA', (W, 230)); d = ImageDraw.Draw(L); kt = x.split(' '); br = [x]
        if d.textlength(x, font=f) > 920: m = min(range(1, len(kt)), key=lambda i: abs(len(' '.join(kt[:i]))-len(' '.join(kt[i:])))); br = [' '.join(kt[:m]), ' '.join(kt[m:])]
        kn = any(p in x.lower() for p in POKOK); [d.text((W/2, (115 if len(br) == 1 else 70+88*i)), b, font=f, anchor='mm', fill=(255, 220, 60) if kn else 'white', stroke_width=9, stroke_fill=(14, 16, 28)) for i, b in enumerate(br)]; return L
    L = simpan(('tk', o[0]), buat, 60); u = io(seg(t, o[0], .13)) if o[0] > .1 else 1; s = .92+.08*u; k = L.resize((int(W*s), int(230*s)), Image.BICUBIC) if u < 1 else L
    if u < 1: k.putalpha(k.getchannel('A').point(lambda v: int(v*u)))
    im.paste(k, (int(W/2-k.width/2), int((430 if 28.2 < o[0] < 31 or 'koper' in o[2] else 1610)-k.height/2)), k)   # saat warga tiarap dan koper jatuh, takarir pindah ke langit
def frame(f):
    t = f/30; L = [n for n in URUT if rentang(n)[0] <= f < rentang(n)[1]]; im = adegan(L[0], f)
    if len(L) > 1: q = SHOT[L[1]][0]; im = Image.blend(im, adegan(L[1], f), io(seg(t, q-PIN/2, PIN)))
    takarir(im, t); return im
def bagian(a):
    i, x, y = a; fn = f'{sys.argv[3]}.{i:02d}.mp4'; p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:v', 'libx264', '-threads', '1', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', fn], stdin=subprocess.PIPE)
    for f in range(x, y): p.stdin.write(frame(f).tobytes())
    p.stdin.close(); assert p.wait() == 0; return fn
if __name__ == '__main__':
    if sys.argv[1:] and sys.argv[3] == 'lembar':                         # <folder> - lembar <keluaran.jpg> f1,f2,...
        F = [int(x) for x in sys.argv[5].split(',')]; n = min(7, len(F)); L = Image.new('RGB', (n*290, -(-len(F)//n)*516)); [L.paste(frame(f).resize((288, 512), Image.LANCZOS), (i % n*290, i//n*516)) for i, f in enumerate(F)]; L.save(sys.argv[4], quality=90); sys.exit()
    a = int(sys.argv[4]) if len(sys.argv) > 4 else 0; b = int(sys.argv[5]) if len(sys.argv) > 5 else N; n = max(4, min(16, (b-a)//60)); q = [round(a+(b-a)*i/n) for i in range(n+1)]
    with Pool(4) as P: F = P.map(bagian, [(i, q[i], q[i+1]) for i in range(n)], 1)
    dt = sys.argv[3]+'.txt'; open(dt, 'w').write(''.join(f"file '{os.path.abspath(x)}'\n" for x in F)); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', dt, '-ss', str(a/30), '-i', sys.argv[2], '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', str((b-a)/30), '-movflags', '+faststart', sys.argv[3]], check=True); [os.remove(x) for x in F+[dt]]
