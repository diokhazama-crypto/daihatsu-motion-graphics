"""Musik dan efek horor-komedi "Seratus Brosur", seluruhnya disintesis, dicampur dengan VO.  python scripts/brosur_audio.py <keluaran.wav>"""
import sys, os, wave, numpy as np
SR = 48000; D = 138.43; N = int(D*SR); R = np.random.default_rng(11); A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); pi = np.pi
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
u = np.arange(N)/SR; jk = np.sin(2*pi*4300*u)*(np.sin(2*pi*27*u) > .1)*(np.sin(2*pi*1.45*u) > .2)*amp([(0, 0), (36, 0), (37, 1), (42, .8), (43, 0), (92.9, 0), (93.6, 1), (99.8, 1), (100.4, 0), (D, 0)]); E += pita(jk, 2500, 6500)[:, None]*.018
def riang(a, b, g=1, ak=((60, 64, 67), (57, 60, 64), (65, 69, 72), (67, 71, 74)), dr=True):
    q = 60/112; i = 0
    while a+i*q/2 < b-.25:
        c = ak[(i//8) % 4]; t = a+i*q/2; s = g*min(1, (b-t)/.6)
        if i % 4 == 0: taruh(M, bas(c[0]-24, .4), t, .11*s)
        if i % 4 == 2: [taruh(M, petik(n, .35), t, .055*s, .2) for n in c]
        if i % 8 in (0, 3, 6): taruh(M, marimba(c[(i*5) % 3]+12), t, .075*s, -.3)
        if dr and i % 2 == 1: x = pita(R.normal(0, 1, 2400), 5000, 14000)*np.exp(-np.arange(2400)/500); taruh(M, x/max(abs(x)), t, .022*s, .1)
        i += 1
def bising(d, lo, hi, e): x = pita(R.normal(0, 1, int(d*SR)), lo, hi); return x/x.std()*e(t_(d))
def derit(d=1.6, f0=300, f1=520): t = t_(d); f = f0+(f1-f0)*(t/d)+40*np.sin(2*pi*2.1*t); p = 2*pi*np.cumsum(f)/SR; g = (.5+.5*np.sign(np.sin(2*pi*np.cumsum(28+30*t/d)/SR))); return pita(np.tanh(3*np.sin(p))*(.35+.65*g), 200, 3200)*np.minimum(1, t/.1)*np.minimum(1, (d-t)/.2)
def bam(g=1): return (bising(.6, 40, 900, lambda t: np.exp(-t*16))*.35+np.sin(2*pi*62*t_(.6)*(1-.25*t_(.6)))*np.exp(-t_(.6)*9))*g
def klik(f=2200): t = t_(.05); return np.sin(2*pi*f*t)*np.exp(-t*140)+.6*bising(.05, 1500, 9000, lambda t: np.exp(-t*170))*.4
def desir(d=.45, lo=500, hi=4000): return bising(d, lo, hi, lambda t: np.sin(pi*np.minimum(1, t/d))**2)
def plop(f0=320, f1=880, d=.12): t = t_(d); return np.sin(2*pi*np.cumsum(f0+(f1-f0)*t/d)/SR)*np.sin(pi*t/d)
def bel(f, d=1.2): t = t_(d); return (np.sin(2*pi*f*t)+.4*np.sin(2*pi*2.76*f*t)*np.exp(-t*6))*np.exp(-t*4)
def tepuk(): return bising(.09, 900, 4500, lambda t: np.exp(-t*70))
# ---------------- suasana horor
def jendela(a, b, x=.6): return np.interp(u, [a-x, a, b, b+x], [0, 1, 1, 0], left=0, right=0)
def panjang(L, x, g=1): L += (x*g)[:, None]*(1 if x.ndim == 1 else 1)
an = pita(R.normal(0, 1, N), 120, 620); an /= an.std(); sw = .55+.45*np.sin(2*pi*.11*u+1)*np.sin(2*pi*.047*u); sl = pita(R.normal(0, 1, N), 620, 1250); sl /= sl.std()
G = jendela(0, 9.0)+jendela(23.6, 72.4)+.7*jendela(97.4, 100.8)+.35*jendela(109.6, 121.8); panjang(E, an*sw, .020*1); E *= 0
panjang(E, an*sw*G, .020); panjang(E, sl*sw**3*G, .007)                                               # angin, siulan angin
jk = np.zeros(N)                                                                                    # jangkrik; berhenti mendadak saat batu nisan terungkap
for f, p, d in ((4300, .0, .9), (4720, .37, 1.13), (3950, .61, 1.31)): jk += np.sin(2*pi*f*u)*np.clip(np.sin(2*pi*27*u), 0, 1)*(((u/d+p) % 1) < .45)
panjang(E, jk*(jendela(0, 8.8)+jendela(23.8, 60.85, .05)+jendela(97.8, 100.8)), .006)
dr = sum(np.sin(2*pi*f*u+q+.8*np.sin(2*pi*.13*u+q)) for f, q in ((55, 0), (58.3, 1), (82.4, 2), (110.6, 3)))/4; panjang(M, dr*(.55*jendela(0, 8.6)+.7*jendela(24, 45)+1.1*jendela(47.9, 72.3, 1)+.9*jendela(80.6, 95.4)+.5*jendela(117.9, 121.4)), .060)   # dengung rendah
def detak(t, g): taruh(E, np.sin(2*pi*(58-14*t_(.22)/.22)*t_(.22))*np.exp(-t_(.22)*16), t, g); taruh(E, np.sin(2*pi*(50-10*t_(.2)/.2)*t_(.2))*np.exp(-t_(.2)*18), t+.17, g*.75)
t0 = 48.0
while t0 < 72.4: detak(t0, .10 if t0 < 60.8 else .20); t0 += 1.15 if t0 < 60.8 else max(.52, .95-.05*(t0-60.8))
t0 = 82.6
while t0 < 95: detak(t0, .13); t0 += .78
def gesek(a, d, nd, g=1):
    """gugus nada gesek sumbang yang membesar"""
    t = t_(d); x = sum(np.sin(2*pi*np.cumsum(nada(n)*(1+.006*np.sin(2*pi*(5+.3*i)*t))+R.normal(0, 1.2, len(t)))/SR)+.4*np.sin(4*pi*nada(n)*t) for i, n in enumerate(nd))/len(nd); taruh(M, x*(t/d)**1.6*np.minimum(1, (d-t)/.10), a, g)
def hentak(a, g=.34): g *= .72; taruh(E, np.sin(2*pi*(48-12*t_(2.4)/2.4)*t_(2.4))*np.exp(-t_(2.4)*1.9), a, g); taruh(E, bising(1.4, 60, 700, lambda t: np.exp(-t*4)), a, g*.32); taruh(M, sum(np.sin(2*pi*nada(n)*t_(2.2)) for n in (45, 46, 51, 57, 58))/5*np.exp(-t_(2.2)*1.6)*np.minimum(1, t_(2.2)/.004), a, g*.8)
def kotak_musik(a, L, g=.045):
    for dt, n in L: taruh(M, bel(nada(n)*(1+.004*np.sin(n)), 2.0), a+dt, g, .25*np.sin(n))
SUM = [(0, 76), (.7, 75), (1.4, 76), (2.1, 71), (2.8, 74), (3.5, 72), (4.2, 69)]
kotak_musik(.6, SUM); kotak_musik(24.4, SUM); kotak_musik(28.9, SUM[:4], .035); kotak_musik(49.0, [(0, 76), (.9, 75), (1.8, 71)], .035)
gesek(3.4, 1.55, (62, 63, 68), .05); hentak(4.9, .14); gesek(58.6, 2.3, (57, 58, 63, 64), .10); hentak(60.95, .36); hentak(62.7, .22); gesek(64.7, 2.5, (69, 70, 75, 76), .13); hentak(67.22, .46)
gesek(80.9, 1.45, (62, 63, 69), .07); hentak(82.42, .30); gesek(118.2, 2.3, (64, 65, 70), .07); hentak(120.55, .30)
# ---------------- efek
langkah = lambda q, g=.07: (taruh(E, bam(.35), q, g), taruh(E, bising(.12, 700, 4200, lambda t: np.sin(pi*t/.12)**2), q+.01, g*.35))
kertas = lambda q, g=.05: [taruh(E, bising(.10, 1800, 9000, lambda t: np.exp(-t*30)*np.minimum(1, t/.01)), q+.07*i, g*(1-.2*i)) for i in range(3)]
def desah(q, d=1.1, g=.03): taruh(E, bising(d, 500, 2600, lambda t: np.sin(pi*t/d)**2)*(1+.4*np.sin(2*pi*5*t_(d))), q, g)
for i in range(5): taruh(E, bam(.35), 5.6+.62*i+.45, .06+.01*i, .7-.35*i)                                       # lompatan jauh di belakang Dio
desah(6.9, 1.3, .035); kertas(12.0); kertas(12.35); taruh(E, bam(.6), 12.36, .14); taruh(E, bam(.6), 15.12, .10)
for q in np.arange(17.9, 23.2, .19): taruh(E, bising(.17, 3000, 9000, lambda t: np.exp(-t*20)), q, .010)                # minyak gorengan mendesis
[taruh(M, piano(n, 3.0, 1), 17.9+.75*i, .045) for i, n in enumerate((69, 67, 64, 62, 60, 57, 59))]
for q in np.arange(23.5, 27.1, .40): langkah(q)
taruh(E, derit(2.2, 180, 330), 28.2, .035, -.5); taruh(E, derit(1.8, 210, 300), 30.2, .030, .5)
for a, b in ((32.1, 33.0), (34.6, 35.4), (36.8, 37.6)): [langkah(q, .055) for q in np.arange(a, b, .29)]
for q, p in ((33.75, -.5), (35.95, 0), (38.1, .5)): taruh(E, desir(.6, 180, 900), q-.55, .06, p); kertas(q, .06)
desah(38.7, 1.2, .030); [desah(q, 1.4, .022) for q in (47.4, 48.4)]; t = t_(1.2); taruh(E, pita(R.normal(0, 1, len(t)), 1500, 6000)*(np.sin(2*pi*11*t) > .3), 48.7, .030)
taruh(E, klik(1700), 52.25, .20); [taruh(E, desir(1.0, 120, 600), q, .025) for q in (56.4, 58.4)]
for i in range(7): kertas(69.9+.21*i, .035)
for q in np.arange(72.45, 74.2, .20): langkah(q, .11)
taruh(E, bam(), 74.32, .26)
def mesin(a, b, f0, f1, g): d = b-a; t = t_(d); f = f0+(f1-f0)*np.minimum(1, t/1.6); p = 2*pi*np.cumsum(f)/SR; x = np.tanh(1.8*(np.sin(p)+.6*np.sin(2*p+.4)+.35*np.sin(3*p)))+.35*pita(R.normal(0, 1, len(t)), 60, 420); taruh(E, x*np.minimum(1, t/.12)*np.minimum(1, (d-t)/.5), a, g)
mesin(74.6, 77.5, 46, 128, .062); t = t_(.9); taruh(E, pita(R.normal(0, 1, len(t)), 700, 2400)*np.sin(pi*t/.9), 75.2, .09); mesin(76.9, 97.2, 62, 70, .020)
desah(78.2, 1.5, .060); taruh(E, derit(1.2, 160, 240), 82.1, .035); taruh(E, desir(.5, 1500, 6000), 85.45, .05); taruh(E, klik(2400), 85.92, .30); taruh(E, bel(1568, .7), 86.15, .05)
for q in (88.4, 89.4, 90.3, 91.7): desah(q, .9, .026)
kertas(94.0); [kertas(94.4+.15*i, .02) for i in range(4)]; kertas(95.1); taruh(E, plop(500, 1000, .15), 95.55, .07); taruh(E, bam(.6), 97.25, .12); taruh(E, derit(.5, 300, 440), 97.25, .03)
for i in range(4): q = 98.1+.72*i; taruh(E, plop(260, 720, .30), q+.17, .10); taruh(E, bam(.45), q+.52, .12)
[taruh(M, bel(nada(n), .9), 97.7+.30*i, .05) for i, n in enumerate((72, 76, 79, 84, 79, 76, 77, 81, 84, 88))]
riang(9.3, 17.6, .75); riang(101.1, 109.2, .8); riang(122.2, 137.9, .8)
for q in np.arange(101.0, 103.3, .34): taruh(E, bam(.3), q, .05)
for q in np.arange(110.0, 117.7, 1.0): d = .62; t = t_(d); taruh(E, (np.sin(2*pi*1318*t)+np.sin(2*pi*1568*t))*(.5+.5*np.sign(np.sin(2*pi*16*t)))*np.minimum(1, (d-t)/.03), q, .030, .4); taruh(E, bising(d, 90, 260, lambda x: (.5+.5*np.sign(np.sin(2*pi*24*x)))), q, .030, .4)
taruh(E, klik(1200), 117.85, .14, .4); taruh(E, derit(1.4, 170, 280), 118.2, .035, .6); taruh(E, plop(300, 900, .25), 124.3, .05); taruh(E, klik(1300), 129.0, .14); taruh(E, bam(.5), 129.0, .10)
kertas(131.5); [taruh(E, bel(f, .9), 134.8+.13*i, .05) for i, f in enumerate((1046, 1318, 1568, 2093))]
# ---------------- campur
import subprocess
v = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{A}/public/brosur/vo.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, 'f4').astype(float); V = np.zeros(N); V[:min(N, len(v))] = v[:N]; V *= 10**(-19/20)/np.sqrt((V[abs(V) > .02]**2).mean())
e = np.convolve(abs(V), np.ones(4800)/4800, 'same'); dk = 1-.36*np.clip(e/.03, 0, 1); dk = np.convolve(dk, np.ones(9600)/9600, 'same')
B = 1.35*(gema(M, 2.4, .5)*1.25+gema(E, 1.2, .16)); X = B*dk[:, None]+V[:, None]; X *= np.minimum(1, np.maximum(0, (D-u)/.35))[:, None]; X = np.tanh(X*1.1)/np.tanh(1.1); X *= .93/abs(X).max()  # keluaran diratakan lagi: volume 2 dB + alimiter .80 (4x)
o = wave.open(sys.argv[1], 'wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((X*32767).astype('<i2').tobytes()); o.close()
q = lambda a: 20*np.log10(np.sqrt((a**2).mean())+1e-9); print('VO', round(q(V[abs(V) > .02]), 1), 'puncak', round(abs(X).max(), 2)); print({a: round(q((B*dk[:, None])[int(a*SR):int((a+4)*SR)]), 1) for a in range(0, 136, 4)})
