"""Gambar untuk dealer_imbon.py: poster promo, spanduk, umbul-umbul. Mobilnya dirender dari mobil_*.py proyek ini.
python dealer_imbon_aset.py mobil|susun      hasil di blender/tex_imbon/ (jalankan 'mobil' dulu, lalu 'susun')"""
import sys, os, re; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); T = HERE+'/tex_imbon/'; os.makedirs(T, exist_ok=True)
def mobil():
    from lib import reset, stage, camera, render, bpy
    for nm, col, az, el, w in (('rocky', None, 38, 6, 1300), ('sigra', None, 40, 5, 1300), ('ayla', None, -38, 5, 1100)):
        reset(); stage('#FFFFFF', power=2.2, fill=.9); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.type == 'MESH']
        M = __import__('mobil_'+nm); getattr(M, nm)((0, 0, 0), -90 if az > 0 else -90, 1, lights=.6)
        l = bpy.data.lights.new('a', 'AREA'); l.energy = 260; l.size = 4; o = bpy.data.objects.new('a', l); bpy.context.scene.collection.objects.link(o); o.location = (0, -5, 5); o.rotation_euler = (.75, 0, 0)
        s = bpy.context.scene; s.render.film_transparent = True; s.render.image_settings.color_mode = 'RGBA'; camera((0, 0, .78), 11, az, el, 62); s.camera.data.sensor_fit = 'HORIZONTAL'; s.camera.data.sensor_width = 36; render(T+f'raw_{nm}.png', w, w*6//10, 40)
def logo_poligon(langkah=8):
    """jalur logo resmi (daihatsu-logo.svg) -> [(kelas, [cincin, ...])]"""
    s = open(HERE+'/daihatsu-logo.svg').read(); out = []
    for k, d in re.findall(r'<path class="(st\d)" d="([^"]+)"', s):
        if k == 'st2': continue
        tk = re.findall(r'[A-Za-z]|-?(?:\d+\.\d*|\.\d+|\d+)', re.sub(r'(\.\d+)(?=\.)', r'\1 ', d)); i = 0; x = y = 0; R = []; P = []; c = None
        def amb(n):
            nonlocal i; v = [float(q) for q in tk[i:i+n]]; i += n; return v
        while i < len(tk):
            if tk[i].isalpha(): c = tk[i]; i += 1
            if c in 'zZ':
                if P: R.append(P); x, y = P[0]
                P = []; continue
            r = c.islower(); C_ = c.upper(); ox, oy = (x, y) if r else (0, 0)
            if C_ == 'M': a, b = amb(2); x, y = ox+a, oy+b; P = [(x, y)]; c = 'l' if r else 'L'
            elif C_ == 'L': a, b = amb(2); x, y = ox+a, oy+b; P.append((x, y))
            elif C_ == 'H': x = ox+amb(1)[0]; P.append((x, y))
            elif C_ == 'V': y = oy+amb(1)[0]; P.append((x, y))
            elif C_ in 'CS':
                v = amb(6 if C_ == 'C' else 4)
                if C_ == 'S': v = [x-ox, y-oy]+v
                q = [(x, y)]+[(ox+v[j], oy+v[j+1]) for j in (0, 2, 4)]
                for j in range(1, langkah+1): t = j/langkah; w = ((1-t)**3, 3*t*(1-t)**2, 3*t*t*(1-t), t**3); P.append(tuple(sum(a*b[e] for a, b in zip(w, q)) for e in (0, 1)))
                x, y = q[3]
            else: raise ValueError(c)
        if P: R.append(P)
        bersih = []
        for P in R:
            Q = [p for a, p in enumerate(P) if a == 0 or abs(p[0]-P[a-1][0])+abs(p[1]-P[a-1][1]) > 1e-4]
            if abs(Q[0][0]-Q[-1][0])+abs(Q[0][1]-Q[-1][1]) < .02: Q.pop()
            if len(Q) > 2: bersih.append(Q)
        out.append((k, bersih))
    return out
def susun():
    from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
    F = lambda s, w=900: ImageFont.truetype(f'{HERE}/fonts/Inter-{w}.ttf', s); L = logo_poligon(16)
    def gambar_logo(tinggi, kata, emblem, warna, kotak=None):
        """emblem dan/atau kata DAIHATSU, latar tembus"""
        x0, x1 = (4.3 if emblem else 147, 390 if kata else 123.3); y0, y1 = (4.4, 74.4) if emblem else (19.5, 58.5); k = tinggi/(y1-y0)*3; W, H = int((x1-x0)*k), int((y1-y0)*k); im = Image.new('RGBA', (W, H), (*warna, 0)); pt = lambda P: [((x-x0)*k, (y-y0)*k) for x, y in P]
        def cetak(R, c):
            m = Image.new('L', (W, H), 0)
            for P in R: q = Image.new('L', (W, H), 0); ImageDraw.Draw(q).polygon(pt(P), fill=255); m = ImageChops.difference(m, q)
            im.paste(Image.new('RGBA', (W, H), (*c, 255)), (0, 0), m)
        if emblem and kotak: ImageDraw.Draw(im).rectangle([0, 0, (123.3-x0)*k, H], fill=(*kotak, 255))
        for c, R in L:
            if c == 'st0' and kata: cetak(R, warna)
            if c == 'st1' and emblem: cetak(R, (255, 255, 255) if kotak else warna)
        return im.resize((W//3, H//3), Image.LANCZOS)
    def grad(w, h, a, b, miring=.35):
        im = Image.new('RGB', (w, h)); p = im.load(); 
        import numpy as np
        y, x = np.mgrid[0:h, 0:w]; u = np.clip(y/h*(1-miring)+x/w*miring, 0, 1)[..., None]; return Image.fromarray((np.array(a)*(1-u)+np.array(b)*u).astype('uint8'))
    def tempel(im, o, xy, tengah=True): im.paste(o, (int(xy[0]-(o.width/2 if tengah else 0)), int(xy[1]-(o.height/2 if tengah else 0))), o)
    def mobil_(nm, lebar):
        o = Image.open(T+f'raw_{nm}.png').convert('RGBA'); o = o.crop(o.getbbox()); return o.resize((lebar, o.height*lebar//o.width), Image.LANCZOS)
    def berbayang(im, o, xy):
        D = Image.new('L', im.size, 0); ImageDraw.Draw(D).ellipse([xy[0]-o.width*.47, xy[1]+o.height*.36, xy[0]+o.width*.47, xy[1]+o.height*.54], fill=150); im.paste((8, 10, 16), (0, 0), D.filter(ImageFilter.GaussianBlur(14))); tempel(im, o, xy)
    ME, PU = (218, 14, 34), (255, 255, 255)
    # poster tegak Rocky 1:1.33
    W, H = 1020, 1360; im = grad(W, H, (28, 32, 44), (12, 14, 20)); d = ImageDraw.Draw(im); d.polygon([(0, 690), (W, 430), (W, 1010), (0, 1150)], fill=ME); d.polygon([(0, 640), (W, 380), (W, 404), (0, 668)], fill=PU)
    tempel(im, gambar_logo(88, True, True, PU, ME), (W/2, 95)); d.text((W/2, 262), 'ROCKY', font=F(228), fill=PU, anchor='mm'); d.text((400, 398), 'GAGAH DI SEGALA JALAN', font=F(48, 800), fill=(255, 205, 40), anchor='mm'); berbayang(im, mobil_('rocky', 940), (W/2, 800))
    d.rounded_rectangle([90, 1140, W-90, 1286], 34, fill=(255, 205, 40)); d.text((W/2, 1213), 'YUK, TES DRIVE!', font=F(92), fill=(20, 22, 30), anchor='mm'); im.save(T+'poster_rocky.png')
    # spanduk besar 3:2
    W, H = 1800, 1200; im = grad(W, H, (246, 249, 252), (196, 214, 234)); d = ImageDraw.Draw(im); d.polygon([(0, 0), (W, 0), (W, 330), (0, 430)], fill=ME); d.polygon([(0, 440), (W, 340), (W, 356), (0, 456)], fill=(20, 60, 130)); d.polygon([(0, 1010), (W, 960), (W, H), (0, H)], fill=(20, 60, 130))
    d.text((70, 200), 'JALAN BARENG', font=F(150), fill=PU, anchor='lm'); d.text((70, 330), 'KELUARGA', font=F(110), fill=(255, 214, 60), anchor='lm'); tempel(im, gambar_logo(150, False, True, PU, (170, 6, 22)), (W-210, 150))
    berbayang(im, mobil_('ayla', 760), (1330, 700)); berbayang(im, mobil_('sigra', 1080), (640, 735)); d.text((W/2, 1098), 'SIGRA & AYLA  ·  MINGGU TETAP BUKA', font=F(84), fill=PU, anchor='mm'); im.save(T+'spanduk_promo.png')
    # umbul-umbul 1:3,4
    for nm, a, b, c, kt in (('merah', (226, 18, 40), (196, 8, 26), PU, None), ('putih', (250, 251, 252), (232, 236, 240), ME, ME)):
        W, H = 300, 1020; im = grad(W, H, a, b, 0); d = ImageDraw.Draw(im); tempel(im, gambar_logo(118, False, True, PU if kt else c, kt), (W/2, 130)); o = gambar_logo(118, True, False, c).rotate(90, expand=True, resample=Image.BICUBIC); tempel(im, o, (W/2, 590)); d.rectangle([0, H-34, W, H], fill=c); im.save(T+f'umbul_{nm}.png')
if __name__ == '__main__': [dict(mobil=mobil, susun=susun)[a]() for a in sys.argv[1:]]
