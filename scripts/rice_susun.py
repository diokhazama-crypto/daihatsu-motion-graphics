"""Menyusun video "Rice Cooker" dari potongan gambar: tempel potongan di latar, geseran kamera pelan, hujan, kabut, uap, takarir, transisi halus, suara.
python scripts/rice_susun.py <folder render> <pemandangan.png> <suara.wav> <keluaran.mp4> [mulai] [selesai]"""
import sys, os, re, glob, json, math, subprocess, numpy as np
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont, ImageFilter
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); D = sys.argv[1]; W, H, FPS, N = 1080, 1920, 30, 3516
src = open(f'{A}/blender/rice_gerak.py').read(); exec(src[src.index('FPS, PIN'):src.index('def hd(')]); exec(src[src.index('def fase('):src.index('TEPI = ')])
KAL = json.load(open(f'{A}/src/rice/kalimat.json')); S, pi = math.sin, math.pi
io = lambda x: (lambda u: u*u*(3-2*u))(min(1, max(0, x))); seg = lambda t, a, d: min(1, max(0, (t-a)/d)); lerp = lambda a, b, u: a+(b-a)*u
URUT = list(SHOT); _c = {}
def simpan(k, f, n=6):
    if k not in _c:
        while len(_c) > n: _c.pop(next(iter(_c)))
        _c[k] = f()
    return _c[k]
def tajam(im): return im.resize((W, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.5, 55, 2))
def dasar(n, t, ls):
    """gambar di luar potongan; saat cahaya berubah, dicampur halus antara dua latar"""
    B = lambda k: simpan((n, k), lambda: Image.open(f'{D}/{n}/latar_{k}.png' if k else f'{D}/{n}/penuh.png').convert('RGB'))
    if ls: return B(ls)
    c = dict(s4=[(26.7, .7, None, 'b'), (29.4, .5, 'b', 'c')], s2=[(12.95, .04, 'a', 'b')], s16=[(107, .1, 'a', 'a'), (111.75, .55, 'b', 'c'), (115.15, .16, 'c', 'd')]).get(n)
    if not c: return B(None)
    a, d, x, y = [q for q in c if q[0]-.3 <= t or q is c[0]][-1]; u = io(seg(t, a, d)); return B(x) if u <= 0 else B(y) if u >= 1 else Image.blend(B(x), B(y), u)
def potongan(n, f, mode='RGB', g=38):
    F = [p for p in glob.glob(f'{D}/{n}/{f:04d}_*.png') if '.tmp' not in os.path.basename(p)]; assert F, (n, f); ls = fase(n, f/30)
    im = dasar(n, f/30, ls).copy() if n != 's8' else None
    for p in sorted(F):
        x, y = map(int, re.findall(r'_(\d+)_(\d+)\.png', p)[0]); q = Image.open(p).convert(mode)
        if im is None: im = Image.new('RGBA', (864, 1536)); im.paste(q, (x, y)); continue
        w, h = q.size; w0, h0 = im.size; a, b = np.arange(w), np.arange(h); gg = g if ls else 14; i = np.minimum(a/gg if x > 0 else 9e9, a[::-1]/gg if x+w < w0 else 9e9)*np.ones(w); j = np.minimum(b/gg if y > 0 else 9e9, b[::-1]/gg if y+h < h0 else 9e9)*np.ones(h); im.paste(q, (x, y), Image.fromarray((np.clip(np.minimum(i[None], j[:, None]), 0, 1)*255).astype('u1')))
    return im
TEPI_JALAN = 1362                                                       # baris tepi jauh aspal pada gambar mobil
def pandang(t):
    """pemandangan bergeser di belakang mobil"""
    kp = 1.6; p = simpan('pem', lambda: Image.open(sys.argv[2]).convert('RGB').resize((int(6400*kp), int(960*kp)), Image.LANCZOS)); u = seg(t, 42.4, 7.9); x0 = int(lerp(700, 6400*kp-W-1000, u)); hh = p.height; dsr = int(868*kp); c = p.crop((x0-12, 0, x0+W+12, hh)); a = np.asarray(c, 'f4'); k = 13; cs = np.cumsum(np.pad(a, ((0, 0), (k, 0), (0, 0))), 1); a = (cs[:, k:]-cs[:, :-k])/k; c = Image.fromarray(a.astype('u1')).crop((12, 0, W+12, hh)); y = TEPI_JALAN-dsr; im = Image.new('RGB', (W, H)); im.paste(c.crop((0, 0, W, 1)).resize((W, max(1, y+1))), (0, 0)); im.paste(c, (0, y)); return im
def mobil_jalan(sf):
    """lapisan mobil dan aspal; aspal diteruskan sampai bawah layar"""
    c = potongan('s8', sf, 'RGBA').resize((W, H), Image.LANCZOS); y = int(.86*H)-6; c.paste(c.crop((0, y-6, W, y)).resize((9, 1), Image.BOX).resize((W, H-y), Image.BICUBIC), (0, y)); return c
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
def kabut(im, t, g, y=1080):
    m = simpan('kabut', lambda: (np.asarray(lembut_(5, 8), 'f4')/255-.35).clip(0, 1)*np.sin(np.linspace(0, pi, 700))[:, None]**1.5); x = int((t*22) % W); a = Image.fromarray((m[:, x:x+W]*255*g).clip(0, 255).astype('u1')); im.paste((150, 176, 224), (0, y), a)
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
KIL = [(.8, .55), (8.1, .75), (17.4, .40), (34.3, .30)]                 # kilat jauh, redup dan lembut
def kilat(t): return sum(g*math.exp(-((t-a-.10)/.09)**2)+.5*g*math.exp(-((t-a-.42)/.16)**2) for a, g in KIL)
FT = lambda s, b='Montserrat': ImageFont.truetype(FONT, s)
FONT = f'{A}/blender/fonts/Inter-Black.ttf' if os.path.exists(f'{A}/blender/fonts/Inter-Black.ttf') else sorted(glob.glob(f'{A}/blender/fonts/*.ttf'))[0]
def ikon_hati(d, x, y, s, c): d.ellipse((x-s, y-s*.8, x, y+s*.2), fill=c); d.ellipse((x, y-s*.8, x+s, y+s*.2), fill=c); d.polygon([(x-s*.93, y-.02*s), (x+s*.93, y-.02*s), (x, y+s*.95)], fill=c)
def foto(): return simpan('foto', lambda: tajam(potongan('s11', sumber('s11', 2436))), 40)
def sebar(t):
    """foto serah terima menyebar di ponsel"""
    im = simpan('dasar_hp', lambda: Image.fromarray(np.repeat(np.linspace((255, 196, 92), (240, 96, 88), H)[:, None], W, 1).astype('u1')), 40).copy(); u = t-82.4; F = foto(); d = ImageDraw.Draw(im)
    for i in range(10):
        q = io(seg(u, .25+.13*i, .5)); a = i*2*pi/10+.12*u; r = 300+330*q; x, y = W/2+r*math.cos(a)*.98, 900+r*S(a)*1.25; s = .16*q
        if q > .02: k = F.crop((40, 560, 1040, 1660)).resize((max(2, int(1000*s)), max(2, int(1100*s)))); b = Image.new('RGBA', (k.width+16, k.height+16), 'white'); b.paste(k, (8, 8)); b = b.rotate(9*S(i*2.1)+2*S(2*u+i), expand=True, resample=Image.BICUBIC); im.paste(b, (int(x-b.width/2), int(y-b.height/2)), b)
    p = io(seg(u, -.2, .5)); s = .93+.07*p; b = Image.new('RGBA', (640, 1180)); q = ImageDraw.Draw(b); q.rounded_rectangle((0, 0, 639, 1179), 74, fill=(20, 22, 28)); q.rounded_rectangle((20, 20, 619, 1159), 56, fill='white'); q.ellipse((52, 66, 122, 136), fill=(211, 32, 44)); q.text((142, 74), 'Serah Terima', font=FT(38), fill=(25, 27, 34)); q.text((142, 118), 'baru saja', font=FT(24), fill=(130, 134, 142)); b.paste(F.crop((20, 560, 1060, 1640)).resize((600, 623), Image.LANCZOS), (20, 165))
    ps = 1+.18*abs(S(2*pi*1.2*u))*math.exp(-1.0*max(0, u-.4)); ikon_hati(q, 90, 856, 34*ps, (226, 44, 62)); jm = int(20000*io(seg(u, .3, 1.5))); q.text((142, 832), f'{jm:,}'.replace(',', '.')+' suka', font=FT(38), fill=(25, 27, 34)); q.text((52, 922), 'Beli mobil, bonusnya lengkap!', font=FT(33), fill=(25, 27, 34)); [q.rounded_rectangle((52, 990+44*i, 52+w, 1010+44*i), 10, fill=(226, 229, 234)) for i, w in enumerate((470, 390, 300))]
    b = b.resize((int(640*s), int(1180*s)), Image.LANCZOS); im.paste(b, (int(W/2-b.width/2), int(300+590-b.height/2)), b)
    for i in range(9):
        q = (u*.42+i*.137) % 1; g = S(pi*q); d = ImageDraw.Draw(im); g > .15 and ikon_hati(d, (70 if i % 2 else W-70)+(1 if i % 2 else -1)*110*((i*.37) % 1)+16*S(5*q+i), 1700-1300*q, 26*g, (255, 255, 255) if i % 2 else (226, 44, 62))
    return im
def adegan(n, f):
    t = f/30; sf = sumber(n, f); a, b = SHOT[n]; u = seg(t, a-.3, b-a+.6)
    if n == 's8': c = simpan(('s8', sf), lambda: mobil_jalan(sf), 40); im = pandang(t); im.paste(c, (0, 0), c); im = im.filter(ImageFilter.UnsharpMask(1.5, 40, 2)); e = seg(t, 42.4, 3.0); im = warnai(im, (lerp(.98, 1, e), lerp(.84, 1, e), lerp(.80, 1, e)), (lerp(16, 0, e), lerp(4, 0, e), 0)); return Z(im, lerp(1, 1.75, io(seg(t, 47.6, 2.5))), .22, .64)
    if n == 's11' and t >= 82.1:
        q = io(seg(t, 82.1, .6))
        if q >= 1: return sebar(t)
    im = tajam(potongan(n, sf))
    if n in ('s1', 's5'): cahaya(im, 545, 1205, 300, (255, 176, 84), .16*(1+.15*S(2*pi*t/1.5))); uap(im, t, 525, 1115, .62, .34)
    if n in ('s1', 's2', 's3', 's5'): k = kilat(t); k > .02 and (im := warnai(im, (1+.20*k, 1+.24*k, 1+.34*k), (10*k, 14*k, 26*k)))
    if n in ('s1', 's3', 's5'): hujan(im, t, .8); kabut(im, t, .30, 1250); tepi_gelap(im, .55)
    if n == 's2': q = t % 3; fl = 1-.13*S(pi*seg(q, 2.0, .45))**2-.09*S(pi*seg(q, 2.4, .5))**2; im = warnai(im, (fl, fl, .5+.5*fl), (0, 0, 0)) if fl < 1 else im; hujan(im, t, 1); kabut(im, t, .32, 1180); tepi_gelap(im, .5)
    if n == 's4': e = io(seg(t, 29.3, .6)); g = 1-seg(t, 31.9, .2); g > 0 and (cahaya(im, 600, 1115, 420, (255, 190, 90), (.14+.36*e)*g*(1+.06*S(2*pi*t*.7))), uap(im, t, 605, 1070, .75, .45*g)); im = warnai(im, (1.10, 1.08, 1.05), (4, 4, 5)); t > 32.3 and uap(im, t, 540, 1080, .55, .35*seg(t, 32.3, .4)); tepi_gelap(im, .55)
    if n in ('s6', 's7'): hujan(im, t, .35*(1-seg(t, 36, 2.6))) if t < 38.6 else 0; lg = simpan('fajar', lambda: Image.fromarray((np.repeat((np.exp(-((np.arange(H)-560)/300.)**2)*150)[:, None], W, 1)).astype('u1')), 40); im.paste((255, 160, 120), (0, 0), lg.point(lambda v: int(v*.42))); kabut(im, t, .38, 1230); im = warnai(im, (1.06, 1.03, 1.0), (6, 3, 4))
    if n == 's14': kabut(im, t, .34, 780); uap(im, t, 420, 1330, .5, .3); tepi_gelap(im, .45)
    if n in ('s10', 's13', 's12', 's9'): c = dict(s10=(.18, .52), s13=(.4, .5), s12=(.5, .55), s9=(.5, .55))[n]
    else: c = dict(s1=(.42, .55), s2=(.42, .55), s3=(.42, .55), s4=(.5, .6), s5=(.42, .55), s11=(.5, .6), s14=(.35, .6), s15=(.5, .55), s16=(.45, .6)).get(n, (.5, .5))
    z = dict(s1=(1.0, 1.10), s5=(1.04, 1.12), s2=(1.0, 1.07), s4=(1.0, 1.10), s10=(1.0, 1.09), s6=(1, 1), s7=(1, 1), s16=(1.0, 1.05), s14=(1.10, 1.0)).get(n, (1.0, 1.05)); im = Z(im, lerp(*z, u*.6+.4*io(u)), *c)
    if n == 's16': g = io(seg(t, 112.3, .3))*(1-io(seg(t, 115.1, .12))); g > .01 and cahaya(im, 215, 880, 330, (255, 214, 130), .32*g)
    if n == 's11' and t >= 82.1: im = Image.blend(im, sebar(t), q)
    return im
# ---------------------------------------------------------------- takarir
GN = {'dio': 'Dio', 'rt.': 'RT.', 'spv': 'SPV', 'jl.': 'Jl.'}
def bagi():
    O = []
    for k in KAL:
        ws = k['kata']; grp = []; n = 0
        for i, w in enumerate(ws):
            grp.append(w); n += len(w['t'])+1; sisa = len(' '.join(v['t'] for v in ws[i+1:]))
            if i == len(ws)-1 or (n >= 9 and w['t'][-1] in ',.') or w['t'].lower() != 'rice' and (n >= 20 and sisa > 7 or n >= 27): O.append([grp[0]['a'], grp[-1]['b'], ' '.join(v['t'] for v in grp)]); grp = []; n = 0
    for i, o in enumerate(O): o[1] = min(o[1]+.45, O[i+1][0] if i+1 < len(O) else 117.15); o[0] -= .04
    return O
TK = bagi(); POKOK = ('rice cooker', 'nasi', 'bonus', 'hilang', '20 sales', '20 mobil', 'hajatan', 'pulas', 'berangkat')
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
    if t > 116.75: im = warnai(im, (1-.35*seg(t, 116.75, .4),)*3, (0, 0, 0))
    takarir(im, t); return im
def bagian(a):
    i, x, y = a; fn = f'{sys.argv[4]}.{i:02d}.mp4'; p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:v', 'libx264', '-threads', '1', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', fn], stdin=subprocess.PIPE)
    for f in range(x, y): p.stdin.write(frame(f).tobytes())
    p.stdin.close(); assert p.wait() == 0; return fn
if __name__ == '__main__':
    a = int(sys.argv[5]) if len(sys.argv) > 5 else 0; b = int(sys.argv[6]) if len(sys.argv) > 6 else N; n = max(4, min(16, (b-a)//60)); q = [round(a+(b-a)*i/n) for i in range(n+1)]
    with Pool(4) as P: F = P.map(bagian, [(i, q[i], q[i+1]) for i in range(n)], 1)
    dt = sys.argv[4]+'.txt'; open(dt, 'w').write(''.join(f"file '{os.path.abspath(x)}'\n" for x in F)); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', dt, '-ss', str(a/30), '-i', sys.argv[3], '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', str((b-a)/30), '-movflags', '+faststart', sys.argv[4]], check=True); [os.remove(x) for x in F+[dt]]
