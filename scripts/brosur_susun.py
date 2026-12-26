"""Menyusun video "Seratus Brosur": potongan gambar + kabut, pemandangan malam, kartu panggilan, takarir, transisi, suara.
python scripts/brosur_susun.py <folder render> <pemandangan.png> <suara.wav> <keluaran.mp4> [mulai] [selesai]"""
import sys, os, re, glob, json, math, subprocess, numpy as np
from multiprocessing import Pool
from PIL import ImageChops, Image, ImageDraw, ImageFont, ImageFilter
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); D = sys.argv[1]; W, H, FPS, N = 1080, 1920, 30, 4153
src = open(f'{A}/blender/brosur_gerak.py').read(); exec(src[src.index('SHOT = dict('):src.index('\n', src.index('SHOT = dict('))]); PIN, AKHIR = .6, 4153; exec(src[src.index('KOTAK = dict('):src.index('RG.SHOT')])
KAL = json.load(open(f'{A}/src/brosur/kalimat.json')); S, pi = math.sin, math.pi
io = lambda x: (lambda u: u*u*(3-2*u))(min(1, max(0, x))); seg = lambda t, a, d: min(1, max(0, (t-a)/d)); lerp = lambda a, b, u: a+(b-a)*u
URUT = list(SHOT); _c = {}
def simpan(k, f, n=6):
    if k not in _c:
        while len(_c) > n: _c.pop(next(iter(_c)))
        _c[k] = f()
    return _c[k]
def tajam(im): return im.resize((W, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.5, 55, 2))
def dasar(n, t, ls): return simpan((n, ls), lambda: Image.open(f'{D}/{n}/latar_{ls}.png' if ls else f'{D}/{n}/penuh.png').convert('RGB'))
def potongan(n, f, mode='RGB', g=38):
    F = [p for p in glob.glob(f'{D}/{n}/{f:04d}_*.png') if '.tmp' not in os.path.basename(p)]; assert F or os.path.exists(f'{D}/{n}/{f:04d}.ok'), (n, f); ls = fase(n, f/30)
    im = dasar(n, f/30, ls).copy() if n not in BENING else None
    for p in sorted(F):
        x, y = map(int, re.findall(r'_(\d+)_(\d+)\.png', p)[0]); q = Image.open(p).convert(mode)
        if im is None: im = Image.new('RGBA', (810, 1440)); im.paste(q, (x, y)); continue
        w, h = q.size; w0, h0 = im.size; a, b = np.arange(w), np.arange(h); gg = g if ls else 14; i = np.minimum(a/gg if x > 0 else 9e9, a[::-1]/gg if x+w < w0 else 9e9)*np.ones(w); j = np.minimum(b/gg if y > 0 else 9e9, b[::-1]/gg if y+h < h0 else 9e9)*np.ones(h); im.paste(q, (x, y), Image.fromarray((np.clip(np.minimum(i[None], j[:, None]), 0, 1)*255).astype('u1')))
    return im
MOB = dict(c9=(2.0, 1376, .86), b10=(2.0, 1608, .96))                     # skala pemandangan, baris tepi jauh aspal, batas bawah potongan
def pandang(n, t):
    """pemandangan siang digelapkan menjadi malam, bergeser di belakang mobil"""
    kp, tepi, _ = MOB[n]; hh = int(960*kp)
    def buat(): p = Image.open(sys.argv[2]).convert('RGB').resize((int(6400*kp), hh), Image.BICUBIC).filter(ImageFilter.GaussianBlur(3*kp-3)); a = np.asarray(p, 'f4')/255; gr = a.mean(2, keepdims=True); a = (.45*gr+.55*a)**1.5*np.array([44, 66, 112], 'f4')+np.array([5, 11, 28], 'f4'); return Image.fromarray(a.clip(0, 255).astype('u1'))
    p = simpan(('pem', n), buat); x0 = int((300+(t-76.8)*330*kp) % (p.width-W-40)); c = p.crop((x0, 0, x0+W, hh)); y = tepi-int(868*kp); im = Image.new('RGB', (W, H))
    if y > 0: im.paste(c.crop((0, 0, W, 1)).resize((W, y+1)), (0, 0))
    im.paste(c, (0, y)); lg = simpan(('langit', n), lambda: bintang(n)); return ImageChops.lighter(im, lg)
def bintang(n):
    L = Image.new('RGB', (W, H)); d = ImageDraw.Draw(L); R = np.random.default_rng(3)
    for _ in range(70): x, y, r, v = R.uniform(0, W), R.uniform(0, 520), R.uniform(1, 2.6), int(R.uniform(90, 210)); d.ellipse((x-r, y-r, x+r, y+r), fill=(v, v, min(255, v+25)))
    g = Image.new('RGB', (W, H)); ImageDraw.Draw(g).ellipse((640, 90, 980, 430), fill=(60, 78, 120)); L = ImageChops.lighter(L, g.filter(ImageFilter.GaussianBlur(60))); d = ImageDraw.Draw(L); d.ellipse((740, 190, 880, 330), fill=(246, 246, 236)); d.ellipse((768, 214, 804, 250), fill=(214, 217, 220)); d.ellipse((822, 262, 850, 290), fill=(218, 221, 224)); return L
def mobil_jalan(n, f):
    c = potongan(n, f, 'RGBA').resize((W, H), Image.LANCZOS); y = int(MOB[n][2]*H)-6; c.paste(c.crop((0, y-6, W, y)).resize((9, 1), Image.BOX).resize((W, H-y), Image.BICUBIC), (0, y)); return c
# ---------------------------------------------------------------- efek 2D
rg = np.random.default_rng(3); TT = [(rg.uniform(0, W), rg.uniform(0, 1), rg.uniform(.6, 1.4), rg.uniform(26, 60)) for _ in range(230)]
def hujan(im, t, g):
    L = Image.new('L', (W, H)); d = ImageDraw.Draw(L)
    for x, p, v, l in TT:
        y = ((p+t*v*1.15) % 1)*(H+120)-60; xx = (x-y*.10) % W; d.line((xx, y, xx-l*.10, y+l), fill=int(105*g*min(1, v)), width=2 if v > 1 else 1)
    for i in range(38):
        q = (t*2.2+i*.37) % 1; sd = (i*7919+int(t*2.2+i*.37)*104729) % 99991; x = sd % W; y = 1330+(sd//7) % 420; r = 3+13*q; d.ellipse((x-r, y-r*.3, x+r, y+r*.3), outline=int(110*g*(1-q)))
    im.paste((205, 222, 250), (0, 0), L)
def lembut_(r, seed):
    a = np.random.default_rng(seed).random((r, r*2)); return Image.fromarray((a*255).astype('u1')).resize((W*2, 700), Image.BICUBIC).filter(ImageFilter.GaussianBlur(30))
def kab_(): a = np.asarray(lembut_(5, 8), 'f4')/255; q = np.percentile(a, [25, 97]); return .10+.62*((a-q[0])/(q[1]-q[0])).clip(0, 1)
def mulus_(m): w = np.linspace(0, 1, W, dtype='f4')[None]; q = m[:, :W]*w+m[:, W:2*W]*(1-w); return np.concatenate((q, q), 1)      # pola menyambung tiap lebar layar
def kabut(im, t, g, y=1080):
    m = simpan('kabut', lambda: mulus_(kab_())*np.sin(np.linspace(0, pi, 700))[:, None]**1.5); x = int((t*22) % W); a = Image.fromarray((m[:, x:x+W]*255*g).clip(0, 255).astype('u1')); im.paste((150, 176, 224), (0, y), a)
def uap(im, t, x, y, s=1, g=.5):
    b = int(150*s); L = Image.new('L', (b*2, b*3)); d = ImageDraw.Draw(L)
    for i in range(7): u = (t*.38+i/7) % 1; r = (14+46*u)*s; cx = b+26*s*S(2*pi*(u*1.1+i*.31)); cy = b*3-20*s-u*b*2.5; d.ellipse((cx-r, cy-r, cx+r, cy+r), fill=int(255*g*S(pi*u)*.5))
    im.paste((255, 246, 232), (int(x-b), int(y-b*3)), L.filter(ImageFilter.GaussianBlur(15*s)))
def cahaya(im, x, y, r, warna, g):
    m = simpan(('sinar', r), lambda: (np.exp(-((np.arange(-r, r)[None]/r*2.1)**2+(np.arange(-r, r)[:, None]/r*2.1)**2))), 30); im.paste(warna, (int(x-r), int(y-r)), Image.fromarray((m*255*g).astype('u1')))
VG = None
def tepi_gelap(im, g):
    global VG
    if VG is None: y, x = np.mgrid[0:H, 0:W]; VG = np.clip((((x/W-.5)/.62)**2+((y/H-.5)/.66)**2)-.45, 0, 1)
    im.paste((3, 6, 18), (0, 0), Image.fromarray((VG*255*g).astype('u1')))
def warnai(im, m, c):
    a = np.asarray(im, 'f4')*np.array(m, 'f4')+np.array(c, 'f4'); return Image.fromarray(a.clip(0, 255).astype('u1'))
def Z(im, z, cx=.5, cy=.5):
    w, h = W/z, H/z; x, y = (W-w)*cx, (H-h)*cy; return im.transform((W, H), Image.AFFINE, (1/z, 0, x, 0, 1/z, y), Image.BICUBIC)
FT = lambda s, b='Montserrat': ImageFont.truetype(FONT, s)
FONT = f'{A}/blender/fonts/Inter-Black.ttf' if os.path.exists(f'{A}/blender/fonts/Inter-Black.ttf') else sorted(glob.glob(f'{A}/blender/fonts/*.ttf'))[0]
def panggilan(im, t):
    """kartu 99 panggilan tak terjawab"""
    u = io(seg(t, 113.3, .35))*(1-io(seg(t, 117.5, .35)))
    if u <= 0: return
    L = Image.new('RGBA', (860, 250)); d = ImageDraw.Draw(L); n = int(round(lerp(1, 99, io(seg(t, 113.5, 1.7))))); d.rounded_rectangle((0, 0, 859, 249), 56, fill=(245, 247, 251, 245)); d.ellipse((38, 45, 198, 205), fill=(226, 48, 58)); d.arc((78, 85, 158, 165), 200, 340, fill='white', width=20); [d.rounded_rectangle((x, 108, x+34, 140), 9, fill='white') for x in (68, 134)]
    d.text((232, 42), f'{n} panggilan', font=FT(76), fill=(24, 27, 38)); d.text((234, 142), 'tak terjawab', font=FT(48), fill=(200, 44, 54)); L.putalpha(L.getchannel('A').point(lambda v: int(v*u))); im.paste(L, (110+int(5*S(2*pi*9*t)*(t % 1 < .62)), int(255-40*(1-u))), L)
MALAM = ('b1', 'b4', 'b5', 'b7', 'b8', 'b9', 'b11')
ZOOM = dict(b1=(1, 1.10, .5, .6), b2=(1, 1.05, .5, .55), b3=(1, 1.06, .4, .6), b4=(1, 1.10, .5, .55), b5=(1.0, 1.14, .62, .58), b7=(1.0, 1.16, .70, .62), b8=(1.0, 1.10, .55, .52), b9=(1, 1.03, .5, .6), c9=(1, 1.10, .5, .6), m10=(1.0, 1.12, .5, .5), b10=(1, 1.08, .45, .45), b11=(1, 1.05, .5, .6), b12=(1, 1.05, .5, .55), b13=(1, 1.08, .6, .42), b14=(1, 1.06, .5, .55), b15=(1, 1.06, .5, .55), b16=(1, 1.14, .22, .66))
def adegan(n, f):
    t = f/30; a, b = SHOT[n]; u = seg(t, a-.3, b-a+.6)
    if n in BENING: im = pandang(n, t); c = mobil_jalan(n, f); im.paste(c, (0, 0), c); im = im.filter(ImageFilter.UnsharpMask(1.5, 40, 2)); tepi_gelap(im, .5)
    else: im = tajam(potongan(n, f))
    if n in MALAM:
        g = dict(b8=1.0, b7=.85, b1=.85, b4=.85).get(n, .75); kabut(im, t, g, dict(b5=1180, b9=1000).get(n, 1000)); kabut(im, t*1.7+31, g*.7, 1230); q = .55
        if n == 'b5' and t > 47.6: e = io(seg(t, 47.8, 1.2)); im = warnai(im, (1-.14*e, 1-.05*e, 1+.10*e), (0, 0, 5*e)); q += .15*e
        if n == 'b7' and t > 60.9 or n == 'b8': q = .66+.10*max(0, S(2*pi*1.25*t))**4
        tepi_gelap(im, q)
    if n == 'm10': tepi_gelap(im, .6)
    if n == 'b13': im = warnai(im, (1.12, 1.10, 1.06), (3, 4, 6)); (t % 1) < .62 and t < 117.8 and cahaya(im, 860, 1230, 260, (190, 225, 255), .22); tepi_gelap(im, .45)
    z0, z1, cx, cy = ZOOM[n]; im = Z(im, lerp(z0, z1, u*.6+.4*io(u)), cx, cy); n == 'b13' and panggilan(im, t); return im
# ---------------------------------------------------------------- takarir
GN = {'dio': 'Dio', 'rt.': 'RT.', 'spv': 'SPV', 'jl.': 'Jl.'}
def bagi():
    O = []
    for k in KAL:
        ws = k['kata']; grp = []; n = 0
        for i, w in enumerate(ws):
            grp.append(w); n += len(w['t'])+1; sisa = len(' '.join(v['t'] for v in ws[i+1:]))
            if i == len(ws)-1 or (n >= 9 and w['t'][-1] in ',.') or w['t'].lower() not in ('spv', 'test', 'satu') and (n >= 20 and sisa > 7 or n >= 27): O.append([grp[0]['a'], grp[-1]['b'], ' '.join(v['t'] for v in grp)]); grp = []; n = 0
    for i, o in enumerate(O): o[1] = min(o[1]+.45, O[i+1][0] if i+1 < len(O) else 138.4); o[0] -= .04
    return O
TK = bagi(); POKOK = ('lari.', 'seratus brosur', 'gorengan', 'dingin', 'batu nisan', 'pocong sudah', 'sabuk pengaman', 'kebagian', 'panggilan', 'depan rumah', 'bukan nomornya', 'terima kasih')
def takarir(im, t):
    o = next((o for o in TK if o[0] <= t < o[1]), None)
    if not o: return
    def buat():
        x = o[2]; f = FT(62); L = Image.new('RGBA', (W, 230)); d = ImageDraw.Draw(L); kt = x.split(' '); br = [x]
        if d.textlength(x, font=f) > 940: m = min(range(1, len(kt)), key=lambda i: abs(len(' '.join(kt[:i]))-len(' '.join(kt[i:])))); br = [' '.join(kt[:m]), ' '.join(kt[m:])]
        kn = any(p in x.lower() for p in POKOK)
        for i, b in enumerate(br): d.text((W/2, (115 if len(br) == 1 else 70+88*i)), b, font=f, anchor='mm', fill=(255, 214, 64) if kn else 'white', stroke_width=9, stroke_fill=(14, 16, 28))
        return L
    L = simpan(('tk', o[0]), buat, 60); u = io(seg(t, o[0], .13)); s = .92+.08*u; k = L.resize((int(W*s), int(230*s)), Image.BICUBIC) if u < 1 else L
    if u < 1: k.putalpha(k.getchannel('A').point(lambda v: int(v*u)))
    im.paste(k, (int(W/2-k.width/2), int(1668-k.height/2)), k)
def frame(f):
    t = f/30; L = [n for n in URUT if rentang(n)[0] <= f < rentang(n)[1]]; im = adegan(L[0], f)
    if len(L) > 1: q = SHOT[L[1]][0]; im = Image.blend(im, adegan(L[1], f), io(seg(t, q-PIN/2, PIN)))
    if t < .5: im = warnai(im, (.55+.9*t,)*3, (0, 0, 0))
    if t > 137.95: im = warnai(im, (1-.35*seg(t, 137.95, .4),)*3, (0, 0, 0))
    takarir(im, t); return im
def bagian(a):
    i, x, y = a; fn = f'{sys.argv[4]}.{i:02d}.mp4'; p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:v', 'libx264', '-threads', '1', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', fn], stdin=subprocess.PIPE)
    for f in range(x, y): p.stdin.write(frame(f).tobytes())
    p.stdin.close(); assert p.wait() == 0; return fn
if __name__ == '__main__':
    a = int(sys.argv[5]) if len(sys.argv) > 5 else 0; b = int(sys.argv[6]) if len(sys.argv) > 6 else N; n = max(4, min(16, (b-a)//60)); q = [round(a+(b-a)*i/n) for i in range(n+1)]
    with Pool(4) as P: F = P.map(bagian, [(i, q[i], q[i+1]) for i in range(n)], 1)
    dt = sys.argv[4]+'.txt'; open(dt, 'w').write(''.join(f"file '{os.path.abspath(x)}'\n" for x in F)); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', dt, '-ss', str(a/30), '-i', sys.argv[3], '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', str((b-a)/30), '-movflags', '+faststart', sys.argv[4]], check=True); [os.remove(x) for x in F+[dt]]
