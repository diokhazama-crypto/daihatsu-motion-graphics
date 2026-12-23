"""Musik 120 BPM + efek suara 30 detik, dibuat dari nol. python make_ayla_audio.py out.wav"""
import numpy as np, sys, wave
SR = 48000; N = 30*SR; rng = np.random.default_rng(3)
mus = np.zeros((N+SR*3, 2)); fx = np.zeros((N+SR*3, 2)); kicks = []
tt = lambda d: np.arange(int(d*SR))/SR
def put(b, s, t, g=1, pan=0):
    i = int(t*SR); s = s*g; b[i:i+len(s), 0] += s*(1-max(0, pan)); b[i:i+len(s), 1] += s*(1+min(0, pan))
hz = lambda m: 440*2**((m-69)/12)
def band(x, lo, hi):
    F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/SR); return np.fft.irfft(F/(1+(lo/np.maximum(f, 1))**4)/(1+(f/hi)**4), len(x))
def marimba(m, d=.5): t = tt(d); f = hz(m); return (np.sin(2*np.pi*f*t)*np.exp(-t*7)+.35*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*22))*np.minimum(1, t*600)
def bass(m, d): t = tt(d); f = hz(m); return np.tanh(1.6*(np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t)))*np.minimum(1, t*200)*np.minimum(1, (d-t)*40)*np.exp(-t*2)
def kick(): t = tt(.28); return np.sin(2*np.pi*(48*t+110/28*(1-np.exp(-t*28))))*np.exp(-t*13)
def clap(): t = tt(.2); n = band(rng.normal(size=len(t)), 900, 6500); return n*(np.exp(-t*28)+.6*np.exp(-((t-.012)*300)**2))
def hat(d=.05): t = tt(d); return band(rng.normal(size=len(t)), 7000, 16000)*np.exp(-t*70)
def pad(ms, d): t = tt(d); return sum(np.sin(2*np.pi*hz(m)*t*(1+e))+.3*np.sin(4*np.pi*hz(m)*t) for m in ms for e in (-.002, .002))*np.minimum(1, t*4)*np.minimum(1, (d-t)*4)
def pop(f=520): t = tt(.12); return np.sin(2*np.pi*(f*t+f*3*t*t))*np.exp(-t*34)*np.minimum(1, t*900)
def whoosh(d=.45): t = tt(d); n = rng.normal(size=len(t)); u = t/d; return (band(n, 300, 1500)*(1-u)+band(n, 1200, 6000)*u)*np.sin(np.pi*u)**2
def tick(f): t = tt(.16); return (np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*1.51*t)+.3*np.sin(2*np.pi*f*2.7*t))*np.exp(-t*38)
def ding(m=88): t = tt(1.0); f = hz(m); return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2*t)+.2*np.sin(2*np.pi*f*3.01*t))*np.exp(-t*5)
def thud(): t = tt(.45); return np.sin(2*np.pi*(42*t+90/18*(1-np.exp(-t*18))))*np.exp(-t*9)+.25*band(rng.normal(size=len(t)), 80, 900)*np.exp(-t*30)
def pour(d): t = tt(d); s = .35*band(rng.normal(size=len(t)), 500, 2500)*np.sin(np.pi*t/d)**.5; f = 260+420*t/d+60*np.sin(2*np.pi*9*t); return s+.35*np.sin(2*np.pi*np.cumsum(f)/SR)*(.5+.5*np.sin(2*np.pi*9*t))*np.sin(np.pi*t/d)
def rev(d): t = tt(d); u = t/d; f = 55+150*u**1.3; p = np.cumsum(f)/SR; return np.tanh(2*sum(np.sin(2*np.pi*p*k)/k for k in range(1, 7)))*np.minimum(1, t*10)*(1-u)**.8
B = .5; CH = [(60, 64, 67, 71), (57, 60, 64, 67), (53, 57, 60, 64), (55, 59, 62, 65)]; ROOT = [36, 33, 29, 31]; ARP = [0, 2, 1, 3, 2, 1, 3, 2]
for b in range(60):
    t = b*B; bar = (b+2)//4; c = CH[bar % 4]; on = b >= 6; brk = 46 <= b < 48
    if (b+2) % 4 == 0 or b == 0: put(mus, band(pad([m for m in c], min(2, 30-t) if b else 1), 150, 2200), t, .028)
    for k in range(2): put(mus, marimba(c[ARP[(b % 4)*2+k]]+12, .5), t+k*B/2, .15 if on else .1, .35 if k else -.35)
    if on and not brk:
        put(mus, kick(), t, .6); kicks.append(t); put(mus, hat(), t+B/2, .12); put(mus, hat(), t+B*.75, .05); put(mus, hat(), t, .05)
        if b % 2: put(mus, clap(), t, .28)
        put(mus, bass(ROOT[bar % 4]+(12 if b % 4 == 3 else 0), .22), t+B/2, .26); put(mus, bass(ROOT[bar % 4], .2), t, .2)
    elif not on: put(mus, hat(), t+B/2, .06); put(mus, tick(1200), t, .05)
duck = np.ones(len(mus))
for k in kicks: i = int(k*SR); n = int(.16*SR); duck[i:i+n] = np.minimum(duck[i:i+n], .72+.28*np.linspace(0, 1, n))
CUT = [3, 6.5, 10, 13, 16.5, 20, 24, 27]
for c in CUT: put(fx, whoosh(), c-.14, .26)
E = lambda s, t: ([0]+CUT)[s-1]+t
for s, t in ((1, .45), (1, 1.6), (3, .15), (4, .15), (4, .4), (5, .1), (6, .1), (7, .1), (8, .1), (8, 1.85), (9, .1), (2, .1), (2, 1.9), (3, 1.4), (4, 2.3), (6, 2.6), (7, 3.1), (8, 2.2), (9, .8)): put(fx, pop(480+40*(s % 4)), E(s, t), .2)
put(fx, thud(), E(2, .5), .75); [put(fx, tick(2100+150*(i % 4)), E(2, 1.2+i*.09), .11, .3) for i in range(10)]
put(fx, ding(86), E(4, 2.2), .12)
for a in (0, .12, .24): put(fx, pop(380+900*a), E(5, a+.05), .2)
for i, a in enumerate((.6, 1.6, 2.25)): put(fx, ding(79+4*i), E(5, a), .1)
put(fx, pour(.9), E(6, .35), .3); put(fx, pour(.9), E(6, 1.25), .3); put(fx, ding(84), E(6, 2.15), .12)
for x, n in ((-.4, 22), (.4, 36)): [put(fx, tick(1700+22*k), E(7, .52+k*.062), .06, x) for k in range(n)]
put(fx, ding(83), E(7, 1.95), .11, -.4); put(fx, ding(88), E(7, 2.8), .16, .4)
put(fx, thud(), E(8, .48), .9); put(fx, rev(1.25), E(8, .5), .13, .2)
put(fx, pop(420), E(9, .3), .24, -.4); put(fx, pop(560), E(9, .45), .24, .4); put(fx, ding(84), E(9, 1.0), .07)
x = mus*duck[:, None]*.95+fx; x = x[:N]; x[-int(.35*SR):] *= np.linspace(1, 0, int(.35*SR))[:, None]
x = np.tanh(x*1.25); x *= .89/np.abs(x).max()
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes())
