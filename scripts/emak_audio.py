"""Musik dan efek suara "1000 Sales vs 1000 Emak-Emak", semuanya disintesis di sini (tanpa rekaman orang lain).
python scripts/emak_audio.py [folder keluaran]   -> musik.wav, sfx.wav, campuran.wav. Suara asli tidak diubah."""
import sys, os, json, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly
from scipy.ndimage import minimum_filter1d, uniform_filter1d
SR = 48000; AKAR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); W = json.load(open(f'{AKAR}/src/emak/waktu.json')); DUR = W['durasi']/30; L = int(DUR*SR); R = np.random.default_rng(7)
T = lambda d: np.arange(int(d*SR))/SR
saring = lambda x, f, j: sosfilt(butter(2, f, j, fs=SR, output='sos'), x, axis=0)
noise = lambda t: R.standard_normal(len(t)); nada = lambda t, f: np.sin(2*np.pi*np.cumsum(np.broadcast_to(f, t.shape))/SR); f0 = lambda m: 440*2**((m-69)/12)
def taruh(B, s, x, g=1, pan=0):
    i = int(s*SR)
    if i < 0 or i >= L: return
    x = x[:L-i]; B[i:i+len(x), 0] += x*g*np.sqrt((1-pan)/2)*1.414; B[i:i+len(x), 1] += x*g*np.sqrt((1+pan)/2)*1.414

# ---------------------------------------------------------------- alat musik
def tendang(): t = T(.28); return nada(t, 48+110*np.exp(-t/.025))*np.exp(-t/.10)
def tepuk(): t = T(.18); e = sum(np.where(t >= d, np.exp(-(t-d)/.012), 0) for d in (0, .011, .022))+np.exp(-t/.05); return saring(noise(t), [900, 5200], 'band')*e*.45
def desis(d=.035): t = T(.09); return saring(noise(t), 7000, 'high')*np.exp(-t/d)*.4
def gendang(b=1): t = T(.22); return nada(t, (190 if b else 118)*(1+.9*np.exp(-t/.02)))*np.exp(-t/(.055 if b else .10))+saring(noise(t), [600, 2400], 'band')*np.exp(-t/.008)*.3
def bas(m, d): t = T(d); f = f0(m); return np.tanh(1.8*(nada(t, f)+.35*nada(t, 2*f)))*np.minimum(1, t/.006)*np.exp(-t/(d*.8))*np.minimum(1, (d-t)/.01)*.6
def petik(m, d=.4): t = T(d); f = f0(m); return sum(a*nada(t, f*k)*np.exp(-t*k**.7/.13) for k, a in ((1, .6), (2, .3), (3, .2), (5.0, .08)))*np.minimum(1, t/.002)
def suling(m, d): t = T(d); f = f0(m)*(1+.007*np.sin(2*np.pi*5.8*t)*np.minimum(1, t/.12)); return (nada(t, f)+.22*nada(t, 2*f)+.06*nada(t, 3*f)+.05*saring(noise(t), [1500, 4500], 'band'))*np.minimum(1, t/.02)*np.minimum(1, (d-t)/.04)*.5
def terompet(m, d): t = T(d); f = f0(m)*(1+.012*np.exp(-t/.03)); x = sum(nada(t, f*k)/k for k in range(1, 9)); return saring(x, 4200, 'low')*np.minimum(1, t/.02)*np.minimum(1, (d-t)/.05)*.32

BPM = 132; KT = 60/BPM; N8 = KT/2
MOL = [45, 45, 41, 43]                                                             # A minor: Am Am F G; lagu buatan sendiri
LAGU = [69, None, 72, 71, 69, None, 64, None, 65, 67, 69, None, 72, None, 71, 67, 69, None, 72, 74, 76, None, 74, 72, 71, None, 67, 71, 69, None, None, None]
def musik():
    B = np.zeros((L, 2)); n = int(DUR/N8); stop = 65.2
    joget = lambda s: 63.0 <= s < stop
    for i in range(n):
        s = i*N8; q = i % 8; akor = MOL[(i//8) % 4]
        if s >= stop: break
        J = joget(s); tegang = 2.46 <= s < 4.3 or 23.36 <= s < 25.3 or 57.2 <= s < 60.7
        if tegang:
            if q % 4 == 0: taruh(B, s, gendang(0), .7)
            continue
        if J or q % 2 == 0: (J and q % 2 == 0 or q in (0, 4)) and taruh(B, s, tendang(), 1.0 if J else .8)
        if q in (2, 6): taruh(B, s, tepuk(), .8 if J else .55)
        taruh(B, s, desis(), .5, .25)
        for d, b, g in ((0, 0, .5), (3, 1, .55), (5, 1, .45), (6, 0, .4), (7, 1, .6)):                         # gendang koplo ringan
            if q == d: taruh(B, s, gendang(b), g*(1.3 if J else .8), -.2)
        if q == 7: taruh(B, s+N8/2, gendang(1), .4, -.2)
        if q in (0, 3, 6): taruh(B, s, bas(akor-12+(12 if q == 3 else 0), N8*(2.6 if q != 6 else 1.8)), .85)
        if q in (2, 6) or J and q % 2: [taruh(B, s, petik(akor+12+k), .20, .3) for k in (0, 3 if akor == 45 else 4, 7)]
        m = LAGU[i % 32]
        if m and not J: taruh(B, s, petik(m, .5), .34, -.25)
        if m and J: taruh(B, s, suling(m+12, N8*1.7), .55); taruh(B, s, terompet(m, N8*1.2), .45, .2)
    for r in W['ronde']:                                                                                      # pembuka ronde: terompet pendek
        s = r['mulai']/30
        for k, (m, d) in enumerate(((64, .12), (69, .12), (76, .42))): taruh(B, s+.13*k, terompet(m, d), .9); taruh(B, s+.13*k, terompet(m-5, d), .6)
    e = np.ones(L); i = int(stop*SR); h = int(.03*SR); e[i:i+h] = np.linspace(1, 0, h); e[i+h:] = 0; B *= e[:, None]
    s = 67.75                                                                                                 # penutup: nada tanya
    for k, (m, d) in enumerate(((69, .16), (72, .16), (75, .16), (78, .9))): taruh(B, s+.19*k, petik(m, .8), .8); taruh(B, s+.19*k, terompet(m-12, d), .5)
    taruh(B, s+.57, gendang(0), 1); taruh(B, s+.57, tendang(), 1); return B

# ---------------------------------------------------------------- efek
def wus(d=.32, lo=500, hi=4500): t = T(d); return saring(saring(noise(t), hi, 'low'), lo, 'high')*np.sin(np.pi*t/d)**2*.5
def gebrak(): t = T(.5); return nada(t, 55+90*np.exp(-t/.03))*np.exp(-t/.12)+saring(noise(t), 1800, 'low')*np.exp(-t/.03)*.9
def pop(f=620): t = T(.12); return nada(t, f+900*t/.12)*np.exp(-t/.04)
def ting(f=1318, d=.9): t = T(d); return sum(a*nada(t, f*m)*np.exp(-t/(.35/m**.5)) for m, a in ((1, .6), (2, .22), (3.01, .12)))*np.minimum(1, t/.002)
def boing(): t = T(.45); return nada(t, 170+120*np.exp(-t/.12)+26*np.sin(2*np.pi*11*t))*np.exp(-t/.16)
def getar(d): t = T(d); return np.tanh(2*nada(t, 168))*(.6+.4*np.sin(2*np.pi*31*t))*np.minimum(1, (d-t)/.03)*np.minimum(1, t/.01)*.35
def gores(): t = T(.45); f = 900*np.exp(-t/.13)+80; return (saring(noise(t), [500, 5000], 'band')*.6+np.tanh(2*nada(t, f))*.4)*np.minimum(1, (.45-t)/.05)
def suara_orang(d, tinggi, n, naik=1.12, vokal=(850, 1300)):
    """banyak suara 'hooo/yeee' buatan: gelombang gergaji berformant"""
    t = T(d); x = np.zeros(len(t))
    for _ in range(n):
        f = tinggi*2**R.uniform(-.35, .35)*(1+(naik-1)*np.sin(np.pi*np.minimum(1, t/d*R.uniform(.8, 1.3))))*(1+.012*np.sin(2*np.pi*R.uniform(4.5, 7)*t+R.uniform(0, 6))); p = np.cumsum(f)/SR+R.random(); a = R.uniform(0, .12); x += (2*(p % 1)-1)*np.clip((t-a)/.08, 0, 1)
    y = sum(g*saring(x, [v*.82, v*1.2], 'band') for v, g in zip((*vokal, 2800), (1, .8, .35))); return y/n**.5*np.minimum(1, (d-t)/(d*.45))
def sorak(d=1.4, emak=True): return suara_orang(d, 330 if emak else 165, 26, 1.25, (820, 1500) if emak else (650, 1150))*1.3+saring(noise(T(d)), [900, 4200], 'band')*np.sin(np.pi*T(d)/d)**.8*.30+tepukan(d)
def tepukan(d, k=90):
    x = np.zeros(int(d*SR))
    for _ in range(int(k*d)): i = int(R.uniform(0, d-.03)*SR); n = 900; x[i:i+n] += (saring(R.standard_normal(n), [1000, 4000], 'band')*np.exp(-np.arange(n)/130)*R.uniform(.2, .6))[:len(x)-i]
    return x*np.minimum(1, (d-T(d)[:len(x)])/(d*.4))
def lari(d):
    x = np.zeros(int(d*SR)); u = np.arange(len(x))/len(x)
    for _ in range(int(120*d)): i = int(R.uniform(0, d-.1)*SR); t = T(.09); y = nada(t, R.uniform(55, 120))*np.exp(-t/.02); x[i:i+len(y)] += y*R.uniform(.2, .6)
    return x+saring(noise(T(d)), 260, 'low')*1.2
def petir(): t = T(1.6); k = saring(noise(t), 1500, 'high')*np.exp(-t/.035)*1.1; g = saring(noise(t), 220, 'low')*np.exp(-t/.5)*(1+.6*np.sin(2*np.pi*7*t+2*np.sin(9*t)))*3.4; return k+g*np.minimum(1, t/.03)
def ledak(): t = T(1.1); return np.tanh(2.2*(saring(noise(t), 900*1.0, 'low')*np.exp(-t/.20)*1.6+nada(t, 38+70*np.exp(-t/.05))*np.exp(-t/.25)))+saring(noise(t), 3000, 'high')*np.exp(-t/.03)*.6
def kembang_api():
    t = T(.45); a = nada(t, 900+1500*t/.45)*np.sin(np.pi*t/.45)*.12; b = ledak()*.55; x = np.zeros(int(1.9*SR)); x[:len(a)] += a; x[len(a):len(a)+len(b)] += b
    for _ in range(45): i = int((.52+R.uniform(0, .9))*SR); n = 500; x[i:i+n] += saring(R.standard_normal(n), 3500, 'high')*np.exp(-np.arange(n)/70)*R.uniform(.1, .35)
    return x
def ketuk(): t = T(.12); return nada(t, 260+160*np.exp(-t/.01))*np.exp(-t/.022)+saring(noise(t), 1500, 'low')*np.exp(-t/.010)*.6
def pintu(): t = T(.32); return saring(noise(t), 900, 'low')*np.exp(-t/.05)*1.4+nada(t, 92)*np.exp(-t/.09)
def motor(d, a=70, b=120): t = T(d); f = a+(b-a)*np.sin(np.pi*t/d); return saring(np.tanh(3*nada(t, f)+1.5*nada(t, f*2.01))*(.7+.3*nada(t, f/2)), 1600, 'low')*np.sin(np.pi*t/d)**.6*.5
def klakson(): t = T(.16); return np.tanh(3*(nada(t, 520)+nada(t, 655)))*np.minimum(1, t/.006)*np.minimum(1, (.16-t)/.02)*.35
def gemuruh(d): t = T(d); return saring(noise(t), 90, 'low')*5*(1+.5*np.sin(2*np.pi*11*t))*np.minimum(1, t/.1)*np.minimum(1, (d-t)/.1)
def guling(d): t = T(d); w = .5+.5*np.sin(2*np.pi*(2.3*t)); return (saring(noise(t), [180, 700], 'band')*(.4+.6*w)*1.2+sum(nada(t, f)*.12*np.clip(np.sin(2*np.pi*2.3*t+p), 0, 1)**6 for f, p in ((210, 0), (330, 1.9))))*np.minimum(1, t/.15)*np.minimum(1, (d-t)/.5)
def glek(): t = T(.16); return nada(t, 240+260*t/.16)*np.sin(np.pi*t/.16)
def berkilau(): x = np.zeros(int(1.3*SR)); [x.__setitem__(slice(int(i*.07*SR), int(i*.07*SR)+len(ting(f, .7))), x[int(i*.07*SR):int(i*.07*SR)+len(ting(f, .7))]+ting(f, .7)) for i, f in enumerate((1568, 1976, 2349, 3136))]; return x*.6
def krik(): t = T(.5); return nada(t, 4300)*(np.sin(2*np.pi*38*t) > 0)*(np.sin(2*np.pi*5*t) > -.3)*.12

def efek():
    B = np.zeros((L, 2)); p = lambda s, x, g=1, q=0: taruh(B, s, x, g, q)
    p(0, lari(2.5), .8); p(.1, sorak(2.2, False), .35, -.6); p(.15, sorak(2.2), .35, .6); p(2.46, petir(), .9); p(3.35, petir(), .6)
    for r in W['ronde']: p(r['mulai']/30-.05, gebrak(), .6); p(r['selesai']/30-.12, wus(), .45)
    p(6.42, wus(.2), .5); p(7.2, ting(1046), .5); p(8.24, wus(.25), .5); p(9.18, ting(1568), .4); p(9.96, boing(), .5); p(10.9, wus(.3), .5); p(11.9, wus(.5, 300, 3500), 1.0); p(12.28, gebrak(), .6); p(12.6, lari(2.0), .8)
    for s, e in ((14.72, 1), (25.4, 1), (34.6, 1), (44.1, 0), (55.5, 1)): p(s, sorak(1.35, bool(e)), .8 if e else .9); p(s+.02, ting(1318), .6); p(s, gebrak(), .4)
    for i in range(6): p(18.3+.62*i, wus(.3, 900, 6000), .28, .5-.2*i)
    for i in range(12): p(18.4+.33*i, saring(R.standard_normal(700), 2500, 'high')*np.exp(-np.arange(700)/90), .22, .35)                 # kuaci
    for s in (20.25, 21.02, 21.7): p(s, pop(700), .5)
    p(22.4, pop(), .35); p(22.75, berkilau(), .6); p(23.3, gores(), .5); p(23.5, motor(1.5), .6, .5); p(24.75, klakson(), .8, .3); p(24.95, klakson(), .8, .3)
    for i in range(15): p(28.75+.115*i, wus(.16, 900, 7000), .28, R.uniform(-.8, .8)); p(28.8+.115*i, pop(R.uniform(600, 1000)), .22, R.uniform(-.8, .8))
    for i in range(40): p(30.6+.06*i, pop(R.uniform(420, 1300)), .16+.004*i, R.uniform(-.9, .9))
    p(33.1, getar(.72), .9); p(33.84, ledak(), 1.0); p(34.0, ledak(), .5, -.5); p(34.12, ledak(), .5, .5)
    p(38.7, ketuk(), .9); p(38.82, pintu(), .9); p(39.3, wus(.25), .5); [p(39.35+.13*i, saring(R.standard_normal(1600), [1200, 6000], 'band')*np.exp(-np.arange(1600)/350), .35) for i in range(7)]
    s, d = 40.35, .34
    while s < 41.75: p(s, ketuk(), .6); p(s+min(.1, d*.4), pintu(), .75, R.uniform(-.5, .5)); s += d; d = max(.055, d*.8)
    p(41.8, ting(1760), .7); p(42.5, boing(), .3); p(43.7, ting(2093), .6)
    for s in (48.6, 49.75, 51.1): p(s, wus(.35), .6); p(s+.12, boing(), .35)
    p(51.5, glek(), .8); p(51.66, glek(), .6); p(51.8, glek(), .5); p(52.75, gebrak(), .8); p(53.0, gebrak(), .5); p(54.55, gores(), .5); p(54.7, wus(.45, 300, 4000), .9); p(55.02, sorak(.45), .4)
    for s, q in ((55.75, -.4), (56.3, .5), (56.85, 0)): p(s, kembang_api(), .55, q)
    s, d = 57.5, .13
    while s < 58.85: p(s, ketuk(), .75, (s-58.1)*1.1); s += d; d = max(.045, d*.93)
    p(58.8, gebrak(), .9); p(59.05, krik(), .7, .4); p(61.8, berkilau(), .8); [p(62.05+.14*i, pop(700+130*i), .35) for i in range(4)]; p(62.35, sorak(.75, False), .7)
    p(63, gemuruh(2.2), .8); p(63.0, sorak(2.2, False), .5); [p(63+KT*i, gebrak(), .35) for i in range(5)]
    p(65.17, gores(), 1.0); p(65.55, guling(2.0), .75, .2); p(67.55, wus(.3), .4); return B

if __name__ == '__main__':
    D = sys.argv[1] if len(sys.argv) > 1 else f'{AKAR}/public/sales-vs-emak'; v, sr = sf.read(f'{AKAR}/public/sales-vs-emak/vo.wav'); v = resample_poly(v, SR//sr, 1); v = np.pad(v, (0, max(0, L-len(v))))[:L]
    diam = uniform_filter1d(np.abs(v), int(.12*SR)) < .006; rv = np.sqrt(np.mean(v[~diam]**2)); m, e = musik(), efek()
    a = uniform_filter1d((~diam).astype(float), int(.10*SR)); a = np.clip(a*1.5, 0, 1); t = np.arange(L)/SR
    lev = lambda x: x/np.sqrt(np.mean(x[np.abs(x).max(1) > 1e-4]**2)); keras = np.where((t > 62.9) & (t < 65.25), 1.9, 1.0)               # musik kecil saat ada suara, besar saat joget
    m = lev(m)*rv*(.60*(1-a)+.17*a*keras)[:, None]; e = np.tanh(e*.8)*rv*(2.7-1.1*a)[:, None]; x = m+e; g = .84/max(np.abs(v).max(), 1e-6) if np.abs(v).max() > .84 else 1; v = v*g
    k = np.minimum(1, (np.maximum(.96-np.abs(v), .05)[:, None]/np.maximum(np.abs(x), 1e-6)).min(1)); n = int(.008*SR); k = uniform_filter1d(minimum_filter1d(k, 2*n+1), n)[:, None]; m *= k; e *= k; c = v[:, None]+m+e
    sf.write(f'{D}/musik.wav', m, SR, 'PCM_16'); sf.write(f'{D}/sfx.wav', e, SR, 'PCM_16'); sf.write(f'{D}/campuran.wav', c, SR, 'PCM_16'); db = lambda y: round(float(20*np.log10(np.sqrt(np.mean(y**2))+1e-9)), 1)
    print('volume suara', round(g, 3), 'puncak', round(float(np.abs(c).max()), 3), 'suara', db(v[~diam]), 'musik saat suara', db(m[~diam]), 'efek saat suara', db(e[~diam]), 'musik saat jeda', db(m[diam]))
    for x, y in ((0, 2.4), (14.7, 16), (28.7, 33), (33.8, 34.5), (57.4, 58.9), (63, 65.1), (65.4, 67.4)): i, j = int(x*SR), int(y*SR); print(x, y, 'suara', db(v[i:j]), 'musik', db(m[i:j]), 'efek', db(e[i:j]))
