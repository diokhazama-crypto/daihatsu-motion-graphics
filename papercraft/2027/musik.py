"""Musik dan efek suara asli untuk film "Menuju 2027" (45 dtk, 120 bpm). python musik.py keluar.wav"""
import sys, wave, numpy as np
SR, DUR = 48000, 45.0; N = int(SR*DUR); R = np.random.default_rng(7); L = np.zeros((N, 2)); WET = np.zeros((N, 2))
f = lambda m: 440*2**((m-69)/12)
def T(d): return np.arange(int(d*SR))/SR
def put(x, t, g=1., pan=0., wet=0.):
    i = int(t*SR); x = x[:max(0, N-i)]
    if i < 0 or not len(x): return
    s = np.stack([x*np.cos((pan+1)*np.pi/4), x*np.sin((pan+1)*np.pi/4)], 1)*g*1.3; L[i:i+len(x)] += s
    if wet: WET[i:i+len(x)] += s*wet
def filt(x, lo=None, hi=None):
    X = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1/SR)
    if hi: X = X/(1+(q/hi)**4)
    if lo: X = X*(1-1/(1+(q/lo)**4))
    return np.fft.irfft(X, len(x))
noise = lambda d: R.standard_normal(int(d*SR))
def kick(): t = T(.4); return np.sin(2*np.pi*(48*t+26*(1-np.exp(-t*28))/1.6))*np.exp(-t*8.5)+.15*filt(noise(.4), 1500, 6000)*np.exp(-t*160)
def clap(): t = T(.3); return filt(noise(.3), 900, 6500)*(np.exp(-t*20)+.6*np.exp(-np.abs(t-.014)*190))*.55
def hat(o=0): d = .22 if o else .06; t = T(d); return filt(noise(d), 7000)*np.exp(-t*(16 if o else 65))*.35
def boom(d=1.6, p=40): t = T(d); return (np.sin(2*np.pi*(p*t+18*(1-np.exp(-t*12))/2))*np.exp(-t*3.2)+.5*filt(noise(d), 40, 700)*np.exp(-t*6))
def saw(m, d, det=.10, n=5, hi=3000, a=.008, r=.12, seed=0):
    t = T(d); x = sum(2*(((f(m+det*(k-(n-1)/2))*t+((k*.37+seed*.13) % 1)) % 1))-1 for k in range(n))/n; return filt(x, 60, hi)*np.minimum(1, t/a)*np.minimum(1, (d-t)/r)
def pluck(m, d=.5, b=6): t = T(d); w = 2*np.pi*f(m)*t; return (np.sin(w)+.45*np.sin(2*w)*np.exp(-t*8)+.25*np.sin(3*w)*np.exp(-t*14))*np.exp(-t*b)*np.minimum(1, t/.003)
def bell(m, d=1.8): t = T(d); w = 2*np.pi*f(m)*t; return (np.sin(w)+.5*np.sin(2.76*w)*np.exp(-t*5)+.25*np.sin(5.4*w)*np.exp(-t*9))*np.exp(-t*2.6)
def riser(d, lo=300, hi=5000): t = T(d); x = noise(d); return (filt(x, lo, 1200)*(1-t/d)+filt(x, 1200, hi)*(t/d))*(t/d)**2.2
def whoosh(d=.5): t = T(d); return filt(noise(d), 300, 2600)*np.sin(np.pi*t/d)**2
def flap(): t = T(.16); return filt(noise(.16), 150, 1700)*np.exp(-t*30)*np.minimum(1, t/.004)
def sorak(d): t = T(d); x = filt(noise(d), 500, 2400)*(1+.35*np.sin(2*np.pi*5.3*t)+.25*np.sin(2*np.pi*3.1*t+1)); return x*np.minimum(1, t/.5)*np.minimum(1, (d-t)/1.0)
def petasan(seed):
    t = T(1.6); x = .9*np.sin(2*np.pi*(55*t+14*(1-np.exp(-t*16))/3))*np.exp(-t*5)+.6*filt(noise(1.6), 80, 2500)*np.exp(-t*9); y = np.zeros_like(x)
    for _ in range(45): i = int((.18+R.random()*1.0)*SR); c = filt(R.standard_normal(500), 3000)*np.exp(-np.arange(500)/70); y[i:i+500] += c*.35*(1-i/len(y))
    return x+y
CH = {'Am': [57, 60, 64], 'F': [53, 57, 60], 'C': [55, 60, 64], 'G': [55, 59, 62], 'Dm': [57, 62, 65], 'E': [56, 59, 64]}; BS = {'Am': 33, 'F': 29, 'C': 36, 'G': 31, 'Dm': 38, 'E': 28}; B = .5
K, CL, HH, HO = kick(), clap(), hat(), hat(1); duck = np.ones(N)
def drum(t0, t1, isi=1):
    for i in range(int(round((t1-t0)/B))):
        t = t0+i*B; put(K, t, .95); j = int(t*SR); e = T(.3); duck[j:j+len(e)] = np.minimum(duck[j:j+len(e)], (.35+.65*np.minimum(1, e/.24))[:max(0, N-j)])
        if i % 2: put(CL, t, .5, 0, .25)
        for k in range(4): put(HO if k == 2 else HH, t+k*B/4, (.5 if k == 2 else .34)*isi, .25*(-1)**k)
pad = np.zeros((N, 2)); _L = L
def harmoni(t0, seq, g=1., arp=True, hi=3000, up=0):
    global L
    for i, c in enumerate(seq):
        t = t0+i*2; L = pad
        for k, m in enumerate(CH[c]): put(saw(m+up, 2.02, hi=hi, seed=k), t, .15*g, (k-1)*.5, .35)
        for k in range(8): put(saw(BS[c]+(12 if k % 4 == 3 else 0), .24, n=2, hi=520, r=.04), t+k*B/2, .5*g)
        if arp:
            n = CH[c]+[CH[c][0]+12, CH[c][1]+12]
            for k in range(16): put(pluck(n[[0, 2, 3, 1, 4, 2, 3, 1][k % 8]]+12+up, .3, 11), t+k*B/4, .13*g, .45*(-1)**k, .4)
        L = _L
def lagu(t0, notes, g=.3, up=0, fn=None):
    for b, m, d in notes: put(saw(m+up, d*B+.06, n=3, det=.07, hi=4200, r=.08, seed=m), t0+b*B, g*.8, 0, .4); put(pluck(m+12+up, d*B+.3, 5), t0+b*B, g*.4, .1, .4)
# --- 1: malam terakhir 2026
for k, m in enumerate([45, 52, 57, 60]): t = T(6.1); put(saw(m, 6.1, hi=900, a=1.2, r=.4, seed=k)*(.5+.5*t/6.1), 0, .17, (k-1.5)*.3, .5)
for i, m in enumerate([69, 72, 76, 74, 72, 76, 81, 79]): put(bell(m), .5+i*.5, .13, .4*(-1)**i, .7)
for t in [0, 2, 4]: put(boom(), t, .55, 0, .4)
for t in np.arange(.15, 2.2, .11): put(flap(), t, .3+.15*R.random(), R.uniform(-.7, .7), .2)
for t in [4.5, 5, 5.5]: put(K, t, .9); put(CL, t, .4, 0, .5); put(pluck(81, .3, 12), t, .2, .2, .4)
t = T(1.6); mesin = filt(2*((np.cumsum(55+75*np.minimum(1, t/1.2)**1.5)/SR) % 1)-1, 50, 480)*np.sin(np.pi*np.minimum(1, t/1.6))**.6; put(mesin, 5.5, .36); put(riser(2), 4, .28, 0, .3)
put(boom(2, 44), 6, .85, 0, .5); drum(6, 10); harmoni(6, ['Am', 'F']); lagu(6, [(0, 69, 1), (1, 72, 1), (2, 76, 1.5), (3.5, 74, .5), (4, 72, 1), (5, 69, 1), (6, 77, 1.5), (7.5, 76, .5)])
for i in range(4): put(flap(), 6.5+i*.13, .8, -.4+i*.25, .3)
# --- 2: badai dan rintangan
t = T(12.); hujan = filt(noise(12.), 1800, 9000)*np.minimum(1, t)*np.clip((11-t)/3, 0, 1); put(hujan, 10, .05, -.5); put(np.roll(hujan, 9000), 10, .05, .5)
put(boom(2.5, 36), 10, .7, 0, .6); drum(10, 21.5); harmoni(10, ['Am', 'Dm', 'F', 'E', 'F', 'G'], hi=2600)
lagu(10, [(0, 76, 1), (1, 76, .5), (1.5, 74, .5), (2, 72, 1), (3, 69, 1), (4, 77, 1), (5, 77, .5), (5.5, 76, .5), (6, 74, 2), (8, 77, 1), (9, 77, .5), (9.5, 79, .5), (10, 81, 1.5), (11.5, 79, .5), (12, 80, 1), (13, 76, 1), (14, 71, 2), (16, 72, 1), (17, 74, .5), (17.5, 77, .5), (18, 81, 1.5), (19.5, 79, .5), (20, 79, 1), (21, 83, 1), (22, 86, 2)])
for h in [12, 14, 16]: put(whoosh(.5), h-.42, .5, .2, .2); put(boom(1.8, 42), h, .95, 0, .5); put(filt(noise(.5), 200, 5000)*np.exp(-T(.5)*11), h, .45, 0, .4)
for i in range(6): a = 10+(61-3+i*8-5.1-11+66)/15+.42; put(boom(.5, 70), a, .45, -.3+.12*i, .2); put(flap(), a, .9, 0, .2)
# --- 3: hitung mundur dan 2027
put(riser(1.9), 20.1, .3, 0, .3); put(boom(2, 44), 22, .8, 0, .5); drum(22, 25.5); harmoni(22, ['Am', 'F']); put(sorak(7.2), 22, .09, -.3, .4); put(sorak(5.5), 28.9, .17, .2, .5)
lagu(22, [(0, 69, .5), (.5, 72, .5), (1, 76, 1), (2, 69, .5), (2.5, 72, .5), (3, 77, 1), (4, 69, .5), (4.5, 72, .5), (5, 79, 1), (6, 81, 1)])
for h in [26, 27, 28]: put(boom(1.4, 46), h, 1., 0, .5); put(CL, h, .7, 0, .6); put(bell(76+(h-26)*3), h, .2, 0, .6); put(whoosh(.45), h-.4, .5, 0, .2)
t0 = 25.5
for k in range(56): put(CL, t0+3.4*(1-(1-k/56)**1.0), .05+.2*(k/56)**2, 0, .2)
put(riser(3.2, 200, 9000), 25.8, .5, 0, .4)
put(boom(3, 38), 29, 1.1, 0, .7); drum(29, 33); harmoni(29, ['C', 'G'], 1.1, hi=3800); lagu(29, [(0, 79, 1), (1, 76, .5), (1.5, 79, .5), (2, 84, 1.5), (3.5, 83, .5), (4, 83, 1), (5, 79, .5), (5.5, 83, .5), (6, 86, 2)], .33)
for i in range(4): put(flap(), 29+i*.25, .9, -.5+i*.33, .3)
for i, a in enumerate([7, 7.5, 8, 8.25, 8.5, 9, 9.25, 9.5, 10, 10.25, 10.5]): put(petasan(i), 22+a, .42, [-.6, .5, 0, -.8, .3, -.3, .8, -.6, .1, .6, -.4][i], .5)
# --- 4: fajar 2027
put(boom(2.5, 44), 33, .7, 0, .6); drum(33, 41, .9); harmoni(33, ['C', 'G', 'Am', 'F'], 1.1, hi=3800); harmoni(41, ['C'], 1., hi=3600); drum(41, 43)
lagu(33, [(0, 76, 1), (1, 79, 1), (2, 84, 1.5), (3.5, 83, .5), (4, 83, 1), (5, 79, 1), (6, 74, 2), (8, 76, 1), (9, 79, 1), (10, 81, 1.5), (11.5, 79, .5), (12, 77, 1), (13, 81, 1), (14, 84, 2), (16, 84, 1), (17, 79, .5), (17.5, 84, .5), (18, 88, 2)], .33)
for h in [34, 35.5, 37]: put(bell(84), h, .16, .3, .6); put(whoosh(.4), h, .35, .3, .2); put(flap(), h+.25, .8, .3, .2)
for i in range(4): put(flap(), 41.5+i*.125, .9, -.4+i*.27, .3)
put(sorak(4.2), 40.6, .14, 0, .5)
for h in [41.8, 42.8]: put(petasan(h), h, .25, .2, .4)
put(boom(2.2, 44), 43, 1., 0, .7); put(K, 43, 1)
for k, m in enumerate([36, 48, 55, 60, 64, 67, 72]): put(saw(m, 2., hi=3200, a=.01, r=1.6, seed=k), 43, .15, (k-3)*.2, .6)
for i, m in enumerate([72, 76, 79, 84, 88]): put(bell(m, 2), 43+i*.09, .16, -.4+i*.2, .7)
L += pad*duck[:, None]
ir = np.stack([filt(R.standard_normal(int(1.9*SR)), 250, 5200)*np.exp(-T(1.9)*3.4) for _ in (0, 1)], 1); ir /= np.sqrt((ir**2).sum(0)); n = 2**int(np.ceil(np.log2(N+len(ir))))
WET2 = np.stack([np.fft.irfft(np.fft.rfft(WET[:, c], n)*np.fft.rfft(ir[:, c], n), n)[:N] for c in (0, 1)], 1); X = L+.55*WET2
X = np.tanh(X*.62/np.percentile(np.abs(X), 99.3)*1.15); e = np.minimum(1, (DUR-np.arange(N)/SR)/.5); X = X*e[:, None]; X *= .89/np.abs(X).max()
with wave.open(sys.argv[1], 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((X*32767).astype('<i2').tobytes())
