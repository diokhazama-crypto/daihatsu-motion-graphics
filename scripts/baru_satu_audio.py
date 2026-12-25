"""Musik 120 BPM, gumaman tokoh, dan efek suara "Baru Satu?!", 12 detik, sintesis dari nol. python baru_satu_audio.py out.wav
Adegan mulai di 0, 3, 6, 9 (jendela waktu sama dengan blender/baru_satu_gerak.py)."""
import numpy as np, sys, wave
SR = 48000; N = 12*SR; rng = np.random.default_rng(5); B = .5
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

def suara(nada, d, vokal, f0=1.):
    """gumaman satu suku kata: gelombang gergaji lembut lewat dua forman vokal"""
    F = dict(a=(760, 1250), i=(330, 2150), o=(480, 880), e=(520, 1800), teriak=(840, 1350))[vokal]; t = tt(d); u = t/d; p = np.cumsum(hz(nada)*(1+.05*np.sin(np.pi*u)-.06*u)*(1+.008*np.sin(2*np.pi*6*t)))/SR
    y = sum(sin(p*k)/k**1.1 for k in range(1, 22)); X = np.fft.rfft(y); f = np.fft.rfftfreq(len(y), 1/SR); g = sum(a/(1+((f-c*f0)/(b*f0))**2) for c, b, a in ((F[0], 110, 1), (F[1], 160, .6), (2700, 260, .18))); y = np.fft.irfft(X*g, len(y)); return y/np.abs(y).max()*np.sin(np.pi*np.minimum(1, u*1.02))**.45
def bicara(t0, L, nada, g, pan, f0=1.):
    for (a, d, v), n in zip(L, nada): put(fx, suara(n, d, v, f0), t0+a, g*(1.25 if v == 'teriak' else 1), pan)
SUKU1 = [(.72, .22, 'i'), (.90, .24, 'o'), (1.20, .22, 'a'), (1.38, .24, 'a'), (1.62, .20, 'o'), (1.80, .20, 'i'), (1.98, .42, 'teriak')]
SUKU2 = [(2.02, .24, 'i'), (2.22, .26, 'a'), (2.50, .40, 'a')]
SUKU3 = [(.72, .20, 'a'), (.90, .22, 'a'), (1.12, .20, 'a'), (1.28, .24, 'i'), (1.54, .20, 'a'), (1.72, .40, 'teriak')]
SUKU4 = [(1.62, .20, 'a'), (1.80, .24, 'teriak'), (2.04, .20, 'a'), (2.22, .50, 'teriak')]
# 0-3 tegang tapi lucu: bass berjingkat
for i, m in enumerate((38, 38, 41, 38, 43, 41)): put(mus, bass(m, .3), i*.5, .26); put(mus, marimba(m+24, .3), i*.5+.25, .10, .3)
for i in range(12): put(mus, hat(.03), i*.25, .06)
for a in (0, 1, 2): put(mus, kick(), a, .45); kicks.append(a)
put(mus, brass((38, 45, 50), .5), .72, .30)
# 3-6 percaya diri, 6-9 riang
for b, A in ((3, (Am, F, G)), (6, (C, F, G))):
    for i, a in enumerate(A): strum(a, b+i, .17); strum(a, b+i+.5, .13, False); strum(a, b+i+.75, .09); put(mus, bass(a[0]-24+(12 if a[0]-24 < 33 else 0), .4), b+i, .28); put(mus, bass(a[0]-24+(12 if a[0]-24 < 33 else 0), .22), b+i+.5, .18)
    for i in range(6):
        t = b+i*.5; put(mus, kick() if i % 2 == 0 else clap(), t, .5 if i % 2 == 0 else .22); put(mus, hat(), t+.25, .10)
        if i % 2 == 0: kicks.append(t)
for i, m in enumerate((69, 72, 76, 74, 72, 69, 71, 74, 79, 76, 74, 71)): put(mus, marimba(m), 3+i*.25, .15, .3)
for i, m in enumerate((72, 76, 79, 84, 81, 79, 77, 81, 84, 86, 88, 91)): put(mus, marimba(m), 6+i*.25, .17, .3)
put(mus, crash(), 7.62, .12)
# 9-10,2 bangga; lalu musik berhenti, tersisa bentakan; penutup trombon turun
for i, m in enumerate((84, 88, 91, 96)): put(mus, marimba(m, .7), 9.35+i*.09, .18, .2)
put(mus, brass((48, 60, 64, 67), .7), 9.4, .26); put(mus, kick(), 9.4, .5); [put(mus, hat(.03), 10.0+.25*i, .07) for i in range(3)]
for i, m in enumerate((55, 54, 53)): put(mus, brass((m, m-12), .26), 11.05+i*.2, .20)
t = tt(.42); p = np.cumsum(hz(52)*(1+.03*np.sin(2*np.pi*7*t))*(1-.10*t))/SR; put(mus, band(sum(sin(p*k)/k for k in range(1, 9)), 100, 1800)*np.minimum(1, t*40)*np.minimum(1, (.42-t)*8), 11.55, .16)
# efek dan suara
for c in (3, 6, 9): put(fx, whoosh(.6), c, .16)
put(fx, whoosh(.3), .60, .20, .2); put(fx, boing(), .82, .12, -.4); put(fx, thud(), 1.06, .22, -.4)
bicara(0, SUKU1, (50, 53, 50, 51, 52, 53, 57), .30, .25, .95); bicara(3, SUKU2, (60, 64, 67), .24, -.1, 1.12); bicara(6, SUKU3, (46, 48, 47, 50, 50, 53), .30, .2, .9); bicara(9, SUKU4, (51, 57, 52, 60), .36, .2, .95)
for i in range(6): put(fx, band(ns(tt(.07)), 200, 1800)*np.exp(-tt(.07)*50), 3.22+i*.24, .22, -.5+.08*i)      # langkah kaki
for i in range(2): put(fx, band(ns(tt(.16)), 2500, 8000)*np.sin(np.pi*tt(.16)/.16)**2, 4.68+i*.19, .10)
put(fx, ding(93, 6), 5.12, .12); put(fx, clap(), 6.55, .16)
t = tt(.35); put(fx, band(ns(t), 500, 9000)*np.exp(-t*16), 7.60, .30); put(fx, boing(.3), 7.62, .10); [put(fx, koin(), 7.7+rng.uniform(0, .9), .03, rng.uniform(-.7, .7)) for _ in range(9)]
put(fx, band(ns(tt(.12)), 1500, 9000)*np.exp(-tt(.12)*30), 9.4, .12, -.3); put(fx, thud(), 10.62, .45); put(fx, boing(.25, 500, 200), 10.75, .10, -.3)
duck = np.ones(len(mus))
for k in kicks: i = int(k*SR); n = int(.16*SR); duck[i:i+n] = np.minimum(duck[i:i+n], .72+.28*np.linspace(0, 1, n))
x = mus*duck[:, None]+fx*.95; x = x[:N]; x[-int(.3*SR):] *= np.linspace(1, 0, int(.3*SR))[:, None]
x = np.tanh(x*1.35); x *= .87/np.abs(x).max()
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes())
