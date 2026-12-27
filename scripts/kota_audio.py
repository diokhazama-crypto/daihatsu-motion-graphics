"""Musik dan efek "Kota Tanpa Mobil Bensin", seluruhnya disintesis, dicampur dengan VO.  python scripts/kota_audio.py <keluaran.wav>"""
import sys, os, re, json
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); src = open(f'{A}/scripts/brosur_audio.py').read().split('\n')
i0 = next(i for i, l in enumerate(src) if l.startswith('import sys')); i1 = next(i for i, l in enumerate(src) if l.startswith('# ---------------- suasana horor'))
kode = '\n'.join(l for l in src[i0:i1] if not l.startswith(('u = np.arange', 'SR = '))); exec("import numpy as np\nSR = 48000; D = 88.2; N = int(D*SR); R = np.random.default_rng(11); pi = np.pi\n"+kode)
for l in src:
    if re.match(r'(langkah = |kertas = |def desah|def mesin)', l): exec(l)
u = np.arange(N)/SR; KAL = json.load(open(f'{A}/src/kota/kalimat.json')); W_ = lambda k, ke=0: [w['a'] for q in KAL for w in q['kata'] if w['t'].lower().strip('.,!?') == k][ke]
# ---------------- musik: petik komedi, menyesuaikan suasana
AK = dict(riang=((60, 64, 67), (57, 60, 64), (65, 69, 72), (67, 71, 74)), licik=((57, 60, 64), (57, 60, 64), (62, 65, 69), (64, 68, 71)), megah=((60, 64, 67), (67, 71, 74), (69, 72, 76), (65, 69, 72)))
def lagu(a, b, jenis, g=1, bpm=112, dr=True): riang(a, b, g, AK[jenis], dr)
def biola(a, L, g=.05):
    """biola sedih berlebihan"""
    for q, d, n in L: t = t_(d); f = nada(n)*(1+.007*np.sin(2*pi*5.6*t)*np.minimum(1, t/.25)); p = 2*pi*np.cumsum(f)/SR; x = sum(np.sin(k*p)/k**1.25 for k in range(1, 9)); taruh(M, pita(x, 180, 5200)*np.minimum(1, t/.09)*np.minimum(1, (d-t)/.12), a+q, g*.5, .15)
def orgel(a, d, nd, g=.05):
    t = t_(d); x = sum(np.sin(2*pi*nada(n)*h*t)/h**.9 for n in nd for h in (1, 2, 4))/len(nd); taruh(M, x*np.minimum(1, t/.05)*np.minimum(1, (d-t)/.25), a, g)
def terompet(a, L, g=.05):
    for q, d, n in L: t = t_(d); x = np.tanh(2.2*sum(np.sin(2*pi*nada(n)*k*t)/k for k in range(1, 7))); taruh(M, pita(x, 200, 3600)*np.minimum(1, t/.02)*np.minimum(1, (d-t)/.06), a+q, g)
def kentut(a, d=.55, f0=118, f1=74, g=.2, pan=0):
    t = t_(d); f = f0+(f1-f0)*(t/d)**.8+9*np.sin(2*pi*13*t)+R.normal(0, 1, len(t)).cumsum()*.04; p = np.cumsum(f)/SR; b = np.maximum(0, np.sin(2*pi*p))**3-.18; x = pita(np.tanh(3*b)+.10*R.normal(0, 1, len(t)), 90, 1500); taruh(E, x/abs(x).max()*np.minimum(1, t/.012)*np.minimum(1, (d-t)/.07)*(.75+.25*np.sin(2*pi*17*t)), a, g, pan)
def teriakan(a, d, n=6, g=.02):
    """gumam kerumunan panik, tanpa kata"""
    for i in range(n): q = a+R.uniform(0, d*.4); e = d*R.uniform(.45, .6); t = t_(e); f0 = R.uniform(260, 520); f = f0*(1+.18*np.sin(pi*t/e)+.03*np.sin(2*pi*7*t)); s = np.sin(2*pi*np.cumsum(f)/SR); x = pita(np.tanh(4*s)+.2*R.normal(0, 1, len(t)), 650, 2300); taruh(E, x*np.sin(pi*t/e)**.6, q, g, R.uniform(-.7, .7))
def tangisan(a, d, n=4, g=.022):
    for i in range(n):
        q = a+.2*i
        while q < a+d-.5: e = R.uniform(.45, .75); t = t_(e); f = R.uniform(330, 560)*(1.15-.35*t/e+.05*np.sin(2*pi*8*t)); x = pita(np.tanh(3*np.sin(2*pi*np.cumsum(f)/SR)), 500, 2400); taruh(E, x*np.sin(pi*t/e)**.7, q, g, -.6+.4*i); q += e+R.uniform(.05, .2)
def tepuk_(a, d, g=.02): [taruh(E, tepuk(), q, g*R.uniform(.5, 1), R.uniform(-.7, .7)) for q in a+d*np.sort(R.random(int(d*34)))]
def desing(a, d=.35): taruh(E, desir(d, 400, 3500), a, .035)
def pekik(a, g=.05): t = t_(.35); taruh(E, np.sin(2*pi*1750*t+2*np.sin(2*pi*30*t))*np.exp(-t*6)*np.minimum(1, t/.02), a, g)   # umpan balik toa
burung = lambda a: [taruh(E, plop(2600+300*(i % 2), 3300, .07), a+.13*i, .012, .4) for i in range(3)]
# k1 pembuka
pekik(.02, .035); teriakan(.35, 1.4, 6); taruh(E, bam(), .05, .12); lagu(2.3, 5.9, 'licik', .8); teriakan(2.6, 2.6, 5, .012)
# k2-k3 kota sunyi: dengung listrik lembut, burung, lalu kentut
h = (np.sin(2*pi*214*u)+.6*np.sin(2*pi*321.5*u)+.4*np.sin(2*pi*431*u))*(.8+.2*np.sin(2*pi*.7*u))*np.interp(u, [5.7, 6.3, 8.8, 9.5, 13.5, 14], [0, 1, 1, .25, .2, 0], left=0, right=0); E += (h*.012)[:, None]; [burung(q) for q in (6.6, 7.9, 9.4, 11.9)]
kt = W_('kentut')+.12; kentut(kt+.02, .62, g=.30); taruh(M, bel(nada(60), 1.6), kt+1.0, .05); [desing(W_('dengar')-.6+.12*i) for i in range(2)]; taruh(E, plop(300, 900, .2), W_('dengar')+.55, .07)
# k4 Dio, mesin
lagu(14.0, 18.2, 'riang', .85); a = W_('nyalakan'); taruh(E, klik(1500), a+.14, .2)
def geram(a, b, g=.13, f0=38, f1=92):
    d = b-a; t = t_(d); f = f0+(f1-f0)*np.minimum(1, t/.7)+6*np.sin(2*pi*3.1*t); p = 2*pi*np.cumsum(f)/SR; x = np.tanh(2.4*(np.sin(p)+.7*np.sin(2*p+.4)+.5*np.sin(3*p)+.3*np.sin(5*p)))+.45*pita(R.normal(0, 1, len(t)), 50, 500); taruh(E, x*np.minimum(1, t/.05)*np.minimum(1, (d-t)/.5), a, g)
[taruh(E, bising(.10, 300, 1800, lambda t: np.sin(pi*t/.1)), a+.2+.13*i, .05) for i in range(3)]; geram(a+.45, 21.0, .12)
# k5 gempa
teriakan(18.7, 2.4, 9, .022); [taruh(E, bam(.4), q, .05, .5*np.sin(q*9)) for q in np.arange(18.7, 20.4, .11)]; g_ = pita(R.normal(0, 1, N), 25, 90); g_ /= g_.std(); E += (g_*np.interp(u, [18.6, 19.1, 21.2, 22.1], [0, .055, .045, 0], left=0, right=0))[:, None]; taruh(E, bel(620, .9), 20.75, .05, -.4)
# k6 toa dan tiarap
lagu(22.2, 25.1, 'riang', .85); geram(22.0, 25.2, .055, 60, 80); taruh(E, derit(.45, 700, 900), 24.95, .03); a = W_('jangan', 1); pekik(a-.12, .05); teriakan(a+.3, 1.6, 6, .016); b = W_('langsung'); [taruh(E, bam(), b+.45+.13*i, .13) for i in range(3)]
terompet(W_('perang')-.05, [(0, .16, 60), (.18, .16, 60), (.36, .5, 55)], .035)
# k8 wali kota
[taruh(M, bas(n, .4), 31.1+.5*i, .12) for i, n in enumerate((36, 36, 43, 36, 36, 43))]; [taruh(E, pita(R.normal(0, 1, 3000), 3000, 9000)*np.exp(-np.arange(3000)/700), 31.1+.25*i, .02) for i in range(12)]; terompet(33.0, [(0, .18, 67), (.2, .18, 67), (.4, .6, 72)], .028); [taruh(E, desir(.4, 200, 1200), 33.3+.4*i, .04) for i in range(4)]; taruh(E, plop(300, 700, .16), 35.0, .05)
# k9 jujur: sunyi lalu piano
[taruh(M, piano(n, 2.6), 37.2+q, .05) for q, n in ((0, 67), (.55, 64), (1.1, 60))]; taruh(M, piano(55, 2.4), W_('tapi')-.05, .06); taruh(M, piano(59, 2.4), W_('tapi')-.05, .05); [taruh(M, petik(n, .4), W_('sales')+1.15+.13*i, .08) for i, n in enumerate((72, 67, 60))]
# k10 hening (angin kecil), tangis + biola
w = pita(R.normal(0, 1, N), 300, 900); w /= w.std(); E += (w*np.interp(u, [41.1, 41.5, 42.3, 42.7], [0, .010, .010, 0], left=0, right=0))[:, None]; burung(41.7); tangisan(42.6, 3.2, 5, .024); biola(42.6, [(0, .7, 76), (.7, .45, 74), (1.15, .45, 72), (1.6, 1.4, 69), (3.0, .6, 68)], .075); taruh(E, plop(500, 260, .2), 44.85, .06)
# k11 showroom
lagu(45.8, 51.0, 'riang', 1.0); tepuk_(45.9, 1.6); a = W_('koper'); desing(a-.98, .32); taruh(E, bam(), a-.64, .28); taruh(M, sum(petik(n, .9) for n in (60, 64, 67, 72)), a+.12, .06); taruh(E, bel(1318, 1.0), a+.12, .05)
# k12 SPK
lagu(53.3, 56.6, 'megah', 1.15); terompet(53.7, [(0, .15, 67), (.16, .15, 67), (.32, .15, 67), (.48, .7, 72)], .03); a = W_('seratus'); [(taruh(E, bam(.4), a-.05+.085*i, .10), kertas(a-.03+.085*i, .02)) for i in range(13)]; tepuk_(54.6, 1.9, .024); taruh(E, bel(2093, 1.0), a+1.4, .05)
# k13 mobil pertama
geram(57.2, 65.2, .070, 40, 66); a = W_('knalpotnya'); [taruh(E, bising(.35, 60, 700, lambda t: np.exp(-t*12)), a+.45*i, .10) for i in range(3)]; teriakan(59.3, 1.6, 7, .018)
for i in range(6):
    q = 59.4+.3*i; t = t_(.3); taruh(E, np.sin(2*pi*np.cumsum(620+260*(i % 2)+0*t)/SR)*np.minimum(1, t/.02)*np.minimum(1, (.3-t)/.02), q, .018, .3)
[taruh(E, bising(.8, 500, 6500, lambda t: np.exp(-t*6)*np.minimum(1, t/.03)), 60.78+.12*i, .10, -.4+.8*i) for i in range(2)]; lagu(61.9, 65.3, 'licik', .7); [taruh(E, bam(.35), q, .06) for q in np.arange(61.95, 63.7, .16)]; a = W_('selimut'); taruh(E, desir(.7, 200, 1600), a-.35, .10); taruh(E, bam(.5), a+.3, .10); [taruh(M, petik(n, .5), W_('demam')-.05+.14*i, .06) for i, n in enumerate((67, 63, 60))]
# k14 patung
terompet(66.7, [(0, .2, 60), (.22, .2, 64), (.44, .9, 67)], .032); taruh(E, bel(1568, 1.4), 66.9, .05); orgel(68.6, 1.0, (57, 60, 64), .06); orgel(69.6, 1.0, (55, 59, 62), .06); orgel(70.6, 1.4, (57, 60, 64), .065); tangisan(69.6, 1.6, 2, .018); taruh(M, sum(petik(n, 1.0) for n in (56, 59, 62, 65)), W_('meninggal')+.3, .06)
# k15 telepon
for q in (72.7, 73.5): d = .5; t = t_(d); taruh(E, (np.sin(2*pi*1318*t)+np.sin(2*pi*1568*t))*(.5+.5*np.sign(np.sin(2*pi*16*t)))*np.minimum(1, (d-t)/.03), q, .05)
taruh(E, klik(1300), 74.0, .15); lagu(74.1, 75.6, 'riang', .55, dr=False); t = t_(1.1); taruh(M, np.sin(2*pi*np.cumsum(nada(69)*2**(-t/1.1))/SR)*np.minimum(1, (1.1-t)/.2), 75.7, .045); a = W_('sadar'); gesek_ = lambda a, d, nd, g: taruh(M, sum(np.sin(2*pi*nada(n)*t_(d)) for n in nd)/len(nd)*np.exp(-t_(d)*1.6), a, g); taruh(E, bam(), a, .22); gesek_(a, 2.0, (44, 50, 56, 62), .13)
# k16 mogok
[taruh(M, bas(n, .5), 78.05+.45*i, .13) for i, n in enumerate((45, 44, 43, 42, 41, 40))]; [taruh(E, derit(.35, 260, 340), 78.2+.62*i, .018) for i in range(5)]; [desah(78.4+.9*i, .7, .03) for i in range(3)]
# k17 massa, kabur sunyi, kentut
teriakan(80.8, 2.0, 11, .024); teriakan(81.6, 1.6, 9, .020); pekik(81.0, .03); [taruh(E, bam(.45), q, .08) for q in np.arange(80.9, 83.0, .38)]; t = t_(3.6); taruh(E, (np.sin(2*pi*np.cumsum(230+60*np.minimum(1, t/2))/SR)+.5*np.sin(2*pi*np.cumsum(345+90*np.minimum(1, t/2))/SR))*np.sin(pi*t/3.6), 82.8, .012, .2)
for i, n in enumerate((57, 60, 64, 60)*2): q = 83.1+.21*i; taruh(M, petik(n-12, .22), q, .06)
kentut(W_('bunyi', 1)+.12, .34, 210, 150, .16, .3); [desing(W_('dikira', 7)-.12+.07*i, .3) for i in range(2)]; [taruh(M, petik(n, .5), 87.42+.13*i, .10) for i, n in enumerate((67, 72))]
# ---------------- campur
import subprocess
v = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{A}/public/kota/vo.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, 'f4').astype(float); V = np.zeros(N); V[:min(N, len(v))] = v[:N]; V *= 10**(-18.5/20)/np.sqrt((V[abs(V) > .02]**2).mean())
def toa_(a, b, g=1):
    """kalimat berteriak lewat pengeras suara: pita sempit, sedikit pecah"""
    i, j = int(a*SR), int(b*SR); x = np.pad(V[i:j], 2000); y = np.tanh(3.2*pita(x, 420, 3600))*.55; y = y[2000:-2000]*g; m = np.minimum(1, np.minimum(np.arange(j-i), np.arange(j-i)[::-1])/600); V[i:j] = V[i:j]*(1-.72*m)+y*.60*m
toa_(0, 2.12); toa_(W_('jangan', 1)-.03, W_('jangan', 1)+2.68)
e = np.convolve(abs(V), np.ones(4800)/4800, 'same'); dk = 1-.42*np.clip(e/.03, 0, 1); dk = np.convolve(dk, np.ones(9600)/9600, 'same')
B = 1.3*(gema(M, 1.8, .3)*1.15+gema(E, .9, .14)); X = B*dk[:, None]+V[:, None]; X *= np.minimum(1, np.maximum(0, (D-u)/.12))[:, None]; X = np.tanh(X*1.1)/np.tanh(1.1); X *= .93/abs(X).max()
o = wave.open(sys.argv[1], 'wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((X*32767).astype('<i2').tobytes()); o.close()
q = lambda a: 20*np.log10(np.sqrt((a**2).mean())+1e-9); print('VO', round(q(V[abs(V) > .02]), 1)); print({a: round(q((B*dk[:, None])[int(a*SR):int((a+3)*SR)]), 1) for a in range(0, 87, 3)})
