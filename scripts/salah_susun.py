"""Susun "Salah Siapa? Sales!" 64,66 detik, 1080x1920, 30 fps, dari gambar blender/salah_gerak.py.
python scripts/salah_susun.py <folder gambar> <suara.wav> <keluar.mp4> [dari-ke | f1,f2,...]     # daftar frame = simpan cuplikan jpg
Larut lembut 0,5 detik antaradegan, kamera hampir diam (sedikit mendekat hanya di punchline), teks mengikuti waktu kata."""
import sys, os, json, math, subprocess, numpy as np, cv2
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont
AKAR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); W, H, FPS, AKHIR, LARUT = 1080, 1920, 30, 1940, 15; cv2.setNumThreads(1)
MULAI = dict(a1=0, a2=129, a3=270, a4=363, a5=486, a6=585, a7=735, a8=882, a9=996, a10=1125, a11=1242, a12=1337, a13=1398, a14=1530, a15=1647, a16=1747, a17=1855); N = list(MULAI)
ujung = lambda n: MULAI[N[N.index(n)+1]] if n != N[-1] else AKHIR
io = lambda x: (lambda x: x*x*x*(x*(6*x-15)+10))(max(0., min(1., x)))
DEKAT = dict(a6=(21.55, 1.0, 1.10, .50), a9=(35.75, .9, 1.09, .50), a15=(56.55, 1.0, 1.08, .54))      # adegan: mulai detik, lama, besar, pusat x
font = lambda s, b=900: ImageFont.truetype(f'{AKAR}/blender/fonts/Inter-{b}.ttf', s)
# ---------------------------------------------------------------- teks: (kata, kuning?) per potongan; waktunya dari kalimat.json
TEKS = '''Salah siapa?*|Sales,*|padahal yang/rusak AC-nya*
Di kantorku,|meeting tiap hari,*|dan sales/selalu salah*
Senin,|penjualan turun*|Salah siapa?|Sales*
Selasa,|penjualan naik*|Kenapa nggak/dari kemarin?|Salah sales*
Rabu,|hujan*|Salah siapa?|Sales*
Kamis,|kucing kantor/hamil*|Semua menoleh/ke aku|Bukan aku,/Pak!*
Jumat,|meeting/paling penting*|Judulnya:|"Kenapa nggak/ada customer"*
Tiba-tiba ada yang/mengetuk pintu
Permisi,|saya mau/beli mobil*
SPV Galak/berteriak:
Nanti dulu,/Pak!*
Kami lagi meeting/cari customer!*
Customernya pulang
Salah siapa?
Sales*
Besoknya,|aku nekat nggak/ikut meeting*
Aku kejar/bapak itu
Dia beli/lima!*
Aku lari/ke kantor
Pak,|lima SPK!*
Kenapa kemarin/nggak ikut meeting?*
Lalu kepala/cabang masuk
Penjualan naik!*
Berkat apa ini?
SPV Galak berdiri/paling depan
Berkat meeting,/Pak!*
Bagus,|mulai besok meeting/dua kali sehari*
Satu kantor/menatapku
Salah siapa?*'''.split('\n')
def potongan():
    """daftar [mulai, selesai, [[(kata, t mulai)], ...baris], kuning]"""
    K = json.load(open(f'{AKAR}/src/salah/kalimat.json')); K = K if isinstance(K, list) else K['kalimat']; assert len(K) == len(TEKS); R = []
    for k, T in zip(K, TEKS):
        q = []
        for w in k['kata']:                                              # "-nya." dan "-tiba" menempel ke kata sebelumnya
            if w['t'].startswith('-'): q[-1] = (q[-1][0]+w['t'], q[-1][1], w['b'])
            else: q.append((w['t'], w['a'], w['b']))
        i = 0
        for p in T.split('|'):
            ku = p.endswith('*'); B = [b.split() for b in p.rstrip('*').split('/')]; n = sum(map(len, B)); g = q[i:i+n]; j = 0; X = []
            for b in B:
                r = []
                for w in b: s = lambda x: ''.join(c for c in x.lower() if c.isalnum()); assert s(w) == s(g[j][0]), (w, g[j]); r.append((w, g[j][1])); j += 1
                X.append(r)
            R.append([g[0][1], g[-1][2], X, ku]); i += n
        assert i == len(q), T
    for a, b in zip(R, R[1:]): a[1] = min(b[0]-.02, a[1]+.55)              # bertahan sebentar, tidak menumpuk potongan berikutnya
    R[-1][1] = 99; return R
P = potongan(); F = font(84); TENGAH = 386; TINGGI = 98
def kata_(w, ku):
    n = int(F.getlength(w)); im = Image.new('RGBA', (n+60, 150), (0, 0, 0, 0)); ImageDraw.Draw(im).text((30, 75), w, font=F, anchor='lm', fill='#FFD52E' if ku else 'white', stroke_width=11, stroke_fill='#111318'); return im, n
G = [[[(*kata_(w, ku), a) for w, a in r] for r in X] for _, _, X, ku in P]
HARI = dict(a3='SENIN', a4='SELASA', a5='RABU', a6='KAMIS', a7='JUMAT', a11='BESOKNYA')
def kartu(s):
    f = font(46); n = int(f.getlength(s)); im = Image.new("RGBA", (n+76, 72), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, im.width-1, 71), 18, fill='#D3122E'); d.rounded_rectangle((0, 0, 14, 71), 7, fill='#FFD52E'); d.text((44, 37), s, font=f, anchor='lm', fill='white'); return im
KARTU = {n: kartu(s) for n, s in HARI.items()}
def label():
    f = font(30, 800); a, b = 'Seri Sales', 'Dio Daihatsu'; wa, wb = f.getlength(a), f.getlength(b); im = Image.new('RGBA', (int(wa+wb+76), 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, im.width-1, 59), 14, fill='#14213D'); d.rounded_rectangle((wa+38, 5, im.width-6, 54), 10, fill='#D3122E'); d.text((20, 31), a, font=f, anchor='lm', fill='white'); d.text((wa+38+16, 31), b, font=f, anchor='lm', fill='white'); return im
LABEL = label()
def tempel(im, q, cx, cy, u=1., al=1.):
    if u != 1: q = q.resize((max(1, round(q.width*u)), max(1, round(q.height*u))), Image.LANCZOS)
    if al < 1: q = q.copy(); q.putalpha(q.getchannel('A').point(lambda v: int(v*al)))
    im.paste(q, (round(cx-q.width/2), round(cy-q.height/2)), q)
def teks(im, f):
    t = f/FPS
    for n, k in KARTU.items():
        a, b = MULAI[n]/FPS+.12, ujung(n)/FPS+.1
        if n == 'a11': a, b = 41.70, 43.45
        if a < t < b: u = io((t-a)/.35); v = 1-io((t-b+.3)/.3); tempel(im, k, W/2, 249-14*(1-u), 1, min(u, v))
    for (a, b, _, _), X in zip(P, G):
        if not a-.06 <= t < b: continue
        for j, r in enumerate(X):
            sp = 24; x = (W-sum(n for _, n, _ in r)-sp*(len(r)-1))/2; y = TENGAH+(j-(len(X)-1)/2)*TINGGI
            for g, n, ta in r:
                u = 1 if f < 0 else (t-ta+.06)/.16
                if a == 0: u = 1                                              # judul sudah utuh sejak frame pertama (sambungan ulang)
                if u > 0: u = io(u); tempel(im, g, x+n/2, y+10*(1-u), .82+.18*u, u*min(1, (b-t)/.10+.2))
                x += n+sp
def baca(d, n, f):
    i = cv2.imread(f'{d}/{n}/{f:04d}.jpg'); assert i is not None, (n, f); s = 1.0
    if n in DEKAT: a, l, b, cx = DEKAT[n]; s = 1+(b-1)*io((f/FPS-a)/l)
    else: cx = .5
    k = W/i.shape[1]; M = np.float32([[s*k, 0, W*cx*(1-s)+(s*k-1)/2], [0, s*k, H*.60*(1-s)+(s*k-1)/2]])
    o = cv2.warpAffine(i, M, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); return o+.35*(o-cv2.GaussianBlur(o, (0, 0), 1.3))
def frame(d, f):
    n = max((x for x in N if MULAI[x] <= f), key=MULAI.get); o = baca(d, n, f)
    if n != 'a1' and f-MULAI[n] < LARUT: g = (f-MULAI[n]+1)/(LARUT+1); g = g*g*(3-2*g); o = o*g+baca(d, N[N.index(n)-1], f)*(1-g)
    im = Image.fromarray(np.clip(o+.5, 0, 255).astype(np.uint8)[..., ::-1]); teks(im, f); im.paste(LABEL, ((W-LABEL.width)//2, 142), LABEL); return im
if __name__ == '__main__':
    d, suara, keluar = sys.argv[1:4]; x = sys.argv[4] if len(sys.argv) > 4 else f'0-{AKHIR}'
    if '-' not in x:
        for f in map(int, x.split(',')): frame(d, f).save(f'{keluar}_{f:04d}.jpg', quality=92)
        sys.exit()
    a, b = map(int, x.split('-')); A = ['-i', suara] if a == 0 and b == AKHIR else []
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', *A, '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '224k', '-movflags', '+faststart', keluar], stdin=subprocess.PIPE)
    with ThreadPoolExecutor(4) as X:
        for i in range(a, b, 24):
            for im in X.map(lambda f: frame(d, f), range(i, min(b, i+24))): p.stdin.write(im.tobytes())
    p.stdin.close(); assert p.wait() == 0; print('frame', b-a, '->', keluar)
