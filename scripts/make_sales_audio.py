"""Musik 120 BPM + efek suara Seri Sales, 10 detik, sintesis dari nol. python make_sales_audio.py out.wav
Satu adegan = satu bar (2 detik): ceria -> dikejar chat -> tegang -> DROP -> penutup."""
import numpy as np, sys, wave
SR = 48000; N = 10*SR; rng = np.random.default_rng(5); B = .5
mus = np.zeros((N+SR*3, 2)); fx = np.zeros((N+SR*3, 2)); kicks = []
tt = lambda d: np.arange(int(d*SR))/SR
def put(b, s, t, g=1, pan=0):
    if t < 0: s = s[int(-t*SR):]; t = 0
    i = int(t*SR); s = s[:len(b)-i]*g; b[i:i+len(s), 0] += s*(1-max(0, pan)); b[i:i+len(s), 1] += s*(1+min(0, pan))
hz = lambda m: 440*2**((m-69)/12); sin = lambda x: np.sin(2*np.pi*x)
def band(x, lo, hi):
    F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/SR); return np.fft.irfft(F/(1+(lo/np.maximum(f, 1))**4)/(1+(f/hi)**4), len(x))
ns = lambda t: rng.normal(size=len(t))
def petik(m, d=.6):                                   # ukulele (Karplus-Strong)
    n = int(d*SR); p = int(SR/hz(m)); y = np.zeros(n); e = band(rng.uniform(-1, 1, max(p, 64)), 60, 5200)[:p]; y[:p] = e
    for i in range(p, n, p):
        k = min(p, n-i); a = y[i-p:i-p+k]; b = np.concatenate(([y[i-p-1] if i > p else 0], a[:-1])); y[i:i+k] = .994*(.62*a+.38*b)
    return y/np.abs(y).max()*np.minimum(1, (d-tt(d)[:n])*30)
def marimba(m, d=.5): t = tt(d); f = hz(m); return (sin(f*t)*np.exp(-t*7)+.35*sin(f*3.93*t)*np.exp(-t*22))*np.minimum(1, t*600)
def bass(m, d): t = tt(d); f = hz(m); return np.tanh(1.8*(sin(f*t)+.35*sin(2*f*t)))*np.minimum(1, t*200)*np.minimum(1, (d-t)*40)*np.exp(-t*2)
def brass(ms, d):
    t = tt(d); y = sum(sum(sin(hz(m)*k*t*(1+e))/k for k in range(1, 9)) for m in ms for e in (-.003, .003)); return band(y, 120, 2600)*np.minimum(1, t*60)*np.minimum(1, (d-t)*18)*np.exp(-t*1.6)/len(ms)/2
def kick(): t = tt(.28); return sin(48*t+110/28*(1-np.exp(-t*28)))*np.exp(-t*13)
def clap(): t = tt(.2); return band(ns(t), 900, 6500)*(np.exp(-t*28)+.6*np.exp(-((t-.012)*300)**2))
def snare(): t = tt(.16); return .7*band(ns(t), 1200, 9000)*np.exp(-t*26)+.6*sin(190*t)*np.exp(-t*24)
def hat(d=.05): t = tt(d); return band(ns(t), 7000, 16000)*np.exp(-t*(3.5/d))
def crash(d=1.8): t = tt(d); return band(ns(t), 3500, 15000)*np.exp(-t*3)
def pop(f=520): t = tt(.12); return sin(f*t+f*3*t*t)*np.exp(-t*34)*np.minimum(1, t*900)
def whoosh(d=.45): t = tt(d); n = ns(t); u = t/d; return (band(n, 300, 1500)*(1-u)+band(n, 1200, 6000)*u)*np.sin(np.pi*u)**2
def ding(m=88, k=5): t = tt(1.1); f = hz(m); return (sin(f*t)+.4*sin(2*f*t)+.2*sin(3.01*f*t))*np.exp(-t*k)*np.minimum(1, t*900)
def koin(): t = tt(.35); return (sin(hz(95)*t)+.5*sin(hz(95)*2.76*t)+.3*sin(hz(95)*5.4*t))*np.exp(-t*15)
def thud(): t = tt(.45); return sin(42*t+90/18*(1-np.exp(-t*18)))*np.exp(-t*9)+.25*band(ns(t), 80, 900)*np.exp(-t*30)
def boing(d=.32, a=180, b=520): t = tt(d); u = t/d; return sin(np.cumsum(a+(b-a)*u**.6)/SR)*np.sin(np.pi*u)**.7
def mesin(d=.9): t = tt(d); u = t/d; p = np.cumsum(150-75*u)/SR; return band(np.tanh(2*sum(sin(p*k)/k for k in range(1, 7))), 80, 1600)*np.minimum(1, t*12)*(1-u)**1.4
def ngomel(m, d=.10): t = tt(d); p = np.cumsum(hz(m)*(1+.10*np.sin(np.pi*t/d)))/SR; y = sum(sin(p*k)/k for k in range(1, 14)); return (band(y, 380, 900)+.6*band(y, 1100, 1900))*np.sin(np.pi*t/d)**.5
def drum(t0, isi='penuh'):
    for b in range(4):
        t = t0+b*B; put(mus, kick(), t, .62); kicks.append(t); put(mus, hat(), t+B/2, .13); put(mus, hat(), t+B*.75, .06); put(mus, hat(), t+B*.25, .04)
        if b % 2: put(mus, clap(), t, .30)
def strum(ms, t, g, turun=True):
    for i, m in enumerate(ms if turun else ms[::-1]): put(mus, petik(m), t+i*.011, g, -.25+.17*i)
POLA = ((0, 1, 1), (.5, 1, .8), (.75, 0, .5), (1.25, 0, .6), (1.5, 1, .8), (1.75, 0, .5))
C, Am, F, G = (60, 64, 67, 72), (57, 60, 64, 69), (57, 60, 65, 69), (59, 62, 67, 71)
# bar 1: santai ceria
for a, dn, g in POLA: strum(C if a < 1 else F if a < 1.5 else G, a, .17*g, dn)
for i, m in enumerate((72, 76, 79, 76, 81, 79, 76, 74)): put(mus, marimba(m), i*.25, .20, .3)
for a, m in ((0, 36), (.5, 43), (1, 41), (1.5, 43)): put(mus, bass(m, .32), a, .30)
drum(0)
# bar 2: dikejar chat, makin rapat
for i in range(16): put(mus, marimba((69, 72, 76, 72)[i % 4]+(0, 0, 1, 2)[i//4], .3), 2+i*.125, .13+.004*i, .3 if i % 2 else -.3); put(mus, hat(), 2+i*.125, .07)
for i in range(8): put(mus, bass((33, 33, 33, 33, 34, 34, 35, 35)[i], .2), 2+i*.25, .32)
drum(2)
# bar 3: tegang, lalu hening sebelum drop
for a, ms in ((4.0, (38, 45, 50)), (4.75, (38, 45, 50)), (5.0, (39, 46, 51))): put(mus, brass(ms, .42), a, .55); put(mus, kick(), a, .7); kicks.append(a)
for i in range(6): put(mus, hat(.03), 4+i*.25, .09)
for i in range(8): put(mus, snare(), 5.5+(1-(1-i/8)**1.35)*.5, .08+.025*i)
t = tt(.55); put(mus, band(ns(t), 1500, 9000)*(t/.55)**2.5, 5.45, .20)
# bar 4: DEAL! puncaknya di 6,5 (loncatan & konfeti)
strum(C, 6, .20); put(mus, marimba(84), 6, .2); put(mus, marimba(88), 6.12, .2)
for i in range(4): put(mus, snare(), 6.25+i*.0625, .10+.04*i)
for a, ms in ((6.5, (48, 60, 64, 67)), (7.0, (53, 60, 65, 69)), (7.5, (55, 59, 62, 67)), (7.75, (55, 59, 65, 67))): put(mus, brass(ms, .4 if a != 7.75 else .24), a, .42); strum([m+12 for m in ms[1:]], a, .15); put(mus, bass(ms[0]-12, .4), a, .36)
for i, m in enumerate((84, 88, 91, 93, 91, 88)): put(mus, marimba(m), 6.5+i*.25, .22, .3)
for a in (6.5, 7, 7.5): put(mus, kick(), a, .75); kicks.append(a); put(mus, hat(), a+.25, .14); put(mus, hat(), a+.375, .07)
for a in (7, 7.75): put(mus, clap(), a, .33)
put(mus, crash(), 6.5, .20)
# bar 5: penutup
for a, dn, g in POLA[:4]: strum(F if a < .5 else G if a < 1 else C, 8+a, .19*g, dn)
for a, m in ((8, 41), (8.5, 43)): put(mus, bass(m, .36), a, .34); put(mus, kick(), a, .65); kicks.append(a); put(mus, hat(), a+.25, .13)
put(mus, clap(), 8.5, .3)
for i, m in enumerate((81, 84, 83, 86)): put(mus, marimba(m), 8+i*.25, .22, .3)
put(mus, brass((48, 60, 64, 67, 72), .9), 9, .40); put(mus, bass(36, .9), 9, .38); put(mus, kick(), 9, .8); put(mus, crash(1.4), 9, .15); put(mus, clap(), 9, .25)
for i, m in enumerate((84, 88, 91, 96)): put(mus, marimba(m, .8), 9+i*.0833, .22, .2)
put(mus, marimba(96, .6), 9.5, .16); put(mus, marimba(91, .6), 9.5, .14)
# ---- efek, waktunya sama dengan pose(t) di blender/seri_sales.py
for c in (2, 4, 6, 8): put(fx, whoosh(), c-.16, .30)
put(fx, mesin(), 0, .16, -.3); put(fx, boing(), .80, .13); [put(fx, koin(), .75+.16*i+.21, .13, .4) for i in range(3)]; put(fx, ding(91, 7), .92, .06)
for i, a in enumerate((.25, .5, .75, 1.0, 1.25, 1.375, 1.5)): put(fx, pop(430+45*i), 2+a, .30, (-.4, .4)[i % 2]); put(fx, ding((88, 88, 91, 91, 93, 93, 96)[i], 14), 2+a+.02, .09, (.3, -.3)[i % 2])
put(fx, boing(.3, 300, 760), 2.95, .12)
put(fx, thud(), 4.32, .8); [put(fx, ngomel(m), 4.32+i*.115, .30, .2) for i, m in enumerate((50, 53, 51, 48, 52)+(0,)*0)]; [put(fx, ngomel(m), 5.27+i*.11, .32, .2) for i, m in enumerate((54, 52, 49))]
[put(fx, pop(620-90*i), 4.5+.125*i, .20, .5) for i in range(4)]; t = tt(.5); put(fx, sin(np.cumsum(620-420*t/.5)/SR)*np.sin(np.pi*t/.5)**.6, 5.0, .10, .5)
put(fx, pop(560), 6.04, .3); put(fx, ding(93, 7), 6.06, .16); put(fx, ding(96, 7), 6.16, .14)
[put(fx, thud(), 6.36+.055*i+.21, .34) for i in range(5)]
t = tt(.35); put(fx, band(ns(t), 500, 9000)*np.exp(-t*16), 6.5, .42); put(fx, boing(.3), 6.46, .14); put(fx, boing(.3, 220, 620), 7.12, .12); put(fx, thud(), 6.96, .3); put(fx, thud(), 7.6, .3)
[put(fx, koin(), 6.6+rng.uniform(0, .9), .035, rng.uniform(-.7, .7)) for _ in range(12)]
put(fx, pop(480), 8.12, .24); put(fx, boing(.3, 260, 640), 8.18, .10); put(fx, koin(), 8.5, .16); put(fx, koin(), 8.6, .13); t = tt(.35); put(fx, band(ns(t), 500, 9000)*np.exp(-t*16), 8.98, .30)
duck = np.ones(len(mus))
for k in kicks: i = int(k*SR); n = int(.16*SR); duck[i:i+n] = np.minimum(duck[i:i+n], .72+.28*np.linspace(0, 1, n))
x = mus*duck[:, None]+fx*.95; x = x[:N]; x[-int(.3*SR):] *= np.linspace(1, 0, int(.3*SR))[:, None]
x = np.tanh(x*1.35); x *= .87/np.abs(x).max()
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes())
