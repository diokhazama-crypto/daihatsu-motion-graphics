"""Audio "Rice Cooker": suara narator utuh + musik dan efek suara yang seluruhnya disintesis di sini (tanpa rekaman orang lain).
python scripts/rice_audio.py <campuran.wav>        hanya perlu numpy"""
import sys, os, wave, numpy as np
SR = 48000; D = 117.2; N = int(D*SR); R = np.random.default_rng(7); A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); pi = np.pi
t_ = lambda d: np.arange(int(d*SR))/SR
def pita(x, lo=0, hi=1e9, r=.25):
    """saring lewat FFT, tepi halus"""
    F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/SR); g = 1/(1+(f/hi)**6); g *= 1/(1+(lo/np.maximum(f, 1e-3))**6) if lo else 1; return np.fft.irfft(F*g, len(x))
def taruh(L, x, t, g=1, pan=0):
    i = int(t*SR); x = x[:max(0, N-i)]; L[i:i+len(x), 0] += x*g*(1-max(0, pan)); L[i:i+len(x), 1] += x*g*(1+min(0, pan))
def amp(P): T = np.arange(N)/SR; return np.interp(T, *zip(*P))
def gema(x, d=1.8, g=.35):
    ir = R.normal(0, 1, (int(d*SR), 2))*np.exp(-t_(d)*4.2/d)[:, None]; n = len(x)+len(ir); m = 1 << int(np.ceil(np.log2(n))); y = np.stack([np.fft.irfft(np.fft.rfft(x[:, c], m)*np.fft.rfft(ir[:, c], m), m)[:len(x)] for c in (0, 1)], 1); return x+y*g/np.sqrt((ir**2).sum()/2)
nada = lambda n: 440*2**((n-69)/12)
def piano(n, d=2.6, v=1): t = t_(d); f = nada(n); return v*sum(np.sin(2*pi*f*k*(1+.0004*k*k)*t)*np.exp(-t*(1.3+.9*k))/k**1.5 for k in range(1, 7))*np.minimum(1, t/.004)*np.minimum(1, (d-t)/.1)
def petik(n, d=.5, v=1): t = t_(d); f = nada(n); return v*(np.sin(2*pi*f*t)+.4*np.sin(4*pi*f*t)*np.exp(-t*8)+.2*np.sin(6*pi*f*t)*np.exp(-t*14))*np.exp(-t*7)*np.minimum(1, t/.003)
def marimba(n, d=.7, v=1): t = t_(d); f = nada(n); return v*(np.sin(2*pi*f*t)*np.exp(-t*6)+.35*np.sin(2*pi*f*3.93*t)*np.exp(-t*22))*np.minimum(1, t/.002)
def bas(n, d=.35, v=1): t = t_(d); f = nada(n); return v*np.tanh(1.6*np.sin(2*pi*f*t))*np.exp(-t*5)*np.minimum(1, t/.005)
M, E = np.zeros((N, 2)), np.zeros((N, 2))
# ---------------- latar suara
hj = pita(R.normal(0, 1, N), 500, 7000); hj2 = pita(R.normal(0, 1, N), 300, 5000); am = amp([(0, .5), (6.8, .55), (7.6, 1), (20, 1), (20.7, .62), (24.4, .62), (25, .26), (33, .26), (33.3, .55), (36, .4), (38.5, .10), (42.4, .03), (43, 0), (D, 0)]); hu = np.stack([hj, hj2], 1)/hj.std()*am[:, None]; E += hu*.050
tt = np.zeros(N); [tt.__setitem__(slice(i, i+240), tt[i:i+240]+R.uniform(.2, 1)*np.sin(2*pi*R.uniform(900, 2600)*np.arange(240)/SR)*np.exp(-np.arange(240)/40)) for i in R.integers(0, int(36*SR), 1500)]; E += (tt*am*.05)[:, None]
def guntur(t, g): d = 4.5; x = pita(R.normal(0, 1, int(d*SR)), 25, 130); u = t_(d); e = np.minimum(1, u/.12)*np.exp(-u*1.0)*(1+.6*np.sin(2*pi*1.7*u+1)); taruh(E, x/x.std()*e, t, g)
[guntur(t, g) for t, g in ((.7, .13), (8.0, .16), (17.3, .09), (34.2, .07), (93.5, .06))]
u = np.arange(N)/SR; jk = np.sin(2*pi*4300*u)*(np.sin(2*pi*27*u) > .1)*(np.sin(2*pi*1.45*u) > .2)*amp([(0, 0), (36, 0), (37, 1), (42, .8), (43, 0), (92.9, 0), (93.6, 1), (99.8, 1), (100.4, 0), (D, 0)]); E += pita(jk, 2500, 6500)[:, None]*.018
sng = R.normal(0, 1, N); sng = pita(sng, 90, 700)/1; sng /= sng.std(); E += (sng*amp([(0, 0), (39.55, 0), (39.8, .5), (40.4, .5), (41.2, 1), (42.5, .75), (49.4, .7), (50.2, 0), (D, 0)])*.045*(1+.3*np.sin(2*pi*38*u)))[:, None]
# ---------------- musik horor
def dengung(a, b, g=1):
    d = b-a; t = t_(d); e = np.minimum(1, t/1.6)*np.minimum(1, (d-t)/1.0); x = sum(np.sin(2*pi*nada(n)*t*(1+k*.0015)+k)*w for n, w in ((33, 1), (40, .45), (45, .35), (46, .10)) for k in (0, 1)); x *= 1+.25*np.sin(2*pi*.21*t); M[int(a*SR):int(a*SR)+len(x)] += (x*e*g*.032)[:, None]
[dengung(a, b, g) for a, b, g in ((0, 7.9, 1.1), (7.4, 24.9, .9), (24.6, 29.7, 1), (32.8, 39.4, .9), (92.9, 100.2, .8))]
MOT = [(0, 69), (.55, 76), (1.1, 74), (1.65, 72), (2.75, 71), (3.3, 68)]                                     # piano tipis, la minor
for a in (.35, 8.4, 13.4, 17.6, 21.0, 25.2, 36.6, 93.6): [taruh(M, piano(n, 2.6, .8), a+q, .10, .25*(-1)**i) for i, (q, n) in enumerate(MOT)]
kn = 29.62; [taruh(M, piano(n, 4, .8), kn+.05*i, .085, .3*(-1)**i) for i, n in enumerate((57, 64, 69, 73, 76, 81))]; tt = t_(3.6); ch = sum(np.sin(2*pi*nada(n)*tt+.02*np.sin(2*pi*5*tt)*8)*w for n, w in ((69, 1), (73, .8), (76, .8), (81, .6)))*np.minimum(1, tt/.5)*np.minimum(1, (3.6-tt)/1.5); taruh(M, ch, 29.4, .030)     # rice cooker = benda keramat
# ---------------- musik jenaka (petik, marimba, bas), 112 bpm
def riang(a, b, g=1, ak=((60, 64, 67), (57, 60, 64), (65, 69, 72), (67, 71, 74)), dr=True):
    q = 60/112; i = 0
    while a+i*q/2 < b-.25:
        c = ak[(i//8) % 4]; t = a+i*q/2; s = g*min(1, (b-t)/.6)
        if i % 4 == 0: taruh(M, bas(c[0]-24, .4), t, .11*s)
        if i % 4 == 2: [taruh(M, petik(n, .35), t, .055*s, .2) for n in c]
        if i % 8 in (0, 3, 6): taruh(M, marimba(c[(i*5) % 3]+12), t, .075*s, -.3)
        if dr and i % 2 == 1: x = pita(R.normal(0, 1, 2400), 5000, 14000)*np.exp(-np.arange(2400)/500); taruh(M, x/max(abs(x)), t, .022*s, .1)
        i += 1
riang(42.8, 58.9, .9); riang(71.5, 77.6, .55, dr=False); riang(78.1, 90.2, 1.0); riang(107.9, 111.6, 1.0)
for i, n in enumerate((60, 57, 53, 55)): taruh(M, piano(n-12, 1.6), 90.3+.62*i, .10)                       # SPV: langkah berat
for i, (q, n) in enumerate(((0, 64), (.8, 67), (1.6, 72), (2.4, 71), (3.4, 67))): taruh(M, piano(n, 3, .8), 104.2+q, .10, .2*(-1)**i)                               # terharu
for i, (q, n) in enumerate(((0, 72), (.45, 76), (.9, 79), (1.5, 84), (2.0, 83), (2.45, 79))): taruh(M, piano(n, 2.4, .8), 111.85+q, .11, .2*(-1)**i)
for k in range(18): t = 100.35+.5*k*1.0; t < 104.1 and taruh(M, petik(52 if k % 2 else 57, .25), t, .075)
# ---------------- efek
def bising(d, lo, hi, e): x = pita(R.normal(0, 1, int(d*SR)), lo, hi); return x/x.std()*e(t_(d))
def derit(d=1.6, f0=300, f1=520): t = t_(d); f = f0+(f1-f0)*(t/d)+40*np.sin(2*pi*2.1*t); p = 2*pi*np.cumsum(f)/SR; g = (.5+.5*np.sign(np.sin(2*pi*np.cumsum(28+30*t/d)/SR))); return pita(np.tanh(3*np.sin(p))*(.35+.65*g), 200, 3200)*np.minimum(1, t/.1)*np.minimum(1, (d-t)/.2)
def bam(g=1): return (bising(.6, 40, 900, lambda t: np.exp(-t*16))*.35+np.sin(2*pi*62*t_(.6)*(1-.25*t_(.6)))*np.exp(-t_(.6)*9))*g
def klik(f=2200): t = t_(.05); return np.sin(2*pi*f*t)*np.exp(-t*140)+.6*bising(.05, 1500, 9000, lambda t: np.exp(-t*170))*.4
def desir(d=.45, lo=500, hi=4000): return bising(d, lo, hi, lambda t: np.sin(pi*np.minimum(1, t/d))**2)
def plop(f0=320, f1=880, d=.12): t = t_(d); return np.sin(2*pi*np.cumsum(f0+(f1-f0)*t/d)/SR)*np.sin(pi*t/d)
def bel(f, d=1.2): t = t_(d); return (np.sin(2*pi*f*t)+.4*np.sin(2*pi*2.76*f*t)*np.exp(-t*6))*np.exp(-t*4)
def tepuk(): return bising(.09, 900, 4500, lambda t: np.exp(-t*70))
taruh(E, derit(2.1, 260, 430), 4.35, .05); taruh(E, bam(), 6.5, .20)
for q in (9.02, 9.35, 9.62): taruh(E, bam(.7)[:9000], q, .12)
taruh(E, derit(.7, 320, 480), 10.52, .045); taruh(E, desir(), 11.05, .035); taruh(E, bising(.2, 100, 900, lambda t: np.exp(-t*30)), 11.40, .10); taruh(E, bam(), 12.44, .34); taruh(E, klik(), 12.80, .22); taruh(E, klik(1500), 12.95, .16)
taruh(E, plop(), 15.6, .10)
for q in np.arange(19.1, 20.8, .28): taruh(E, bising(.12, 300, 3000, lambda t: np.exp(-t*40)), q, .045)
gg = t_(1.4); taruh(E, pita(R.normal(0, 1, len(gg)), 1500, 6000)*(np.sin(2*pi*11*gg) > .3), 22.6, .035)                                              # gigi gemeretak
taruh(E, bising(.12, 200, 2500, lambda t: np.exp(-t*50)), 31.45, .13); taruh(E, plop(500, 200, .1), 31.47, .12); taruh(E, desir(.5, 200, 1500), 32.0, .04)
for q in (34.7, 37.7): d = 1.3; t = t_(d); taruh(E, bising(d, 90, 420, lambda t: np.sin(pi*t/d)**2)*(1+.6*np.sin(2*pi*24*t)), q, .028)                              # dengkur halus
for q in np.arange(36.2, 38.4, .37): taruh(E, bising(.08, 200, 1600, lambda t: np.exp(-t*50)), q, .05)
[taruh(E, klik(4200+500*(i % 2)), 38.45+.07*i, .05) for i in range(4)]; t = t_(.75); taruh(E, pita(np.tanh(2*np.sin(2*pi*17*t))*R.normal(0, 1, len(t)), 100, 900)*np.minimum(1, (.75-t)/.2), 39.35, .16)
[taruh(E, bam(.5), q, .09) for q in (45.1, 45.5, 46.2, 46.6)]
[taruh(E, bel(f, .5), 57.55+.18*i, .06) for i, f in enumerate((620, 620))]                                # klakson dua kali
taruh(E, klik(900), 59.22, .2); taruh(E, derit(1.2, 380, 520), 59.3, .045); taruh(E, plop(900, 250, .35), 60.7, .10)
E[int(61.0*SR):int(69.4*SR)] *= .4
[taruh(E, klik(1100 if i % 2 else 900), 67.2+.75*i, .07) for i in range(3)]; [taruh(E, plop(1200, 1500, .04), q, .05) for q in (68.2, 68.55)]
for i in range(6): taruh(E, tepuk(), 69.45+i/3, .16, .2); i > 1 and taruh(E, tepuk(), 69.5+i/3+.06, .09, -.3)
taruh(E, bam(.5), 71.5, .06); [taruh(E, klik(3000), q, .22) for q in (81.0, 81.09)]; [taruh(E, bel(f, .8), 82.7+.17*i, .055) for i, f in enumerate((880, 1109, 1319, 1109, 1319, 1760))]
kr = pita(R.normal(0, 1, int(5.6*SR)), 250, 1800); kt = t_(5.6); taruh(E, kr/kr.std()*(1+.5*np.sin(2*pi*3.1*kt)*np.sin(2*pi*4.7*kt))*np.minimum(1, kt/.4)*np.minimum(1, (5.6-kt)/.4), 84.4, .022)
taruh(E, bam(), 90.35, .16)
for i in range(4): taruh(E, bel(1046, .25), 93.8+1.2*i, .02)
for i in range(14): q = 100.5+.37*i; taruh(E, bising(.22, 2500, 8000, lambda t: np.sin(pi*t/.22)**2), q, .018)
for q in np.arange(107.95, 109.1, .16): taruh(E, bising(.09, 200, 2200, lambda t: np.exp(-t*50)), q, .06)
taruh(E, bam(.4), 109.8, .07); taruh(E, plop(300, 700, .2), 110.0, .08); taruh(E, klik(), 111.7, .12); taruh(E, derit(.6, 400, 560), 111.75, .03); taruh(E, desir(.5, 700, 6000), 114.58, .10); taruh(E, bam(), 115.31, .34); taruh(E, klik(), 115.62, .16); [taruh(E, marimba(n, .5), 116.0+.2*i, .12) for i, n in enumerate((67, 66, 65))]; taruh(E, bas(41, .5), 116.72, .13)
# ---------------- campur
w = wave.open(f'{A}/public/rice-cooker/vo.wav'); v = np.frombuffer(w.readframes(w.getnframes()), '<i2')/32768; v = v.reshape(-1, w.getnchannels())[:, 0]; n = int(len(v)*SR/w.getframerate()); F = np.fft.rfft(v); v = np.fft.irfft(np.pad(F, (0, n//2+1-len(F))) if n//2+1 > len(F) else F[:n//2+1], n)*n/len(v); V = np.zeros(N); V[:min(n, N)] = v[:N]; V *= .80/abs(V).max()
e = np.convolve(abs(V), np.ones(4800)/4800, 'same'); dk = 1-.38*np.clip(e/.03, 0, 1); k = np.ones(9600)/9600; dk = np.convolve(dk, k, 'same')
M = gema(M, 2.2, .45); hen = amp([(0, 1), (59.0, 1), (60.7, .15), (61.3, 1), (67.0, 1), (67.5, 0), (69.4, 0), (69.6, 1), (77.7, 1), (D, 1)])
X = (M*hen[:, None]*1.25+gema(E, .9, .12))*dk[:, None]+V[:, None]; X *= np.minimum(1, (D-u)/.25)[:, None]; X = np.tanh(X*1.12)/np.tanh(1.12); X *= .93/abs(X).max()
o = wave.open(sys.argv[1], 'wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((X*32767).astype('<i2').tobytes()); o.close()
r = lambda a: 20*np.log10(np.sqrt((a**2).mean())+1e-9); print('VO', round(r(V[abs(V) > .02]), 1), 'musik+efek', round(r((M*hen[:, None]*1.25+E)*dk[:, None]), 1), 'puncak', round(abs(X).max(), 2)); [print(a, round(r((M*hen[:, None]*1.25)[int(a*SR):int((a+4)*SR)]), 1), round(r(E[int(a*SR):int((a+4)*SR)]), 1)) for a in range(0, 116, 8)]
