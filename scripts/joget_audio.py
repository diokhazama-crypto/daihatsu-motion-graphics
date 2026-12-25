"""Audio "Joget Closing" (52 dtk): suara utuh + lagu dipotong di ketukan + efek suara sintetis.
python scripts/joget_audio.py <lagu.wav> <campuran.wav>
Lagu berhak cipta: musik.wav dan campuran tidak disimpan di repo (.gitignore). Efek suara (public/joget-closing/sfx.wav) seluruhnya dibuat di sini."""
import sys, os, subprocess, tempfile, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly
SR, FPS, N = 48000, 30, 1560; F = SR//FPS; L = N*F; R = np.random.default_rng(4)
KET, KETUK0, KETUK = 13, .070, .44118                                 # frame per ketukan di video; ketukan pertama dan jarak ketukan di lagu asli
SUARA = [(0, 71), (120, 210), (256, 287), (300, 348), (391, 426), (481, 547), (646, 668), (691, 729), (811, 859), (961, 979), (991, 1042), (1141, 1169), (1216, 1238)]
BAGIAN = [(0, 555, 0), (555, 870, 0), (870, 1050, 16), (1050, 1125, 0), (1240, 1560, 32-20/KET)]      # mulai, selesai, ketukan lagu
VOL = .82                                                             # satu volume tetap untuk semua lapisan (suara asli sudah penuh); sama dengan VOL di JogetClosing.tsx
AKAR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'public', 'joget-closing')
saring = lambda x, f, j: sosfilt(butter(2, f, j, fs=SR, output='sos'), x, axis=0)
T = lambda d: np.arange(int(d*SR))/SR
fr = np.arange(L)/F

def kurva(titik): return np.interp(fr, *zip(*titik))
def musik(p):
    k = KETUK/(KET/FPS); q = tempfile.mktemp('.wav'); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', p, '-ar', str(SR), '-ac', '2', '-af', f'atrim=start={KETUK0},atempo={k:.6f}', q], check=True); m, _ = sf.read(q); os.remove(q)
    P = 32*KET*F; m = m[:P]; assert len(m) >= P-F, 'lagu terlalu pendek'; m = np.pad(m, ((0, P-len(m)), (0, 0))); out = np.zeros((L, 2)); h = int(.006*SR)
    for a, b, kt in BAGIAN:
        n = (b-a)*F; i0 = int(kt*KET*F); x = m[(i0+np.arange(n)) % P].copy(); e = np.ones(n)
        if a not in (0,): e[:h] = np.linspace(0, 1, h)
        if b != N: e[-h:] = np.linspace(1, 0, h)
        out[a*F:b*F] += x*e[:, None]
    g = np.full(L, 1.0)                                              # kecil di setiap suara, turun 4 frame sebelumnya, naik 6 frame sesudahnya
    for a, b in SUARA: g = np.minimum(g, np.interp(fr, [a-4, a-1, b+1, b+7], [1, .20, .20, 1]))
    dasar = kurva([(0, .62), (254, .62), (255, .50), (388, .50), (390, .16), (480, .16), (550, .16), (555, .95), (640, .95), (645, .60), (734, .60), (735, .42), (809, .42), (810, .5), (868, .5), (870, .85), (959, .85), (1049, .85), (1050, 1.0), (1125, 1.0), (1239, .55), (1285, .85), (1505, .95), (1525, .72), (1556, 0), (1560, 0)])
    redam = saring(out, 700, 'low')*1.3; w = kurva([(386, 0), (391, 1), (553, 1), (555, 0)])[:, None]            # rapat: musik terdengar dari jauh
    return (out*(1-w)+redam*w)*(g*dasar)[:, None]

S = np.zeros((L, 2))
def taruh(f, x, g=1, pan=0):
    i = int(f*F); x = x[:max(0, L-i)]; S[i:i+len(x), 0] += x*g*np.sqrt((1-pan)/2)*1.414; S[i:i+len(x), 1] += x*g*np.sqrt((1+pan)/2)*1.414
env = lambda t, a, d: np.minimum(1, t/a)*np.exp(-t/d)
noise = lambda t: R.standard_normal(len(t))
def nada(t, f): return np.sin(2*np.pi*np.cumsum(np.broadcast_to(f, t.shape))/SR)
def wus(d=.32, lo=500, hi=4500): t = T(d); return saring(saring(noise(t), hi, 'low'), lo, 'high')*np.sin(np.pi*t/d)**2*.5
def peluit(d): t = T(d); return (nada(t, 2850+90*np.sign(np.sin(2*np.pi*34*t)))*.5+saring(noise(t), [2200, 3600], 'band')*.35)*np.minimum(1, t/.01)*np.minimum(1, (d-t)/.03)
def gebrak(): t = T(.45); return nada(t, 62+90*np.exp(-t/.03))*np.exp(-t/.10)+saring(noise(t), 1800, 'low')*np.exp(-t/.03)*.9
def pel(d=.34): t = T(d); return saring(noise(t), [600, 3200], 'band')*np.sin(np.pi*t/d)**1.5*(1+.4*np.sin(2*np.pi*19*t))*.5
def cipak(): t = T(.30); return sum(nada(t, 500+k*230+700*np.exp(-t/.05))*env(np.maximum(0, t-.03*k), .004, .04) for k in range(4))*.25+saring(noise(t), [900, 5000], 'band')*np.exp(-t/.05)*.25
def pintu(): t = T(.5); return saring(noise(t), 900, 'low')*np.exp(-t/.05)*1.3+nada(t, 95)*np.exp(-t/.09)+np.pad(saring(noise(T(.03)), 2500, 'high'), (0, len(t)-int(.03*SR)))*.5
def derit(d=.42): t = T(d); f = 520+260*t/d+25*np.sin(2*np.pi*9*t); return np.tanh(3*nada(t, f))*(.5+.5*np.sign(np.sin(2*np.pi*(26+20*t)*t)))*np.sin(np.pi*t/d)*.12
def gores(): t = T(.42); f = 900*np.exp(-t/.13)+80; return (saring(noise(t), [500, 5000], 'band')*.6+np.tanh(2*nada(t, f))*.4)*np.minimum(1, (.42-t)/.05)
def ting(f=1318): t = T(.9); return sum(a*nada(t, f*m)*np.exp(-t/(.35/m**.5)) for m, a in ((1, .6), (2.0, .22), (3.01, .12)))*np.minimum(1, t/.002)
def hp(): x = np.zeros(int(1.1*SR)); a = ting(1175); b = ting(1568); x[:len(a)] += a; i = int(.13*SR); x[i:i+len(b)] += b; return x*.8
def getar(d=.30): t = T(d); return np.tanh(2*nada(t, 168))*(.6+.4*np.sin(2*np.pi*31*t))*np.minimum(1, (d-t)/.03)*np.minimum(1, t/.01)*.35
def boing(): t = T(.45); return nada(t, 170+120*np.exp(-t/.12)+26*np.sin(2*np.pi*11*t))*np.exp(-t/.16)
def kretek(): x = np.zeros(int(.25*SR)); [x.__setitem__(slice(int(i*SR), int(i*SR)+240), saring(R.standard_normal(240), 1500, 'high')*np.exp(-np.arange(240)/60)) for i in (.0, .035, .09)]; return x
def jreng(): t = T(1.0); return sum(np.tanh(1.5*nada(t, f)) for f in (110, 164.8, 220, 311))*np.exp(-t/.35)*.22+gebrak_(t)
def gebrak_(t): return nada(t, 48+70*np.exp(-t/.04))*np.exp(-t/.18)*.8
def pop(f=620): t = T(.12); return nada(t, f+900*t/.12)*np.exp(-t/.04)

def efek():
    for f, a in ((120, .35), (390, .5), (480, .4), (555, .6), (645, .35), (690, .35), (810, .4), (1050, .6)): taruh(f-4, wus(), a)
    for i, f in enumerate(range(130, 250, 26)): taruh(f, pel(), .32, .55-.2*i)                           # OB mengepel di belakang
    taruh(212, cipak(), .45, .4); taruh(236, peluit(.13), .30, .3); taruh(243, peluit(.34), .34, .3); taruh(350, boing(), .20, .3)
    taruh(388, gebrak(), .95, .3)
    for i, f in enumerate((741, 754, 767, 780, 793)): taruh(f, boing() if i % 2 == 0 else wus(.22), .32)                 # Pak Hendra senam
    taruh(760, kretek(), .6); taruh(786, kretek(), .6)
    taruh(864, derit(), .8, .4); taruh(870, pintu(), .8, .4)
    for f in (884, 910, 936, 1062, 1088, 1114): taruh(f, pel(.26), .30, .3)
    taruh(956, jreng(), .75); taruh(1046, cipak(), .4, .4)
    taruh(1125, gores(), .75); taruh(1125, hp(), .55); taruh(1129, getar(), .5); taruh(1139, pop(), .30); taruh(1214, pop(780), .34); taruh(1185, getar(.22), .0)
    for f, p_ in ((1274, -.6), (1288, .6), (1314, -.6), (1324, .6), (1348, .6), (1374, -.6)): taruh(f, wus(.36), .30, p_)          # teman-teman masuk
    for f in range(1306, 1500, 26): taruh(f, pel(.26), .22, .4)
    taruh(1237, wus(.14, 300, 3000)[::1], .5)
    return S

if __name__ == '__main__':
    v, sr = sf.read(f'{AKAR}/vo-joget-closing.wav'); v = resample_poly(v, SR//sr, 1); assert len(v) == 1260*F, len(v); v = np.pad(v, (0, L-len(v))); db = lambda y: 20*np.log10(np.sqrt(np.mean(y**2))+1e-9)
    rv = np.sqrt(np.mean(np.concatenate([v[a*F:b*F] for a, b in SUARA])**2))                       # keras suara asli = patokan; suara sendiri tidak disentuh
    e = efek(); g = np.ones(L)
    for a, b in SUARA: g = np.minimum(g, np.interp(fr, [a-1, a+1, b, b+3], [1, .55, .55, 1]))
    m = musik(sys.argv[1]); m *= rv*.95/np.sqrt(np.mean(m[555*F:640*F]**2)); e = np.tanh(e*g[:, None])*rv*3.0
    vv = v[:, None]; ruang = np.maximum(1.18-np.abs(vv), .03); x = m+e                              # hanya musik+efek yang dibatasi supaya jumlahnya tidak pecah
    k = np.minimum(1, (ruang/np.maximum(np.abs(x), 1e-6)).min(axis=1)); n = int(.012*SR); from scipy.ndimage import minimum_filter1d, uniform_filter1d
    k = uniform_filter1d(minimum_filter1d(k, 2*n+1), n)[:, None]; m *= k*VOL; e *= k*VOL; v = v*VOL; x = v[:, None]+m+e
    sf.write(f'{AKAR}/sfx.wav', e, SR, 'PCM_16'); sf.write(f'{AKAR}/musik.wav', m, SR, 'PCM_16'); sf.write(sys.argv[2], x, SR, 'PCM_16')
    print('puncak suara', round(np.abs(v).max(), 2), '| campuran', round(np.abs(x).max(), 3), '| pembatas terkecil', round(k.min(), 2))
    for a, b in SUARA: print(a, b, 'suara', round(db(v[a*F:b*F]), 1), 'musik', round(db(m[a*F:b*F]), 1), 'efek', round(db(e[a*F:b*F]), 1))
    print('musik 1126-1239:', round(db(m[1126*F:1239*F]), 1), '| keras 560-640:', round(db(m[560*F:640*F]), 1))
