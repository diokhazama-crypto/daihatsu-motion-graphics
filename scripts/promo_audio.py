"""Musik dan efek promo "Jangan Tunggu Tahun Depan", seluruhnya disintesis, dicampur dengan VO.
python scripts/promo_audio.py <vo.wav> <keluaran.wav> [detik:vo_tambahan.wav ...]"""
import sys, os, subprocess, wave
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); src = open(f'{A}/scripts/brosur_audio.py').read().split('\n')
i0 = next(i for i, l in enumerate(src) if l.startswith('import sys')); i1 = next(i for i, l in enumerate(src) if l.startswith('# ---------------- suasana horor'))
kode = '\n'.join(l for l in src[i0:i1] if not l.startswith(('u = np.arange', 'SR = '))); exec("import numpy as np\nSR = 48000; D = 60.0; N = int(D*SR); R = np.random.default_rng(5); pi = np.pi\n"+kode)
u = np.arange(N)/SR; exec(next(l for l in src if l.startswith('def detak')))
P = dict(p1=0, p2=4.62, p3=8.25, p4=12.72, p5=15.12, p6=17.50, p7=24.10, p8=29.36, p9=36.42, p10=40.30, p11=47.20, p12=54.0)
kick = lambda g=1: np.sin(2*pi*np.cumsum(46+95*np.exp(-t_(.3)*32))/SR)*np.exp(-t_(.3)*13)*g
hat = lambda d=.05: bising(d, 6500, 15000, lambda t: np.exp(-t*90))
snap = lambda: bising(.16, 900, 6000, lambda t: np.exp(-t*26)*np.minimum(1, t/.002))
def gemuruh(a, d, g, lo=25, hi=160): taruh(E, bising(d, lo, hi, lambda t: np.exp(-t*3.2/d)*np.minimum(1, t/.01)), a, g)
def hantam(a, g=.3, pan=0): taruh(E, bam(), a, g, pan); gemuruh(a, .9, g*.22)
def pecah(a, g=.12, n=12, lo=300, hi=2600): taruh(E, bising(.5, lo, hi, lambda t: np.exp(-t*9)), a, g*.55); [taruh(E, bising(.09, 250+90*i, 1500+150*i, lambda t: np.exp(-t*45)), a+.04+.055*i*R.uniform(.6, 1.3), g*R.uniform(.3, .8), R.uniform(-.8, .8)) for i in range(n)]
def akor(t0, d, nd, g=.05):
    t = t_(d); x = sum(np.sin(2*pi*nada(n)*t*(1+q)+n) for n in nd for q in (-.0025, 0, .0025))/len(nd)/2; x = np.tanh(1.5*x); taruh(M, x*np.minimum(1, t/.03)*np.minimum(1, (d-t)/.12), t0, g)
BT = 60/118
PG = ((60, 64, 67, 71), (57, 60, 64, 67), (65, 69, 72, 76), (67, 71, 74, 77))
def lagu(a, b, g=1, dr=1, ml=1, ge=0, ak=PG):
    """pop ceria: kick, jentik, bas, akor bersahutan, dan petikan"""
    n = 0; q = a
    while q < b-.12:
        c = ak[(n//8) % 4]; s = n % 8; sw = .02*(n % 2)
        if dr and s % 2 == 0: taruh(M, kick(), q, .30*g*dr)
        if dr and s in (2, 6): taruh(M, snap(), q, .055*g*dr, .1)
        if dr: taruh(M, hat(), q+sw, .016*g*dr*(1.5 if s % 2 else 1), -.25)
        if s in (0, 3, 5, 6): taruh(M, bas(c[0]-24 if s != 6 else c[2]-24, .28), q, .15*g)
        if s in (1, 3, 6): akor(q+sw, BT*.42, c, .050*g)
        if ml: taruh(M, petik(c[(0, 2, 1, 3, 2, 0, 3, 1)[s]]+12*(1+ge), .45), q+sw, .042*g*ml, .3 if s % 2 else -.3)
        n += 1; q += BT/2
def riser(a, b, g=.05): d = b-a; t = t_(d); x = pita(R.normal(0, 1, len(t)), 700, 6000); taruh(E, x/x.std()*(t/d)**2.4, a, g); taruh(E, np.sin(2*pi*np.cumsum(180+640*(t/d)**2)/SR)*(t/d)**2, a, g*.6)
def geram(a, L, g=.08):
    """mesin: L = titik (waktu, frekuensi)"""
    d = L[-1][0]; t = t_(d); f = np.interp(t, *zip(*L))+1.5*np.sin(2*pi*5*t); p = 2*pi*np.cumsum(f)/SR; x = np.tanh(1.6*(np.sin(p)+.6*np.sin(2*p+.4)+.35*np.sin(3*p)))+.3*pita(R.normal(0, 1, len(t)), 60, 500); taruh(E, x*np.minimum(1, t/.12)*np.minimum(1, (d-t)/.25), a, g)
denting = lambda a, n=84, g=.05: taruh(E, bel(nada(n), 1.1), a, g)
# p1: 2027 jatuh, mengerem, tancap gas, pecah
taruh(E, desir(.34, 500, 3000), 0, .06); [hantam(q, .17+.02*i, -.45+.3*i) for i, q in enumerate((.16, .26, .38, .50))]; taruh(E, derit(.38, 900, 620), .40, .030); geram(0, [(0, 62), (.35, 60), (.8, 34), (1.7, 34), (1.95, 60), (2.7, 128), (3.0, 120), (4.6, 70)], .075)
[taruh(M, petik(n, .5), .80+.10*i, .06) for i, n in enumerate((71, 70, 69))]; [taruh(M, bas(36, .3), 1.72+q, .16) for q in np.arange(0, 1.0, .125)]; riser(1.75, 2.86, .05)
hantam(2.86, .42); pecah(2.88, .16, 16); gemuruh(2.86, 1.6, .10, 30, 110); [taruh(E, bam(.4), 3.55+.11*i, .10, R.uniform(-.6, .6)) for i in range(6)]
# p2-p4
lagu(3.54+BT*2, 12.7, .8, ml=.8); taruh(E, plop(500, 900, .1), P['p2']+1.35, .03, .3); taruh(E, plop(900, 420, .12), P['p2']+2.32, .035, .3)
for i, a in enumerate((1.0, 1.5, 2.0, 2.4, 2.75, 3.0, 3.2, 3.45, 3.7)): taruh(E, bam(.5), P['p3']+a+.40, .11, -.5+.12*i); denting(P['p3']+a+.42, (72, 76, 79, 84, 76, 79, 84, 88, 91)[i], .022)
taruh(E, desir(.45, 300, 2500), P['p3']+3.05, .05)
[taruh(M, petik(n, .7), 12.80+.18*i, .05) for i, n in enumerate((60, 64, 67))]; lagu(13.0, 17.5, .55, dr=.5, ml=.5); taruh(E, desir(.25, 800, 5000), 13.75, .04); denting(14.05, 88, .05)
# p5 uang
hantam(15.12+1.60, .30); hantam(15.12+1.76, .30)
for i in range(18): a = 15.12+1.45+.055*i+R.uniform(0, .03); taruh(E, bel(R.uniform(2300, 3900), .35), a, .014, R.uniform(-.7, .7))
# p6 empat papan
lagu(17.5, 24.0, .8); [taruh(E, plop(260+60*i, 620+90*i, .16), P['p6']+.7+.28*i, .06) for i in range(4)]
for i, q in enumerate((3.0, 3.64, 4.28, 4.92)): hantam(P["p6"]+q, .20+.02*i); pecah(P['p6']+q+.01, .12, 9); denting(P['p6']+q+.02, (72, 76, 79, 84)[i], .05)
[denting(P['p6']+5.02+.09*i, n, .03) for i, n in enumerate((84, 88, 91, 96))]
# p7 hujan di luar, p8 kabin
h = pita(R.normal(0, 1, N), 900, 9000); h /= h.std(); hb = pita(R.normal(0, 1, N), 120, 700); hb /= hb.std()
E += (h*np.interp(u, [23.9, 24.5, 29.2, 29.45, 36.3, 36.5], [0, .038, .038, .006, .006, 0], left=0, right=0))[:, None]; E += (hb*np.interp(u, [23.9, 24.5, 29.2, 29.45, 36.2, 36.5], [0, .012, .012, .016, .016, 0], left=0, right=0))[:, None]; gemuruh(24.15, 2.6, .20, 25, 220); gemuruh(26.4, 2.2, .10, 25, 180)
[akor(24.4+BT*4*i, BT*3.9, c, .035) for i, c in enumerate((PG[1], PG[2])*1)]; [taruh(M, piano(n, 1.8), 24.5+.5*i, .035) for i, n in enumerate((69, 72, 76, 72, 69, 67, 69, 72))]
taruh(E, bam(.4), 29.36, .10); [taruh(M, marimba(n, .8), 29.7+BT*i, .045) for i, n in enumerate((72, 76, 79, 76, 74))]; [taruh(E, bising(.05, 3000, 11000, lambda t: np.exp(-t*60)), 29.36+1.72+.075*i, .030, .4) for i in range(9)]
taruh(E, klik(1500), 32.86, .12); lagu(32.95, 34.45, .85); lagu(34.45, 36.3, .32, dr=.3, ml=.6, ge=0); taruh(E, plop(700, 1300, .09), 29.36+5.78, .05); taruh(E, plop(1300, 700, .09), 29.36+6.78, .04)
# p9 kalender dan wiper
[taruh(E, bising(.16, 1200, 7000, lambda t: np.sin(pi*t/.16)**2), 36.5+.13*i, .020, R.uniform(-.8, .8)) for i in range(18)]; [akor(36.5+BT*4*i, BT*3.8, c, .040) for i, c in enumerate((PG[2], PG[3]))]; taruh(E, snap(), 37.84, .22); hantam(37.84, .13); [taruh(M, petik(n, .4), 37.95+.09*i, .05) for i, n in enumerate((67, 66, 65))]
taruh(E, derit(.26, 700, 1100), 38.72, .022); taruh(E, derit(.32, 1000, 650), 39.04, .016); taruh(E, desir(.4, 700, 6000), 38.84, .06); hantam(38.95, .22)
# p10 hitung mundur
for i, q in enumerate(np.arange(40.4, 45.4, .5)): taruh(E, klik(1900 if i % 2 else 2500), q, .16+.012*i)
detak_ = np.arange(41.2, 45.3, .62); [detak(q, .13+.02*i) for i, q in enumerate(detak_)]; [taruh(M, bas(n, .45), 40.4+.25*i, .10) for i, n in enumerate((33,)*10+(34,)*4+(35,)*4+(36,)*2)]
[hantam(40.30+q, .28+.05*i) for i, q in enumerate((2.54, 3.62, 4.64))]; riser(43.9, 45.5, .055); hantam(45.54, .38)
for a, p_ in ((5.24, 0), (5.45, -.5), (5.75, .5), (6.05, -.2), (6.5, .4)): taruh(E, bising(.35, 900, 5200, lambda t: (t/.35)**2), 40.3+a-.35, .012, p_); taruh(E, bam(.7), 40.3+a, .18, p_); taruh(E, bising(1.2, 2500, 11000, lambda t: np.exp(-t*3.4)*(R.random(len(t)) > .93)*3), 40.3+a+.08, .012, p_)
# p11 kemenangan, p12 Ibu muncul
lagu(45.60, 55.15, 1.05, ge=0); [taruh(E, desir(.5, 250, 2000), 47.3+.35*i, .05, -.4+.8*i) for i in range(2)]; t = t_(.45); taruh(M, np.sin(2*pi*np.cumsum(nada(72)*2**(-t*2.6))/SR)*np.minimum(1, (.45-t)/.1), 55.15, .07)
taruh(E, plop(280, 1100, .2), 55.32, .10, .3); [denting(55.55+.08*i, n, .035) for i, n in enumerate((79, 84, 88))]; hantam(56.92, .14); [taruh(M, petik(n, .5), 56.95+.12*i, .07) for i, n in enumerate((67, 66, 65, 64))]; taruh(M, bas(40, .8), 57.45, .16)
[taruh(M, petik(n, .5), 59.0+.11*i, .07) for i, n in enumerate((67, 72))]
# ---------------- campur
def baca(f): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, 'f4').astype(float)
V = np.zeros(N)
for a, f in [(0, sys.argv[1])]+[(float(x.split(':', 1)[0]), x.split(':', 1)[1]) for x in sys.argv[3:]]: v = baca(f); i = int(a*SR); v = v[:N-i]; V[i:i+len(v)] += v
V = pita(V, 85, 1e9); r = np.sqrt((V[abs(V) > .02]**2).mean()); V *= .16/r; V = np.tanh(V*1.3)/1.3
e = np.convolve(abs(V), np.ones(4800)/4800, 'same'); dk = 1-.50*np.clip(e/.03, 0, 1); dk = np.convolve(dk, np.ones(7200)/7200, 'same')
B = 1.15*(gema(M, 1.4, .22)*.95+gema(E, .9, .14)); X = B*dk[:, None]+V[:, None]; X *= np.minimum(1, np.maximum(0, (D-u)/.15))[:, None]; X = np.tanh(X*1.1)/np.tanh(1.1); X *= .93/abs(X).max()
o = wave.open(sys.argv[2], 'wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((X*32767).astype('<i2').tobytes()); o.close()
q = lambda a: round(float(20*np.log10(np.sqrt((a**2).mean())+1e-9)), 1); s_ = .93/abs(np.tanh(X)).max(); print('VO/latar tiap 3 detik:', [(a, q(V[a*SR:(a+3)*SR]), q((B*dk[:, None])[a*SR:(a+3)*SR])) for a in range(0, 60, 3)])
