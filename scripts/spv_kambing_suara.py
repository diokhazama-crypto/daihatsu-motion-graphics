"""Suara "SPV Baru Kami": potong jeda vo.wav, jadwal shot, efek suara dan musik sintesis (tanpa sampel orang lain).
python scripts/spv_kambing_suara.py   -> public/spv-kambing/{vo_potong,efek,musik}.wav dan src/spv/jadwal.json"""
import json, os, wave
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, resample_poly
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); D = f'{A}/public/spv-kambing'; SR = 48000; FPS = 30; R = np.random.default_rng(3); pi = np.pi
AWAL, EKOR, BATAS, SISA = .9, 1.9, .58, .42                                              # jeda pembuka (gebrakan), penutup (kunyahan), batas jeda, sisa jeda sesudah dipotong

# ---- potong jeda
w_ = wave.open(f'{D}/vo.wav'); sr = w_.getframerate(); assert w_.getsampwidth() == 2; v = np.frombuffer(w_.readframes(w_.getnframes()), np.int16).astype(float).reshape(-1, w_.getnchannels()).mean(1)/32768; g = np.gcd(sr, SR); v = resample_poly(v, SR//g, sr//g)
h = SR//100; n = len(v)//h; lv = 20*np.log10(np.abs(v[:n*h].reshape(n, h)).max(1)+1e-9); diam = lv < -38; buang = []; i = 0
while i < n:
    if diam[i]:
        j = i
        while j < n and diam[j]: j += 1
        if (j-i)/100 > BATAS and i > 0 and j < n: m = ((j-i)/100-SISA)/2; c = (i+j)/200; buang.append((c-m, c+m))
        i = j
    else: i += 1
def peta(t): return AWAL+t-sum(min(max(t-a, 0), b-a) for a, b in buang)
pot = []; k = 0; fd = int(.008*SR)
for a, b in buang+[(len(v)/SR, None)]:
    s = v[int(k*SR):int(a*SR)].copy(); s[:fd] *= np.linspace(0, 1, fd); s[-fd:] *= np.linspace(1, 0, fd); pot.append(s); k = b
v = np.concatenate([np.zeros(int(AWAL*SR))]+pot); v *= .89/np.abs(v).max()
kal = json.load(open(f'{A}/src/spv/transkrip.json'))
for s in kal:                                                                         # satukan 'SPV' + '-nya'
    w = []
    for q, a, b in s['kata']: w = w[:-1]+[[w[-1][0]+q, w[-1][1], b]] if q.startswith('-') and w else w+[[q, a, b]]
    s['kata'] = w
EJA = lambda q: q.replace('Pickup-nya', 'Pikapnya').replace('pickup', 'pikap').replace('jenderal', 'Jenderal').replace('Juragan Kambing', 'juragan kambing').replace('Juragan', 'juragan').replace('Kambing', 'kambing')      # ejaan saja, kata sama
K = [dict(teks=EJA(s['teks']), a=round(peta(s['mulai']), 3), b=round(peta(s['selesai']), 3), kata=[dict(t=EJA(w), a=round(peta(x), 3), b=round(peta(y), 3)) for w, x, y in s['kata']]) for s in kal]
awal = lambda q: next(s for s in K if s['teks'].lower().startswith(q.lower())); T = lambda q, d=-.10: awal(q)['a']+d; akhir = lambda q: awal(q)['b']
siap = [s for s in K if s['teks'].startswith('Siap')]
SHOT = [('a1b', 0), ('a1', siap[0]['a']-.12), ('a2', T('Tiga jam', -.45)), ('a3', T('Satu tim', -.18)), ('a4a', T('Kalian', -.10)), ('a4b', T('Kalian', .85)), ('a4c', T('Dio, urus')), ('a5', akhir('Paling')+.15), ('a6a', T('Ini, Pak', -.18)), ('a6b', T('Ayah', -.10)), ('a7', T('Ambil')), ('a8a', T('Pikapnya')), ('a8b', T('Dia yang')), ('a9a', akhir('Dia yang')+.12), ('a9b', T('Siap, Bos', -.12)), ('a10a', T('Bos, ini')), ('a10b', T('SPK saya', -.30)), ('a10c', T('Dia nggak'))]
AKHIR = K[-1]['b']+EKOR; N = int(AKHIR*SR)
S0 = {n: round(t, 3) for n, t in SHOT}
json.dump(dict(durasi=round(AKHIR, 3), shot=[dict(nama=n, a=round(t, 3), b=round((SHOT+[(0, AKHIR)])[i+1][1], 3)) for i, (n, t) in enumerate(SHOT)], kalimat=K), open(f'{A}/src/spv/jadwal.json', 'w'), ensure_ascii=False, indent=1)

# ---- alat sintesis
tt = lambda d: np.arange(int(d*SR))/SR
def saring(x, lo=None, hi=None, o=2): return sosfilt(butter(o, [lo, hi] if lo and hi else lo or hi, 'band' if lo and hi else 'high' if lo else 'low', fs=SR, output='sos'), x)
bising = lambda d: R.standard_normal(int(d*SR)); env = lambda t, a, d: np.minimum(1, t/a)*np.exp(-t/d); puncak = lambda x, p: x*p/(np.abs(x).max()+1e-9)
efek, musik = np.zeros(N), np.zeros(N)
def taruh(L, x, t, p=1.0):
    i = int(t*SR); x = puncak(x, p); j = max(0, -i); i = max(0, i); q = min(len(x)-j, len(L)-i)
    if q > 0: L[i:i+q] += x[j:j+q]
def gebrak(b=1.0):
    t = tt(.9); x = np.sin(2*pi*(48*t+26*(1-np.exp(-t/.03))*.03*5))*env(t, .002, .13)*1.2+saring(bising(.9), 300, 3800)*env(t, .001, .035)*.9+saring(bising(.9), 90, 420)*env(t, .002, .09)*1.4
    for f, d in ((183, .10), (287, .07), (451, .05)): x += .35*np.sin(2*pi*f*t)*env(t, .001, d)
    for _ in range(int(9*b)): u = R.uniform(.05, .5); q = tt(.12); y = np.sin(2*pi*R.uniform(1800, 5200)*q)*env(q, .001, .022)*.16*(1-u); i = int(u*SR); x[i:i+len(y)] += y[:len(x)-i]   # gelas bergetar
    return np.tanh(x*1.4)
def embek(d=.95, f0=250, getar=8.2, serak=.25):
    """mbeeek: pita suara kasar bergetar melewati tiga forman"""
    t = tt(d); u = t/d; tr = np.sin(2*pi*getar*t+.6*np.sin(2*pi*1.7*t)); f = f0*(1+.10*np.sin(pi*u**.7)-.16*u)*(1+.055*tr); ph = np.cumsum(f)/SR; x = np.zeros(len(t))
    for k in range(1, 26): x += np.sin(2*pi*k*ph+k*.3)/k**.75
    x = x*(1+serak*saring(bising(d), None, 700)*3)+.10*bising(d); a = np.minimum(1, t/.05)*np.minimum(1, (d-t)/.14)*(.50+.50*(.5+.5*tr)**.8); m = np.clip((t-.03)/.10, 0, 1)                                  # m- dibuka ke -e-
    b = saring(x, 250, 480)*1.1; e = saring(x, 560, 860)*1.0+saring(x, 1500, 2150)*1.1+saring(x, 2500, 3300)*.55; return np.tanh((b*(1-.6*m)+e*m)*a*1.1)
def kunyah(nn=5, jarak=.27):
    x = np.zeros(int((nn*jarak+.3)*SR))
    for k in range(nn):
        for dt, p in ((0, 1), (.09, .6)):
            for _ in range(7): d = R.uniform(.012, .035); y = saring(bising(d), R.uniform(500, 900), R.uniform(2400, 4800))*np.hanning(int(d*SR))*p*R.uniform(.4, 1); i = int((k*jarak+dt+R.uniform(0, .05))*SR); x[i:i+len(y)] += y
            q = tt(.07); y = np.sin(2*pi*(170-600*q)*q)*env(q, .004, .02)*.35*p; i = int((k*jarak+dt)*SR); x[i:i+len(y)] += y
    return x
def wus(d=.32, naik=True):
    t = tt(d); x = bising(d); u = t/d; u = u if naik else 1-u; return (saring(x, 300, 900)*(1-u)+saring(x, 1200, 5000)*u)*np.sin(pi*t/d)**2
def hentak():                                                                          # aksen zoom punchline
    t = tt(.6); return np.sin(2*pi*(62*t+2.2*(1-np.exp(-t/.05))))*env(t, .003, .16)+.25*saring(bising(.6), 200, 2000)*env(t, .001, .03)
def pop(f=620): t = tt(.12); return np.sin(2*pi*(f*t+900*t*t))*env(t, .003, .03)
def kresek_(d=.55):
    x = np.zeros(int((d+.1)*SR))
    for _ in range(46): q = R.uniform(.004, .016); y = saring(bising(q+.004), 2200, 9000)*np.hanning(int((q+.004)*SR))*R.uniform(.2, 1); i = int(R.uniform(0, d)*SR); x[i:i+len(y)] += y
    return x
def detik(): t = tt(.05); return np.sin(2*pi*2400*t)*env(t, .0005, .006)+.6*np.sin(2*pi*950*t)*env(t, .0005, .010)
def ketik(): t = tt(.05); return saring(bising(.05), 1500, 6000)*env(t, .0008, .007)
def plak(): t = tt(.18); return saring(bising(.18), 500, 3200)*env(t, .001, .022)+.5*np.sin(2*pi*210*t)*env(t, .001, .03)
def nada(f, d=.35): t = tt(d); return sum(np.sin(2*pi*f*k*t)*np.exp(-t*(7+4*k))/k**1.5 for k in range(1, 6))*np.minimum(1, t/.003)       # petikan senar
def bas(f, d=.30): t = tt(d); return (np.sin(2*pi*f*t)+.35*np.sin(4*pi*f*t)+.12*np.sin(6*pi*f*t))*np.minimum(1, t/.012)*np.exp(-t*7)
def ding(f=1318): t = tt(1.0); return sum(np.sin(2*pi*f*k*t)*np.exp(-t*(3+2*k))*a for k, a in ((1, 1), (2.76, .4), (5.4, .15)))

# ---- efek per shot
s = S0; taruh(efek, embek(.62, 270, 8.6), .02, .42); taruh(efek, gebrak(), .55, .85); [taruh(efek, pop(300+60*i), s['a1']+.02*i, .10) for i in range(3)]
taruh(efek, wus(.5, False), s['a2']-.2, .30); [taruh(efek, detik(), s['a2']+.10+.17*i*(1-.03*i), .16) for i in range(9)]
taruh(efek, gebrak(.4), s['a3']+.07, .62); [taruh(efek, gebrak(.35), T('Satu', q), .34) for q in (1.02, 1.5)]; z = s['a4a']; [taruh(efek, plak(), z+t, .30) for t in (.0, .4, .8)]
[taruh(efek, ketik(), s['a4b']+.05+t, .13) for t in np.cumsum(R.uniform(.05, .13, 11))]; taruh(efek, wus(.18), s['a4c']-.08, .20)
taruh(efek, kresek_(), s['a5']-.05, .22); taruh(efek, kresek_(.35), s['a6a']-.10, .20); taruh(efek, ding(), s['a6a']+.12, .20); taruh(efek, ding(1760), s['a6a']+.24, .14); taruh(efek, hentak(), s['a6a']+.05, .45)
taruh(efek, wus(.22), T('Dio cuma', -.12), .22); taruh(efek, plak(), T('Dio cuma', .02), .22); [taruh(efek, pop(520+160*i), T('Ambil', .35+.2*i), .20) for i in range(2)]
taruh(efek, wus(.3), T('Saya SPV', -.22), .26); taruh(efek, wus(.4), s['a8a']-.02, .24); taruh(efek, hentak(), s['a8b'], .50); taruh(efek, embek(.55, 215, 7.4, .15), akhir('Pikapnya')+.02, .26)
taruh(efek, wus(.16), s['a9a']+.04, .18); taruh(efek, gebrak(.3), s['a9a']+.18, .62); taruh(efek, wus(.2), s['a9b']-.02, .14)
taruh(efek, kresek_(.4), s['a10a']+.05, .12); taruh(efek, embek(.42, 300, 9.5), akhir('Bos, ini')+.02, .30)
taruh(efek, hentak(), s['a10b'], .48); taruh(efek, kunyah(5), s['a10b']+.05, .34); taruh(efek, wus(.18), s['a10c']-.06, .14); taruh(efek, kunyah(7), K[-1]['b']-.05, .30); taruh(efek, embek(.95, 235, 7.8), K[-1]['b']+.55, .42)

# ---- musik latar: bas dan petikan iseng, 112 ketuk per menit
b = 60/112; mulai = s['a3']; ak = ((45, (57, 60, 64)), (45, (57, 60, 64)), (50, (57, 62, 65)), (40, (56, 59, 64))); hz = lambda m: 440*2**((m-69)/12); mel = ((0, 76), (.5, 75), (1, 76), (2.5, 72), (3, 69)), ((0, 71), (.5, 72), (1.5, 69), (3, 64)), ((0, 74), (.5, 73), (1, 74), (2.5, 77), (3, 74)), ((0, 71), (1, 68), (1.5, 71), (2, 76)); i = 0
while mulai+i*4*b < AKHIR:
    t0 = mulai+i*4*b; r, ch = ak[i % 4]
    for q in range(4): taruh(musik, bas(hz(r if q % 2 == 0 else r+7)/1), t0+q*b, .50) if q in (0, 2) else [taruh(musik, nada(hz(c)), t0+q*b, .16) for c in ch]
    if i % 2 == 0 or i > 3: [taruh(musik, nada(hz(m), .3), t0+q*b, .20) for q, m in mel[i % 4]]
    for q in range(8): t = tt(.04); taruh(musik, saring(bising(.04), 6000)*env(t, .001, .009), t0+(q*.5+(.06 if q % 2 else 0))*b, .035)
    i += 1
def henti(a, c):                                                                       # musik berhenti sesaat sebelum punchline
    i, j, f = int(a*SR), int(c*SR), int(.05*SR); musik[i:i+f] *= np.linspace(1, 0, f); musik[i+f:j] = 0
henti(T('Pikapnya', -.35), s['a8b']); henti(T('Dia nggak', -.25), K[-1]['b']); henti(T('DP-nya', -.05), s['a6a'])
musik *= np.interp(np.arange(N)/SR, [0, AKHIR-.7, AKHIR], [1, 1, 0]); musik = puncak(musik, .9)
efek = np.tanh(efek*1.05); efek *= np.interp(np.arange(N)/SR, [0, AKHIR-.15, AKHIR], [1, 1, 0]); v = np.pad(v, (0, max(0, N-len(v))))[:N]
for nm, x in (('vo_potong', v), ('efek', efek), ('musik', musik)): wavfile.write(f'{D}/{nm}.wav', SR, (np.clip(x, -1, 1)*32000).astype(np.int16)); print(nm, 'puncak %.2f rms %.1f dB' % (np.abs(x).max(), 20*np.log10(np.sqrt(np.mean(x**2)))))
print('buang', [(round(a, 2), round(b, 2)) for a, b in buang], 'durasi', round(AKHIR, 2)); [print(n, t) for n, t in S0.items()]
