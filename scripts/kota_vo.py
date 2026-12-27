"""Rapatkan jeda VO dan petakan waktu tiap kata.  python scripts/kota_vo.py <vo.wav> <kata.json> -> public/kota/vo.wav, src/kota/kalimat.json"""
import sys, os, re, json, subprocess, numpy as np, wave
SR = 48000; A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); W = json.load(open(sys.argv[2]))
v = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, 'f4').copy()
h = SR//100; n = len(v)//h; e = np.sqrt((v[:n*h].reshape(n, h)**2).mean(1)); diam = 20*np.log10(e+1e-9) < -42
J = []; i = 0
while i < n:
    if diam[i]:
        j = i
        while j < n and diam[j]: j += 1
        if (j-i) > 30: J.append((i/100, j/100))
        i = j
    i += 1
kata = lambda t: next((w[0] for w in W if w[1] >= t-.25), '')
buang = []
for a, b in J:
    if b > W[-1][2]: buang.append((a+.50, len(v)/SR)); continue
    k = kata(b).lower(); sisa = .60 if k.startswith('dikira') else .55 if k.startswith(('tapi', 'lalu', 'mertuanya')) else .42
    if a < .2: sisa = .05
    if b-a > sisa: buang.append((a+sisa/2, b-sisa/2))
O = []; p = 0; f = int(.012*SR)
for a, b in buang:
    s = v[int(p*SR):int(a*SR)].copy()
    if len(s) > 2*f: s[:f] *= np.linspace(0, 1, f); s[-f:] *= np.linspace(1, 0, f)
    O.append(s); p = b
if p < len(v)/SR-.01: O.append(v[int(p*SR):])
peta = lambda t: t-sum(max(0, min(t, b)-a) for a, b in buang)
GANTI = {'kenal': None, 'potnya': 'Knalpotnya', 'kedengeran': 'kedengaran'}; K = []; q = []; tahan = None
for w, a, b in W:
    d = re.sub(r'\W', '', w).lower()
    if d == 'kenal': tahan = a; continue
    if d in GANTI: w = re.sub(r'\w+', GANTI[d], w)
    q.append(dict(t=w, a=round(peta(tahan if tahan is not None else a), 2), b=round(peta(b), 2))); tahan = None
    if w[-1] in '.!?': K.append(dict(a=q[0]['a'], b=q[-1]['b'], kata=q)); q = []
os.makedirs(f'{A}/public/kota', exist_ok=True); os.makedirs(f'{A}/src/kota', exist_ok=True); json.dump(K, open(f'{A}/src/kota/kalimat.json', 'w'), ensure_ascii=False)
x = np.concatenate(O); o = wave.open(f'{A}/public/kota/vo.wav', 'wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(SR); o.writeframes((x*32767).astype('<i2').tobytes()); o.close()
print('lama', round(len(x)/SR, 2)); [print(k['a'], k['b'], ' '.join(w['t'] for w in k['kata'])) for k in K]
