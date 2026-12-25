"""Musik lucu pelan + efek suara "Salah Siapa? Sales!", sintesis dari nol, di bawah suara asli (tidak dipotong, tempo tetap).
python scripts/salah_audio.py keluar.wav [tanpa_suara.wav]     # 64,66 detik, bisa diulang: ekor musik disambung ke awal"""
import numpy as np, sys, os, wave
AKAR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); SR = 48000; rng = np.random.default_rng(12)
w = wave.open(f'{AKAR}/public/salah-siapa/vo.wav'); r0 = w.getframerate(); assert w.getnchannels() == 1 and w.getsampwidth() == 2
v = np.frombuffer(w.readframes(w.getnframes()), '<i2')/32768; N = round(len(v)*SR/r0); X = np.fft.rfft(v); V = np.fft.irfft(np.concatenate((X, np.zeros(N//2+1-len(X)))), N)*N/len(v)
DUR = N/SR; BAR = DUR/32; B = BAR/4                                       # 32 birama pas sepanjang video (118,8 ketuk per menit)
mus = np.zeros((N+SR*4, 2)); fx = np.zeros((N+SR*4, 2)); kicks = []
tt = lambda d: np.arange(int(d*SR))/SR
def put(b, s, t, g=1, pan=0):
    i = int(t*SR); s = s[:len(b)-i]*g; b[i:i+len(s), 0] += s*(1-max(0, pan)); b[i:i+len(s), 1] += s*(1+min(0, pan))
hz = lambda m: 440*2**((m-69)/12); sin = lambda x: np.sin(2*np.pi*x); ns = lambda t: rng.normal(size=len(t))
def band(x, lo, hi): F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/SR); return np.fft.irfft(F/(1+(lo/np.maximum(f, 1))**4)/(1+(f/hi)**4), len(x))
def petik(m, d=.6):
    n = int(d*SR); p = int(SR/hz(m)); y = np.zeros(n); e = band(rng.uniform(-1, 1, max(p, 64)), 60, 4200)[:p]; y[:p] = e
    for i in range(p, n, p): k = min(p, n-i); a = y[i-p:i-p+k]; b = np.concatenate(([y[i-p-1] if i > p else 0], a[:-1])); y[i:i+k] = .99*(.6*a+.4*b)
    return y/np.abs(y).max()*np.minimum(1, (d-tt(d)[:n])*30)
def marimba(m, d=.5): t = tt(d); f = hz(m); return (sin(f*t)*np.exp(-t*7)+.35*sin(f*3.93*t)*np.exp(-t*22))*np.minimum(1, t*600)
def pizz(m): t = tt(.35); f = hz(m); return sum(sin(f*k*t)/k**1.3*np.exp(-t*(9+5*k)) for k in range(1, 8))*np.minimum(1, t*500)
def bass(m, d): t = tt(d); f = hz(m); return np.tanh(1.8*(sin(f*t)+.35*sin(2*f*t)))*np.minimum(1, t*200)*np.minimum(1, (d-t)*40)*np.exp(-t*2)
def brass(ms, d, turun=0):
    t = tt(d); y = 0
    for m in ms: p = np.cumsum(hz(m)*(1-turun*t/d)*(1+.012*np.sin(2*np.pi*6*t)*np.minimum(1, t*4)))/SR; y = y+sum(sin(p*k)/k for k in range(1, 9))
    return band(y, 120, 2200)*np.minimum(1, t*50)*np.minimum(1, (d-t)*14)*np.exp(-t*1.1)/len(ms)
def kick(): t = tt(.28); return sin(48*t+110/28*(1-np.exp(-t*28)))*np.exp(-t*13)
def clap(): t = tt(.2); return band(ns(t), 900, 6500)*(np.exp(-t*28)+.6*np.exp(-((t-.012)*300)**2))
def hat(d=.05): t = tt(d); return band(ns(t), 6500, 14000)*np.exp(-t*(3.5/d))
def pop(f=520): t = tt(.12); return sin(f*t+f*3*t*t)*np.exp(-t*34)*np.minimum(1, t*900)
def whoosh(d=.45): t = tt(d); n = ns(t); u = t/d; return (band(n, 300, 1500)*(1-u)+band(n, 1200, 6000)*u)*np.sin(np.pi*u)**2
def ding(m=88, k=5): t = tt(1.1); f = hz(m); return (sin(f*t)+.4*sin(2*f*t)+.2*sin(3.01*f*t))*np.exp(-t*k)*np.minimum(1, t*900)
def thud(): t = tt(.45); return sin(42*t+90/18*(1-np.exp(-t*18)))*np.exp(-t*9)+.25*band(ns(t), 80, 900)*np.exp(-t*30)
def geser(a, b, d): t = tt(d); u = t/d; p = np.cumsum(a*(b/a)**u)/SR; return (sin(p)+.25*sin(2*p))*np.sin(np.pi*u)**.4          # peluit geser
def ketuk(): t = tt(.2); return (sin(178*t)+.6*sin(402*t))*np.exp(-t*34)+.5*band(ns(t), 300, 2200)*np.exp(-t*70)
def tetes(): t = tt(.16); return sin(np.cumsum(760+900*(t/.16)**1.5)/SR)*np.exp(-t*26)*np.minimum(1, t*500)
def langkah(g=1): t = tt(.09); return (band(ns(t), 180, 1500)*np.exp(-t*52)+.6*sin(95*t)*np.exp(-t*45))*g
def meong(d=.62, n=72):
    t = tt(d); u = t/d; p = np.cumsum(hz(n)*(1+.30*np.sin(np.pi*u**.75)-.10*u)*(1+.010*np.sin(2*np.pi*7*t)))/SR; y = sum(sin(p*k)/k**.9 for k in range(1, 16)); c = 900+1500*np.sin(np.pi*u); k = 1024; o = np.zeros(len(y)+k); W = np.hanning(k)
    for i in range(0, len(y), k//4): s = y[i:i+k]; s = np.pad(s, (0, k-len(s)))*W; f = np.fft.rfftfreq(k, 1/SR); q = c[min(i+k//2, len(c)-1)]; o[i:i+k] += np.fft.irfft(np.fft.rfft(s)*(1/(1+((f-q)/320)**2)+.3/(1+((f-3200)/500)**2)))*W
    o = o[:len(y)]; return o/np.abs(o).max()*np.sin(np.pi*np.minimum(1, u*1.01))**.5
def kreek(d=.5): t = tt(d); u = t/d; p = np.cumsum(46+34*u+8*np.sin(2*np.pi*3*t))/SR; return band((p % 1 < .08)*1.*(1+.3*ns(t)), 500, 2600)*np.sin(np.pi*u)**.6
def tepuk(a, b, padat=11):
    for t in np.sort(rng.uniform(a, b, int((b-a)*padat))): put(fx, clap(), t, .035+.03*rng.random(), rng.uniform(-.6, .6))

# ---------------------------------------------------------------- musik: satu suasana per bagian cerita
def jingkat(b, k=1.):                                                  # berjingkat: bas pendek, pizzicato, klik
    A = (45, 45, 41, 40)[b % 4]; L = ((0, 0, 1), (1, 7, .7), (2, 12, .8), (3, 7, .7))
    for q, n, g in L: put(mus, bass(A-12+(n if n < 12 else 0), .3), b*BAR+q*B, .24*g*k); put(mus, pizz(A+24+(3, 7, 12, 7)[q]), b*BAR+(q+.5)*B, .17*k, .3)
    for q in range(8): put(mus, hat(.03), b*BAR+q*B/2, (.03, .05)[q % 2]*k)
    M = ((69, None, 72, 71, None, 69, 68, None), (69, None, 72, 76, None, 74, 72, None), (77, None, 76, 74, None, 72, 71, None), (71, None, 68, 71, None, 74, 71, 68))[b % 4]
    for q, m in enumerate(M):
        if m: put(mus, marimba(m), b*BAR+q*B/2, .12*k, -.25)
def riang(b, A, k=1.):
    P = dict(C=(60, 64, 67, 72), F=(57, 60, 65, 69), G=(59, 62, 67, 71), Am=(57, 60, 64, 69))[A]; R = dict(C=36, F=41, G=43, Am=45)[A]
    for q, g in ((0, .14), (1, .10), (1.5, .08), (2, .13), (3, .10), (3.5, .08)):
        for i, m in enumerate(P): put(mus, petik(m), b*BAR+q*B+i*.011, g*k, -.25+.17*i)
    for q in range(4):
        t = b*BAR+q*B; put(mus, bass(R+(0, 7, 12, 7)[q], .32), t, .22*k); put(mus, kick() if q % 2 == 0 else clap(), t, (.36 if q % 2 == 0 else .10)*k); put(mus, hat(), t+B/2, .06*k); q % 2 == 0 and kicks.append(t)
    for q, m in enumerate((P[3], P[3]+4 if A != 'Am' else 72, P[2]+12, P[3], P[2], P[3], P[1]+12, P[2]+12)): put(mus, marimba(m+0), b*BAR+q*B/2, .11*k, .3)
for b in range(12): jingkat(b, 1 if b else .85)
for b, A in ((12, 40), (13, 41)):                                       # Jumat: tegang
    for q in range(8): put(mus, bass(A-12, .2), b*BAR+q*B/2, .16+.012*(q+8*(b-12))); put(mus, pizz(A+24+(0, 1)[q % 2]), b*BAR+q*B/2, .08, .2)
for q in range(4): put(mus, pizz((64, 62, 60, 59)[q]), 14*BAR+q*B, .07, .2)       # lalu sepi menunggu ketukan pintu
for t, m in ((35.10, (45, 52, 57)), (35.94, (44, 51, 56))): put(mus, brass(m, .35), t, .11); put(mus, kick(), t, .30)
for i, m in enumerate((55, 54, 53)): put(mus, brass((m, m-12), .30), 37.62+i*.30, .10)
put(mus, brass((52, 40), .95, .07), 38.52, .11)                          # wah-wah-waaah
for q in range(4): put(mus, bass(33, .3), 39.22+q*B, .16)
for b, A in ((21, 'C'), (22, 'F'), (23, 'C'), (24, 'G')): riang(b, A)
for i in range(4): put(mus, kick() if i % 2 == 0 else clap(), 20.5*BAR+i*B/2, .2); put(mus, marimba(67+(0, 2, 4, 5)[i]), 20.5*BAR+i*B/2, .1, .3)
for b, A in ((25, 'Am'), (26, 'F'), (27, 'G')): riang(b, A, .72)
for q in range(8):                                                       # rapat dua kali sehari: mars pelan
    b = 29 if q < 4 else 30; t = b*BAR+(q % 4)*B; put(mus, bass((33, 40, 33, 40)[q % 4]-(0 if q < 4 else 1), .3), t, .22); put(mus, hat(.05), t+B/2, .07); put(mus, brass(((57, 60, 64), (56, 59, 64))[q//4], .22), t+B/2, .05); put(mus, kick(), t, .2)
jingkat(31, .85)
# ---------------------------------------------------------------- efek
for t in (.55, 1.5, 2.9, 3.75, 62.3, 63.2, 64.05): put(fx, tetes(), t, .07, .3)
for a, d in ((2.95, .8), (62.0, .35)): t = tt(d); put(fx, band(np.sign(sin(100*t))*(rng.random(len(t)) > .3), 300, 3000)*np.sin(np.pi*t/d)**.5, a, .045, .3)                  # AC korslet
for t, n in ((1.32, 0), (11.50, -1), (15.70, 0), (18.84, -1), (40.50, -3)): put(fx, brass((50+n, 57+n, 62+n), .30, .04), t, .085); put(fx, kick(), t, .28)                   # "Sales": semua menunjuk
for t in (1.22, 11.40, 15.60, 18.74, 40.36): put(fx, whoosh(.30), t-.1, .13)
put(fx, geser(980, 330, .62), 10.12, .075, -.3); put(fx, thud(), 10.76, .16); put(fx, geser(420, 1250, .60), 13.32, .07, -.3); put(fx, ding(90, 6), 13.90, .07, -.3)
t = tt(4.0); h = (band(ns(t), 900, 7000)+.5*band(ns(t), 250, 900))*np.minimum(1, t*1.6)*np.minimum(1, (4-t)*1.4); put(fx, h, 16.05, .045); t = tt(2.2); put(fx, band(ns(t), 30, 160)*np.minimum(1, t*9)*np.exp(-t*1.7), 17.25, .55)   # hujan dan guntur jauh
put(fx, meong(), 20.30, .10, .1); put(fx, meong(.45, 75), 21.52, .10, .1)
for i in range(4): put(fx, whoosh(.34), 22.02+i*.06, .07, -.6+.4*i)
put(fx, brass((51, 57), .4, .05), 22.55, .07); put(fx, geser(600, 380, .22), 23.02, .04)
for i, t in enumerate((28.02, 28.42, 28.78)): put(fx, pop(420+90*i), t, .15, -.3)
put(fx, thud(), 28.80, .14)
for t in (30.40, 30.62, 30.84): put(fx, ketuk(), t, .34, .3)
put(fx, kreek(.42), 30.98, .20, .3); put(fx, ding(86, 5), 32.95, .06, .2); put(fx, ding(90, 5), 33.07, .06, .2)
put(fx, whoosh(.3), 34.92, .16); put(fx, thud(), 35.12, .20)
for i in range(6): put(fx, langkah(), 37.55+i*.36, .17*(1-.11*i), .3)
put(fx, kreek(.35), 39.72, .12, .3); put(fx, thud(), 40.15, .24, .3)
for i in range(4): put(fx, langkah(), 41.55+i*.38, .10, -.3)
for i in range(6): put(fx, langkah(), 43.34+i*.135, .20, -.4+.08*i)
put(fx, geser(500, 980, .2), 43.9, .04)
for i in range(5): put(fx, pop(480+70*i), 45.74+i*.075, .13, .2)
put(fx, ding(91, 4.5), 46.12, .08); put(fx, ding(96, 4.5), 46.22, .06)
for i in range(9): put(fx, langkah(), 46.62+i*.118, .21, -.6+.05*i)
t = tt(.16); put(fx, band(ns(t), 2000, 8000)*np.sin(np.pi*t/.16)**2, 48.36, .12, -.3)
for i in range(5): put(fx, pop(480+70*i), 48.50+i*.06, .10, -.3)
put(fx, whoosh(.3), 49.40, .14); put(fx, thud(), 49.62, .14)
put(fx, kreek(.45), 50.95, .16, .3)
for i in range(5): put(fx, langkah(), 51.35+i*.33, .13, .2)
for i in range(4): put(fx, langkah(), 55.15+i*.30, .14)
put(fx, ding(84, 4), 56.62, .07); put(fx, geser(700, 1500, .26), 57.55, .045)
for i, m in enumerate((72, 76, 79)): put(fx, marimba(m, .7), 58.30+i*.07, .10, .1)
tepuk(58.62, 60.1); tepuk(61.05, 61.8, 8)
put(fx, brass((50, 38), .75, .10), 60.62, .085); put(fx, thud(), 60.62, .18); put(fx, whoosh(.5), 61.98, .08)
def tik(f): t = tt(.05); return (sin(f*t)+.5*sin(2.7*f*t))*np.exp(-t*110)
for t in [28.9+.5*i for i in range(12)]+[36.55, 37.05]+[56.95+.5*i for i in range(3)]: put(fx, tik(1500 if round(t*2) % 2 else 1150), t, .10, .4)   # detik jam saat musik berhenti
# ---------------------------------------------------------------- campur
duck = np.ones(len(mus))
for k in kicks: i = int(k*SR); n = int(.15*SR); duck[i:i+n] = np.minimum(duck[i:i+n], .75+.25*np.linspace(0, 1, n))
mus *= duck[:, None]; mus = mus[:N]+np.pad(mus[N:], ((0, 2*N-len(mus)-0), (0, 0)))[:N]; fx = fx[:N]+np.pad(fx[N:], ((0, 2*N-len(fx)), (0, 0)))[:N]
def halus(y, d):                                                         # rata-rata berbobot lembut, melingkar
    n = int(d*SR); K = np.zeros(N); K[:n] = np.hanning(n)/np.hanning(n).sum(); return np.fft.irfft(np.fft.rfft(y)*np.fft.rfft(np.roll(K, -n//2)), N)
e = np.sqrt(np.maximum(0, halus(V**2, .16))); e = halus(np.minimum(1, e/.05), .22)
G_MUS, G_FX = .62, .80; bed = mus*G_MUS*(1-.52*e)[:, None]+fx*G_FX*(1-.30*e)[:, None]; bed = np.tanh(bed*1.1)/1.1
x = V[:, None]+bed; puncak = np.abs(x).max()
if puncak > .94: x = x*(.94/puncak)                                       # turun sedikit bersama-sama supaya tidak pecah; suaranya sendiri tidak diubah
rms = lambda y: 20*np.log10(np.sqrt((y**2).mean())+1e-9); bicara = e > .6
print(f'durasi {N/SR:.3f}  puncak suara {np.abs(V).max():.2f} campuran {puncak:.2f} -> {np.abs(x).max():.2f}  saat bicara: suara {rms(V[bicara]):.1f} dB, musik+efek {rms(bed[bicara]):.1f} dB; saat sela: {rms(bed[~bicara]):.1f} dB')
def simpan(p, y): w = wave.open(p, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y, -1, 1)*32767).round().astype('<i2').tobytes()); w.close()
simpan(sys.argv[1], x); len(sys.argv) > 2 and simpan(sys.argv[2], bed)
