"""Susun video "Baru Satu?!" 12 detik, 1080x1920, 30 fps. python3 baru_satu_susun.py <folder frame> <suara.wav> <keluar.mp4> [folder cuplikan]
Dorongan kamera pelan, perpindahan lingkaran 0,6 detik bertepi lembut, konfeti, dan teks per kata."""
import sys, os, math, random, subprocess, numpy as np; from PIL import Image, ImageDraw, ImageFont
D, WAV, KELUAR = sys.argv[1:4]; W, H, FPS = 1080, 1920, 30; AKAR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); PINDAH = 18
KOTAK = dict(s1=(.10, .36, .92, .90), s2=(0, .38, .72, .90), s3=(.14, .36, .86, .90), s4=(.17, .37, .86, .90)); MULAI = dict(s1=0, s2=90, s3=180, s4=270); PANJANG = dict(s1=108, s2=108, s3=108, s4=90)
KATA = dict(s1=[[('Dio!', .72, 0), ('Mana', 1.20, 0)], [('closing-mu?!', 1.62, 1)]], s2=[[('Siap,', 2.02, 1), ('Pak!', 2.50, 1)]], s3=[[('Saya', .72, 0), ('ambil', 1.12, 0)], [('satu!', 1.54, 1)]], s4=[[('Baru', 1.62, 1), ('satu?!', 2.04, 1)]])
io = lambda x: (lambda x: x*x*(3-2*x))(max(0, min(1, x))); lunak = lambda x: 1-math.exp(-6*x)*math.cos(8.5*x) if x > 0 else 0
F = lambda s: ImageFont.truetype(f'{AKAR}/blender/fonts/Inter-900.ttf', s); FT = F(112)
def kata_gambar(t, k):
    w = int(FT.getlength(t)); im = Image.new('RGBA', (w+60, 190), (0, 0, 0, 0)); ImageDraw.Draw(im).text((30, 95), t, font=FT, anchor='lm', fill='#FFD52E' if k else 'white', stroke_width=12, stroke_fill='#111318'); return im, w
TEKS = {n: [[(*kata_gambar(t, k), a) for t, a, k in b] for b in B] for n, B in KATA.items()}
def label():
    f = ImageFont.truetype(f'{AKAR}/blender/fonts/Inter-800.ttf', 30); a, b = 'Seri Sales', 'Dio Daihatsu'; wa, wb = f.getlength(a), f.getlength(b); im = Image.new('RGBA', (int(wa+wb+76), 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, im.width-1, 59), 14, fill='#14213D'); d.rounded_rectangle((wa+38, 5, im.width-6, 54), 10, fill='#D3122E'); d.text((20, 31), a, font=f, anchor='lm', fill='white'); d.text((wa+38+16, 31), b, font=f, anchor='lm', fill='white'); return im
LABEL = label(); R = random.Random(8); W_ = ('#D3122E', '#F2C21E', '#2F6FD0', '#35A05F', '#F08A1D', '#FFFFFF')
KONFETI = [dict(v=(R.gauss(0, 420), -R.uniform(500, 1500)), c=W_[i % 6], u=R.uniform(15, 26), p=[R.uniform(0, 6.3) for _ in range(3)], w=[R.uniform(3, 9)*R.choice((-1, 1)) for _ in range(2)], j=R.uniform(170, 330), sisi=R.choice((-1, 1))) for i in range(120)]
def konfeti(im, t):
    """dua semburan dari pinggir bawah tengah, lalu melayang turun"""
    if t <= 0: return
    im2 = Image.new('RGBA', (W*2, H*2), (0, 0, 0, 0)); d = ImageDraw.Draw(im2)
    for k in KONFETI:
        h = 1-math.exp(-2.6*t); x = W/2+k['sisi']*330+(k['v'][0]-k['sisi']*160)*h/1.5+26*math.sin(3*t+k['p'][2])*min(1, t); y = 1000+k['v'][1]*h/1.35+k['j']*t*(1-math.exp(-1.6*t)); a = k['p'][0]+k['w'][0]*t; q = math.cos(k['p'][1]+k['w'][1]*t); u = k['u']*min(1, t*8)
        P = [(x+u*(dx*math.cos(a)-dy*.62*q*math.sin(a)), y+u*(dx*math.sin(a)+dy*.62*q*math.cos(a))) for dx, dy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; d.polygon([(2*px, 2*py) for px, py in P], fill=k['c'])
    im2 = im2.resize((W, H), Image.BOX); im.paste(im2, (0, 0), im2)
LATAR, TOPENG = {}, {}
def adegan(n, f):
    """satu adegan pada frame lokal f"""
    x0, y0, x1, y1 = KOTAK[n]
    if n not in LATAR: LATAR[n] = Image.open(f'{D}/{n}/latar.png').convert('RGB')
    p = Image.open(f'{D}/{n}/{f:04d}.png').convert('RGB'); o = (int(x0*W+.5), int(y0*H+.5))
    if n not in TOPENG:
        w, h = p.size; g = 26; a = np.minimum(np.arange(w), np.arange(w)[::-1])/g if x0 > 0 else np.arange(w)[::-1]/g; b = np.minimum(np.arange(h), np.arange(h)[::-1])/g; TOPENG[n] = Image.fromarray((np.clip(np.minimum(a[None], b[:, None]), 0, 1)*255).astype('u1'))
    im = LATAR[n].copy(); im.paste(p, o, TOPENG[n]); t = f/FPS
    s = 1.0+.030*io(f/PANJANG[n]); cx, cy = W*.5, H*.58; im = im.transform((W, H), Image.AFFINE, (1/s, 0, cx-cx/s, 0, 1/s, cy-cy/s), Image.BICUBIC)
    if n == 's3': konfeti(im, t-1.60)
    for j, b in enumerate(TEKS[n]):
        sp = 30; tot = sum(w for _, w, _ in b)+sp*(len(b)-1); x = (W-tot)/2
        for g, w, a in b:
            u = lunak((t-a+.03)/.42)
            if u > .02:
                k = .55+.45*u; q = g.resize((max(1, round(g.width*k)), max(1, round(g.height*k))), Image.LANCZOS); al = min(1, (t-a+.03)/.08)
                if al < 1: q.putalpha(q.getchannel('A').point(lambda v: int(v*al)))
                im.paste(q, (round(x+w/2-q.width/2), round(292+128*j-q.height/2)), q)
            x += w+sp
    return im
YY, XX = np.mgrid[0:H, 0:W].astype('f4'); JARAK = np.hypot(XX-W/2, YY-H*.60)
def frame(f):
    N = [n for n in MULAI if MULAI[n] <= f < MULAI[n]+PANJANG[n]]; im = adegan(N[0], f-MULAI[N[0]])
    if len(N) > 1:
        g = f-MULAI[N[1]]; r = -60+(JARAK.max()+120)*io((g+1)/PINDAH)**1.25; b = adegan(N[1], g); im.paste(b, (0, 0), Image.fromarray((np.clip((r-JARAK)/46+.5, 0, 1)*255).astype('u1')))
    im.paste(LABEL, ((W-LABEL.width)//2, 142), LABEL); return im
if __name__ == '__main__':
    if len(sys.argv) > 4:
        for f in map(int, sys.argv[4].split(',')): frame(f).save(f'{KELUAR}_{f:03d}.jpg', quality=92)
        sys.exit()
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', WAV, '-af', 'volume=-1.6dB', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:v', 'libx264', '-crf', '15', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '224k', '-movflags', '+faststart', '-shortest', KELUAR], stdin=subprocess.PIPE)
    for f in range(360): p.stdin.write(frame(f).tobytes())
    p.stdin.close(); sys.exit(p.wait())
