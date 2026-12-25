"""16 pandangan "1000 Sales vs 1000 Emak-Emak": kamera jauh dan tenang (badan utuh, tinggi tokoh sekitar 36% layar), adegan di tempat yang sama disambung.
python emak_pandang.py video <folder> <no,...> <lompat>          -> pNN_FFFF.webp (F = frame 60 fps sejak pandangan mulai)
python emak_pandang.py uji <folder> <no@detik@detik,...> [skala] [sampel]      python emak_pandang.py latar <folder> <no[vN],...> [skala] [sampel]
Waktu di semua fungsi gerak = detik pada VO."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from emak_adegan import *
from emak_adegan import _ST
import emak_adegan as AD
POTONG = json.load(open(os.path.join(HERE, '..', 'src', 'emak', 'pandang.json'))); BATAS, LARUT = POTONG['batas'], POTONG['larut']
def rentang(n): return max(0, BATAS[n-1]-LARUT/2), min(70.5, BATAS[n]+LARUT/2)
def jauh(el=4, lens=52, z=2.85, x=0, f=2.8, fok=(0, -.6, 2.0)): kamera(z, lens, el, x=x, fok=fok, f=f)

# ---------------------------------------------------------------- gerak
def seg(t, a, d): return min(1., max(0., (t-a)/d))
def io(x): return x*x*(3-2*x)
def pegas(x): return 0 if x <= 0 else 1-math.exp(-6.5*x)*math.cos(9.5*x)
def busur(t, a, d): u = seg(t, a, d); return 4*u*(1-u)
DASAR = dict(ki=(-.33, -.10, .72), ka=(.33, -.10, .72), siku_ki=(-1, .25, .1), siku_ka=(1, .25, .1), jempol_ki=(0, -1, 0), jempol_ka=(0, -1, 0), bentuk_ki='kepal', bentuk_ka='kepal', kaki_ki=(-.12, 0, 0), kaki_ka=(.12, 0, 0), arah_ki=(0, 0, -10), arah_ka=(0, 0, 10), condong=(0, 0, 0), kepala_rot=(0, 0, 0), pinggul=(0, 0, 0), angkat=0, gepeng=1, mata='buka', alis=0, naik=1, lirik=(0, 0), keringat=0, v='senyum')
def campur(A, B, u):
    K = {}
    for k in {**A, **B}:
        a, b = A.get(k, DASAR.get(k)), B.get(k, DASAR.get(k))
        if isinstance(a, tuple) and isinstance(b, tuple) and k != 'v': K[k] = tuple(x+(y-x)*u for x, y in zip(a, b))
        elif isinstance(a, (int, float)) and isinstance(b, (int, float)) and k != 'keringat': K[k] = a+(b-a)*u
        else: K[k] = b if u > .5 else a
    return K
def main(T, t, i, *kunci):
    """kunci = (detik mulai, pose atau fungsi(t), lama perpindahan). Selalu ada napas, ayunan kepala, dan kedip."""
    P = lambda q: {**DASAR, **(q(t) if callable(q) else q)}
    c = P(kunci[0][1])
    for a, q, d in kunci[1:]:
        if t > a: c = campur(c, P(q), pegas((t-a)/d) if t-a < 1.4*d else 1)
        elif a-t < .12: c = {**c, 'gepeng': c['gepeng']-.03*S(pi*(a-t)/.12)}   # ancang-ancang
    n = S(2*pi*(t*.55+i*.37)); m = S(2*pi*(t*.31+i*.61)); c['gepeng'] += .010*n; x, y, z = c['kepala_rot']; c['kepala_rot'] = (x+1.6*n, y+2.4*m, z+3.5*S(2*pi*(t*.23+i*.29))); x, y, z = c['condong']; c['condong'] = (x+.8*n, y+1.3*m, z)
    if c['mata'] in ('buka', 'lebar') and (t+i*.83) % 2.9 < .11: c['mata'] = 'senang'
    v = c.pop('v'); v = v[int(t*8+i) % len(v)] if isinstance(v, (tuple, list)) else v
    if v in DIAM and not isinstance(T, Emak): c['mulut'] = v; v = None
    elif isinstance(T, Emak): v = {'a': 'teriak', 'e': 'senyum', 'i': 'senyum', 'protes': 'ngomel', 'nyengir': 'sinis', 'nganga': 'o'}.get(v, v)
    return ps(T, v, **c)
DIAM = ('datar', 'cemberut', 'gelombang', 'senyum', 'o')
NGOMONG = ('a', 'e', 'o', 'tawa', 'i', 'e')
PG = dict(PINGGANG); RIANG = lambda i, k=1: (lambda t: {**sorak(t*1.75+i*.31, k), 'v': 'tawa', 'mata': 'senang', 'naik': 2, 'bentuk_ki': 'buka', 'bentuk_ka': 'buka', 'jempol_ki': (1, 0, 0), 'jempol_ka': (-1, 0, 0)})
LESU = dict(v='cemberut', mata='sipit', alis=-1, kepala_rot=(16, 0, 0), condong=(9, 0, 0), ki=(-.30, -.16, .64), ka=(.30, -.16, .64), pinggul=(0, 0, -.03))
ANGK = lambda i: (lambda t: {**ANGKUT, 'v': 'tawa', 'mata': 'senang', 'pinggul': (.02*S(2*pi*(t*1.8+i*.21)), 0, -.02), 'condong': (0, 4*S(2*pi*(t*1.8+i*.21)), 0), 'kepala_rot': (0, -5*S(2*pi*(t*1.8+i*.21)), 0)})
def ke(T, *p, r=None):
    T.G.location = (*p, 0)[:3] if len(p) == 2 else p
    if r is not None: T.G.rotation_euler[2] = math.radians(r)
def lerp(a, b, u): return a+(b-a)*u
def sembunyi(G, y): [setattr(o, 'hide_render', y) for o in (G, *G.children_recursive)]

# ---------------------------------------------------------------- pandangan
LARI_S = lambda T, p, i: ps(T, 'teriak', **lari(p, 'kepal' if i % 2 else None), mata='lebar', alis=0)
LARI_E = lambda T, p, i: ps(T, 'teriak' if i % 2 else 'tawa', **lari(p, 'kepal' if i % 2 else None), mata='lebar' if i % 2 else 'senang', alis=.4)
def p1():
    set_adegan('arena', dx=3.3, dy=20, s=2.1); kamera(3.0, 46, 9, d=24, y=5, fok=(0, 2, 1.5), f=16)
    if not tokoh_(): return
    Q = pustaka('s', LARI_S, 8), pustaka('e', LARI_E, 8); R = random.Random(1); L = []
    for sg, P, nj in ((-1, Q[0], 5), (1, Q[1], 6)):
        for b in range(19):
            for k in range(25):
                x, y = .75+1.28*k+R.uniform(-.25, .25)+.5*(b % 2), -2.2+1.45*b+R.uniform(-.25, .25)
                if x < 3.6+(y+19)*.38: L.append((sg, x, y, R.randrange(nj), R.randrange(8), R.uniform(-6, 6), tiruan(P[0, 0], (0, 0, 0), 0), P))
    def g(t):
        for sg, x, y, j, f, dr, o, P in L: o.instance_collection = P[j, (f+int(t*15+.01)) % 8]; o.location = (sg*(x+max(0, 2.9-t)*.95), y, 0); o.rotation_euler[2] = math.radians(-sg*(26+dr))
    return g
def p2():
    set_adegan('arena'); jauh(3, 57, 2.65)
    if not tokoh_(): return
    A, B = D(-1.0, -.3, 58), E('rol', 1.0, -.3, -58); L = [(SL(i, -1.75-(i % 2)*.55, 1.0+1.0*i, 45), 0, i) for i in range(3)]+[(E(GAYA_E[i], 1.75+(i % 2)*.55, 1.0+1.0*i, -45), 1, i) for i in range(3)]
    def g(t):
        u = io(seg(t, 2.5, 1.1)); ke(A, -1.35+.55*u, -.3); ke(B, 1.35-.55*u, -.3); w = lambda k: {'kaki_ki': (-.12, -.12*S(k), .06*max(0, Co(k))), 'kaki_ka': (.12, .12*S(k), .06*max(0, -Co(k)))} if u < 1 else {}
        main(A, t, 0, (0, {**w(t*14), 'v': 'datar', 'mata': 'sipit', 'alis': .8, 'naik': -2, 'ki': (-.32, -.16, .80), 'ka': (.32, -.16, .80), 'condong': (5, 0, 0)}, 1), (3.5, dict(v='nyengir', mata='sipit', alis=.9, naik=-2, condong=(14, 0, 0), kepala_rot=(-6, 0, 0), ki=(-.33, -.20, .84), ka=(.33, -.20, .84)), .5))
        main(B, t, 1, (0, {**w(t*14+1), **PG, 'v': 'cemberut', 'mata': 'judes', 'alis': .8}, 1), (3.6, dict(PG, v='cemberut', mata='judes', alis=1, condong=(13, 0, 0), kepala_rot=(-8, 0, 0)), .5))
        for T, e, i in L: main(T, t, i+2+e*3, (0, dict(PG, v='cemberut', mata='judes', alis=.8) if e else dict(v='datar', mata='sipit', alis=.7, ki=(-.32, -.16, .80), ka=(.32, -.16, .80)), 1), (3.9+.1*i, dict(PG, v='teriak', mata='judes', alis=1, condong=(8, 0, 0)) if e else dict(v='teriak', mata='sipit', alis=.8, ki=(-.44, -.12, 1.40), ka=(.32, -.16, .80), condong=(8, 0, 0)), .4))
    return g
def p3():
    set_adegan('arena', dx=2.2, satu=('ayla', (-3.4, 5.2, 0), -38)); jauh(3)
    if not tokoh_(): return
    A, B = D(-1.12, -.6, 10), E('rol', .56, -.4, -16); tas(B.badan, TK, 60, .82); H = papan_harga(A.G, (0, -.5, .8), (0, 0, 0), ('HARGA', 'Rp 200 JT')); U = uang(B.badan, (.6, -.36, 1), (0, 0, 0), .88)
    def g(t):
        z = lerp(.70, .98, pegas((t-7.12)/.5) if t > 7.12 else -.10*S(pi*seg(t, 6.95, .17)))+.008*S(t*5); f = max(0, t-9.72); lp = seg(t, 9.72, .42)
        H.location = (0, -.57-.30*lp, max(.03, z-4.9*f*f/1.5) if lp else z); rot_(H, (-6-78*io(lp), 4*S(t*15)*max(0, 1-abs(t-7.7)*1.6), 10*lp)); h = dict(ki=(-.48, -.47, z), ka=(.48, -.47, z), siku_ki=(-1, .2, -.4), siku_ka=(1, .2, -.4), jempol_ki=(0, -.2, 1), jempol_ka=(0, -.2, 1))
        main(A, t, 0, (0, {**h, 'v': 'tawa' if t < 6.35 else NGOMONG, 'kepala_rot': (6, 0, 12*S(t*1.6))}, 1), (7.12, {**h, 'v': NGOMONG if t < 8.15 else 'tawa', 'mata': 'buka', 'naik': 4, 'condong': (-4, 0, 0), 'kepala_rot': (-3, 5*S(t*5), 14), 'pinggul': (0, 0, .02)}, .5), (9.25, {**h, 'v': 'o', 'mata': 'lebar', 'naik': 5, 'alis': -1, 'condong': (-7, 0, 0), 'kepala_rot': (-5, 0, 20)}, .4),
             (9.80, lambda t: {**KEPALA, 'v': 'teriak', 'mata': 'lebar', 'alis': -1, 'naik': 4, 'keringat': 3, 'condong': (-5, 6*S(t*11), 0), 'kepala_rot': (-6, 9*S(t*11), 10*S(t*5)), 'pinggul': (0, 0, .02*S(t*22))}, .4))
        k = pegas((t-9.02)/.5) if t > 9.02 else 0; hx, hz = .40+.18*k, .78+.36*k; a = math.radians(50-40*min(1.1, k)+8*S(t*10)*min(1, k)); U.location = (hx+.30*Co(a)-.16*k, -.36, hz+.05-.30*S(a)+.16*k); U.rotation_euler = (0, a, .12); sembunyi(U, t < 8.72)
        w = dict(ka=(hx, -.27, hz), siku_ka=(1, .2, -.7), jempol_ka=(0, -1, .1))
        main(B, t, 1, (0, {**PG, **TASKI, 'v': 'datar', 'mata': 'sipit', 'lirik': (-3, 0), 'kepala_rot': (0, 4, -14)}, 1), (7.45, {**PG, **TASKI, 'v': 'monyong', 'mata': 'lebar', 'alis': -.5, 'naik': 5, 'lirik': (-3, 0), 'condong': (-8, 0, 0), 'kepala_rot': (-8, 0, -16)}, .4), (8.15, {**TASKI, 'v': 'sinis', 'mata': 'sipit', 'alis': .2, 'naik': 2, 'ka': (.20, -.30, .84), 'kepala_rot': (6, 6, 4)}, .45),
             (8.85, {**TASKI, **w, 'v': 'sinis' if t < 9.15 else ('senyum', 'o', 'senyum', 'tawa') if t < 9.95 else 'tawa', 'mata': 'sipit' if t < 9.95 else 'senang', 'alis': .2, 'naik': 3, 'condong': (-3, 4*S(t*4), 0), 'kepala_rot': (-4, 7*S(t*4), -8)}, .4))
    return g
def p4():
    set_adegan('arena', dx=2.2, satu=('ayla', (-3.4, 5.2, 0), -38)); jauh(5)
    if not tokoh_(): return
    L = [(E(g_, x, y, 0), i) for i, (g_, x, y) in enumerate((('rol', 0, -.35), ('bergo', -1.02, .45), ('keriting', 1.02, .45), ('cepol', -.55, 1.6), ('pashmina', .58, 1.6), ('senam', 1.72, 1.8), ('cepol', -1.72, 1.8)))]; A = [(D(), 0, -1.62, -1.55, 66), (SL(0), 1, 1.64, -1.50, -66), (SL(1), 2, -2.35, -.35, 60), (SL(2), 3, 2.38, -.35, -60)]
    def g(t):
        for T, i in L:
            a, b = 11.15+.05*i, 14.62+.04*i; u = io(seg(t, a, .65)); v = io(seg(t, b, .5)); ke(T, *T.G.location[:2], r=180*u+180*v)
            main(T, t, i, (0, dict(PG, v='cemberut', mata='judes', alis=.8), 1), (a-.1, {**PG, 'v': 'cemberut', 'mata': 'rapat', 'alis': .5, 'naik': 3, 'kepala_rot': (-12, 0, 0), 'angkat': .10*busur(t, a, .65)}, .4), (12.9, dict(PG, v='cemberut', mata='rapat', alis=.5, kepala_rot=(-14, 7*S(t*3.2+i), 14*S(t*2.4+i))), .6), (b, RIANG(i), .4))
        for T, i, x, y, r in A:
            a = 12.35+.10*i; u = seg(t, a, .95); q = 1-(1-u)**2; sg = 1 if x > 0 else -1; ke(T, x+sg*3.0*(1-q), y, r=lerp(-sg*88, r, io(seg(t, a+.6, .4)))); s = 14.7+.06*i
            main(T, t, i+8, (0, lambda t: {**lari(t*2.2+i*.3), 'v': 'teriak', 'mata': 'lebar', 'alis': -1, 'keringat': 2}, 1), (a+.80, lambda t: {**MINTA, 'ki': (-.32, -.44, 1.12+.07*S(t*9+i)), 'ka': (.32, -.44, 1.12+.07*S(t*9+i)), 'v': ('protes', 'teriak', 'o', 'a'), 'mata': 'lebar', 'alis': -1, 'naik': 3, 'keringat': 2, 'condong': (9+4*S(t*9+i), 0, 0), 'angkat': .05*abs(S(t*6+i))}, .45), (s, LESU, .5))
    return g
def p5():
    set_adegan('depan'); jauh(3)
    if not tokoh_(): return
    A, B = D(-1.10, -.3, 16), E('rol', .75, -.2, -18); KC = kuaci(B.badan, (-.20, -.42, .90), 1.0); M = empty((9, -1.45, 0), 0, 1); JG.kafe.skuter((0, 0, 0), 0, '#E8F0F4', 1.55); sk = max((o for o in bpy.data.objects if o.type == 'EMPTY' and abs(o.scale[0]-1.55) < 1e-4), key=lambda o: len(o.children)); sk.parent = M
    O = Ojek((-.18, 0, .52), -90, 1.36); O.G.parent = M; duduk = dict(kaki_ki=(-.22, -.34, .0), kaki_ka=(.22, -.34, .0), pinggul=(0, 0, -.26), lutut=(0, -1, .3)); SK_ = dict(B_=1.5, S_=1.36*.93)
    def g(t):
        b = S(2*pi*t*1.5); f = 0 if t < 20.2 else 1 if t < 20.95 else 2 if t < 21.6 else 3; tg = lambda ka, **k: (lambda t: {'v': NGOMONG, 'ki': (-.42, -.30, 1.04-.05*b), 'siku_ki': (-1, .2, -.6), 'bentuk_ki': 'buka', 'jempol_ki': (0, 0, 1), 'ka': ka, 'siku_ka': (1, .2, -.6), 'bentuk_ka': 'tunjuk', 'jempol_ka': (0, 0, 1), 'naik': 2, 'kepala_rot': (0, 3*b, 10), 'keringat': 0 if t < 19.3 else 2, **k})
        main(A, t, 0, (0, dict(v='tawa', ki=(-.30, -.30, .95), ka=(.30, -.30, .95)), 1), (18.05, tg((.50, -.36, 1.16+.07*b)), .5), (18.9, tg((.36, -.44, 1.32+.05*b), condong=(4, -5, 0)), .5), (19.6, tg((.52, -.30, 1.02+.06*b), condong=(0, 5, 0)), .5), (20.2, tg((.50, -.34, 1.40), condong=(-4, 4, 0)), .45), (20.93, tg((.46, -.46, .98), condong=(10, 0, 0), pinggul=(0, 0, -.06)), .45), (21.6, tg((.22, -.52, 1.24), mata='sipit', condong=(6, 0, 0)), .45),
             (22.35, lambda t: dict(v='tawa', mata='lebar', alis=-.7, naik=5, lirik=(3, 1), ki=(-.13, -.40, 1.10), ka=(.13, -.40, 1.10), siku_ki=(-1, .2, -.2), siku_ka=(1, .2, -.2), jempol_ki=(0, -.3, 1), jempol_ka=(0, -.3, 1), kepala_rot=(-4, 4, 6), angkat=.09*abs(S(t*8))), .4), (23.65, dict(v='o', mata='lebar', alis=-1, naik=4, lirik=(3, -1), ki=(-.40, -.28, 1.05), siku_ki=(-1, .2, -.6), bentuk_ki='buka', jempol_ki=(0, 0, 1), ka=(.42, -.34, 1.05), siku_ka=(1, .2, -.6), bentuk_ka='buka', jempol_ka=(0, 0, 1), kepala_rot=(0, 0, 14), condong=(-5, 0, 0)), .45), (24.6, dict(v='gelombang', mata='lebar', alis=-1, naik=4, keringat=2, lirik=(0, -2), ki=(-.31, -.14, .66), ka=(.31, -.14, .66), kepala_rot=(6, 0, 0), pinggul=(0, 0, -.03)), .5))
        x = .30+8.0*(1-io(seg(t, 22.75, 1.1))**.8) if t < 24.55 else .30-3.2*(t-24.55)**2*3; M.location.x = x; M.rotation_euler[1] = math.radians(1.2*S(t*30)*(t < 23.85 or t > 24.5)-3*busur(t, 24.5, .4)); ps(O, 'tawa', mata='buka', **duduk, ki=(-.30, -.52, .92), ka=(.30, -.52, .92), siku_ki=(-1, 0, -.4), siku_ka=(1, 0, -.4)); O.kpl.rotation_euler[2] = math.radians(48+6*S(t*6))
        n = io(seg(t, 23.92, .48)); s = lerp(1.5, SK_['S_'], n); B.G.scale = (s,)*3; ke(B, lerp(.75, x+.62, n), lerp(-.2, -1.45, n), .62*n+.75*4*n*(1-n), r=lerp(-18, -90, n)); q = max(0, S(2*pi*t*1.15)); sembunyi(KC, t > 22.4)
        main(B, t, 1, (0, lambda t: dict(v='kunyah' if q < .8 else 'o', mata='sipit', lirik=(0, 1) if int(t) % 2 else (3, 1), ki=(-.24, -.34, .92), siku_ki=(-1, .2, -.2), jempol_ki=(0, -.2, 1), ka=(.30-.18*q, -.40-.04*q, 1.05+.24*q), siku_ka=(1, .1, -.5), jempol_ka=(-1, 0, .3), kepala_rot=(2, 4, -3)), 1), (22.35, lambda t: {**PG, 'v': 'senyum', 'kepala_rot': (9+9*S(t*11), 0, -4)}, .35), (23.3, dict(v=('o', 'tawa', 'senyum'), mata='lebar', naik=3, ka=(.40, -.30, 1.25), siku_ka=(1, .2, -.6), bentuk_ka='buka', jempol_ka=(0, 0, 1), ki=(-.30, -.20, .80), kepala_rot=(0, 0, 30)), .4),
             (23.9, lambda t: {**duduk, 'pinggul': (0, 0, -.16), 'v': 'tawa', 'mata': 'senang', 'ki': (-.40, -.20, .88), 'siku_ki': (-1, .2, -.2), 'ka': (.46, -.12, 1.38+.06*S(t*13)), 'siku_ka': (1, .1, -.6), 'bentuk_ka': 'buka', 'jempol_ka': (0, -1, 0), 'kepala_rot': (0, 0, 48)}, .4))
    return g
def ramai(emak, set_):
    set_adegan(set_); jauh(4)
    if not tokoh_(): return
    P = ((0, -1.0), (-1.25, -.2), (1.25, -.2), (-.66, 1.1), (.68, 1.1), (-1.95, 1.5), (1.95, 1.5)); L = [(E(('rol', 'bergo', 'keriting', 'cepol', 'pashmina', 'senam', 'bergo')[i], *p, 8*S(i)) if emak else D(*p, 0) if i == 0 else SL(i-1, *p, 8*S(i)), i) for i, p in enumerate(P)]
    def g(t):
        for T, i in L: main(T, t, i, (0, RIANG(i, 1), 1)); isinstance(T, Haris) and None
    return g
def p6(): return ramai(True, 'depan')
def p8(): return ramai(True, 'arena')
def p11(): return ramai(False, 'arena')
def p7():
    set_adegan('arena', dx=3.6); jauh(5)
    if not tokoh_(): return
    A = [(D(-1.0, -1.0, 34), 0)]+[(SL(i, *p, 34), i+1) for i, p in enumerate(((-1.95, .0), (-.80, .55), (-1.85, 1.6)))]; HA = [pegang_hp(T) for T, _ in A]; B = [(E(g_, *p, -34), i+4) for i, (g_, p) in enumerate((('rol', (1.10, -.8)), ('bergo', (2.0, .3)), ('keriting', (.95, .85)), ('cepol', (1.95, 1.8))))]; HB = [pegang_hp(T) for T, _ in B]
    H = hp_besar(None, (0, 0, -9), (6, 0, 0), 1); R = random.Random(5); L = []
    for i in range(260):
        x, y = -1.2+R.uniform(-1.75, 1.45), R.uniform(-2.0, 2.0); h = max(.10, (1.55-.42*(x+1.2)**2)*(1-.10*abs(y)**1.4)*R.random()**.45); L.append((stiker(i, (x, y, -9), (0, 0, 0), R.uniform(.55, .74)), Vector((x, y, h)), 31.15+1.75*(h/1.6)*.75+R.uniform(0, .45), [R.uniform(-75, 5), R.uniform(-40, 40), R.uniform(-45, 45)], [R.uniform(-1, 1) for _ in range(3)]))
    BOM = 34.0
    def g(t):
        for o, p, a, r, v in L:
            u = seg(t, a-.75, .75); e = max(0, t-BOM); o.hide_render = u <= 0
            o.location = (p.x+.5*v[0]*(1-u)+4.2*v[0]*e, p.y-1.5*abs(v[1])*e, p.z+8.5*(1-u*u*.35-u*.65)+(5.5+3*v[2])*e-6*e*e if u < 1 or e else p.z); rot_(o, [q+w*150*(1-u)+w*500*e for q, w in zip(r, v)])
        for T, i in A:
            ketik = lambda t, i=i: {**HP2, 'ka': (.14, -.40, .95+.02*S(2*pi*(t*4.2+i*.3))), 'v': 'nyengir', 'mata': 'buka', 'alis': .4, 'lirik': (0, -3), 'kepala_rot': (9, 0, 3*S(t*3+i))}
            timbun = lambda t, i=i: dict(v='teriak' if i % 2 == 0 else 'protes', mata='lebar', alis=-1, naik=3, keringat=2, ki=(-.46, -.16, 1.44+.06*S(t*9+i)), ka=(.46, -.16, 1.44-.06*S(t*9+i)), siku_ki=(-1, .1, -.5), siku_ka=(1, .1, -.5), bentuk_ki='buka', bentuk_ka='buka', jempol_ki=(1, 0, 0), jempol_ka=(-1, 0, 0), kepala_rot=(-8, 6*S(t*6+i), 0))
            K_ = [(0, ketik, 1), (30.9+.08*i, dict(HP2, v='o', mata='lebar', naik=5, alis=-.6, lirik=(0, 4), kepala_rot=(-16, 0, 0)), .4), (31.65+.05*i, timbun, .4)]
            if i == 0: K_ += [(33.0, lambda t: dict(v='teriak', mata='lebar', alis=-1, naik=5, keringat=3, lirik=(0, -2), ki=(-.44, -.46, 1.12), ka=(.44, -.46, 1.12), siku_ki=(-1, .2, -.4), siku_ka=(1, .2, -.4), jempol_ki=(0, -.3, 1), jempol_ka=(0, -.3, 1), condong=(-9, 3*S(t*24), 0)), .35)]
            main(T, t, i, *K_, (BOM, dict(MINTA, v='nganga', mata='lebar', alis=-1, naik=5, keringat=2, condong=(-12, 0, 0), kepala_rot=(-10, 0, 0)), .3)); sembunyi(HA[i], t > 31.6+.05*i)
        s = lerp(.25, 1.45, io(seg(t, 33.0, .95))); q = S(t*46)*seg(t, 33.3, .6); H.scale = (s,)*3; H.location = (-1.0+.40+.03*q, -1.95, 1.75); rot_(H, (6, 5*q, 12+3*q)); sembunyi(H, t < 33.0 or t >= BOM)
        for T, i in B:
            main(T, t, i, (0, dict(PG, v='datar', mata='sipit', naik=1, kepala_rot=(0, 0, -4)), 1), (29.1+.1*(i-4), lambda t: dict(PG, v='o' if i % 2 else 'datar', mata='lebar', naik=4, lirik=(-3, 2), condong=(-6, 0, 0), kepala_rot=(-8, 6*S(t*4+i), 0)), .4), (30.45, lambda t: {**HP2, 'ka': (.14, -.40, .95+.025*S(2*pi*(t*4.6+i*.3))), 'v': 'sinis', 'mata': 'sipit', 'alis': .4, 'lirik': (0, -2)}, .45), (32.6+.06*i, RIANG(i, .8), .45)); sembunyi(HB[i-4], not 30.6 < t < 32.65+.06*i)
    return g
def p9():
    set_adegan('teras', warna='#C24B7A', no='7'); jauh(3)
    if not tokoh_(): return
    B = E('rol', -.75, -.7, 60)
    def g(t):
        u = io(seg(t, 39.15, .6)); ke(B, -.75, -.7, r=lerp(62, 180, u))
        main(B, t, 0, (0, lambda t: dict(v=('senyum', 'o', 'tawa', 'senyum'), ka=(.36, -.42, 1.12+.05*S(t*7)), siku_ka=(1, .2, -.6), bentuk_ka='buka', jempol_ka=(0, 0, 1), ki=(-.28, -.24, .84), naik=2, condong=(5, 0, 0)), 1), (38.45, dict(v='o', mata='lebar', naik=5, alis=-.6, condong=(-10, 0, 0), ki=(-.40, -.24, 1.05), ka=(.40, -.24, 1.05), bentuk_ki='buka', bentuk_ka='buka', jempol_ki=(0, 0, 1), jempol_ka=(0, 0, 1)), .4),
             (39.05, lambda t: dict(v='cemberut', mata='judes', alis=.9, ki=(-.10, -.30, 1.00), ka=(.10, -.33, .95), siku_ki=(-1, 0, -.4), siku_ka=(1, 0, -.4), jempol_ki=(1, 0, .2), jempol_ka=(-1, 0, .2), kepala_rot=(-10, 9*S(t*4.2), 8), angkat=.10*busur(t, 39.15, .6), pinggul=(.02*S(t*4.2), 0, 0)), .45))
    return g
def plester_n(T, n):
    a = len(T.sementara); plester(T) if n else None
def p10():
    set_adegan('teras', **WARNA_PINTU[VAR[0] % 4]); jauh(3)
    if not tokoh_(): return
    A = D(-.75, -.7, 58)
    def g(t):
        u = io(seg(t, 42.1, .55)); ke(A, -.75+.35*u, -.7-.3*u, r=lerp(58, 4, u)); K_ = [(0, dict(v='tawa', ka=(.36, -.44, 1.10), siku_ka=(1, .2, -.6), bentuk_ka='buka', jempol_ka=(0, 0, 1), ki=(-.28, -.22, .80), condong=(4, 0, 0)), 1)]
        for i in range(3): a = 40.55+.52*i; K_ += [(a, dict(v='teriak', mata='rapat', alis=-1, naik=3, keringat=2, condong=(-15, 0, 0), kepala_rot=(-10, 6-12*(i % 2), 0), ki=(-.46, -.20, 1.18), ka=(.46, -.20, 1.18), siku_ki=(-1, .2, -.6), siku_ka=(1, .2, -.6), bentuk_ki='buka', bentuk_ka='buka', kaki_ki=(-.16, .10, .04)), .26), (a+.26, dict(v='tawa', mata='buka', ka=(.36, -.44, 1.10+.06*(i % 2)), siku_ka=(1, .2, -.6), bentuk_ka='buka', jempol_ka=(0, 0, 1), ki=(-.28, -.22, .80), condong=(5, 0, 0)), .26)]
        main(A, t, 0, *K_, (42.1, dict(v=NGOMONG if t < 43.1 else 'tawa', ki=(-.31, -.14, .70), ka=(.33, -.18, .76), kepala_rot=(0, 4, 0)), .5), (42.95, lambda t: dict(v=NGOMONG if t < 43.8 else 'tawa', mata='senang', naik=3, ki=(-.285, -.10, .80), siku_ki=(-1, .45, 0), ka=(.45, -.48, 1.16+.02*S(t*6)), siku_ka=(1, .2, -.6), bentuk_ka='jempol', jempol_ka=(0, 0, 1), kepala_rot=(0, 7, 5), condong=(3, 3, 0)), .5)); t > 41.0 and plester(A)
    return g
def p12():
    set_adegan('kantor'); jauh(3)
    if not tokoh_(): return
    L = [(E(g_, x, y, 6*S(i*3)), i) for i, (g_, x, y) in enumerate((('bergo', -1.2, -.6), ('rol', 0, -.8), ('pashmina', 1.2, -.6), ('cepol', -1.9, .7), ('senam', -.62, .55), ('keriting', .62, .55), ('bergo', 1.9, .7)))]; H = Hendra((0, -9, 0), 0, K); KR = karpet(None, (0, 0, -9), (0, 0, 0), 2.6); PY = payung(None, (0, 0, -9), (0, 0, 0), .95); GL = galon(None, (0, 0, -9), 1.8)
    def g(t):
        KR.location = (-4.3+2.35*(t-47.55), -.2, 3.34+.08*S(t*8)); rot_(KR, (0, 5*S(t*6), 5)); PY.location = (4.0-2.5*(t-49.05), .3, 3.98+.10*S(t*7)); rot_(PY, (0, 12+7*S(t*5), t*90)); GL.location = (-3.7+2.6*(t-50.5), -.3, 3.50+.10*S(t*8)); rot_(GL, (0, 78+10*S(t*6), 12))
        for T, i in L:
            main(T, t, i, (0, lambda t: {**MINTA, 'v': ('senyum', 'o', 'tawa', 'senyum'), 'mata': 'buka', 'naik': 3, 'ki': (-.32, -.44, 1.08+.06*S(t*6+i)), 'ka': (.32, -.44, 1.08+.06*S(t*6+i)), 'condong': (4, 0, 0)}, 1), (47.55+.06*(i % 3), ANGK(i), .45), (52.75+.04*i, dict(PG, v='o' if i % 2 else 'datar', mata='lebar', naik=4, lirik=(0, -1), condong=(-5, 0, 0)), .4), (54.25+.04*i, ANGK(i), .35))
        a, b = 52.6, 54.35; u = seg(t, a, .75); w = seg(t, b, .55); q = S(t*13)
        if t < b: x = 4.4*(1-u*(2-u)); y, z, r = -1.95, 0, lerp(-80, 0, io(seg(t, a+.45, .4))); H.G.rotation_euler = (0, 0, math.radians(r))
        else: n = io(w); x = .95*n-2.6*max(0, t-b-.6); y = lerp(-1.95, -.15, n); z = 3.10*n+1.0*4*n*(1-n)*.6+.08*S(t*8)*n; H.G.rotation_euler = (math.radians(-14*n), math.radians(-90*n), 0)
        H.G.location = (x, y, z)
        main(H, t, 9, (0, lambda t: {**lari(t*2.0), 'v': 'teriak', 'mata': 'lebar', 'alis': 1.2}, 1), (a+.70, lambda t: dict(v=('teriak', 'protes', 'teriak', 'a'), mata='lebar', alis=1.3, naik=-3, ki=(-.44, -.36, 1.28+.07*S(t*14)), siku_ki=(-1, .1, -.6), bentuk_ki='tunjuk', jempol_ki=(0, 0, 1), ka=(.36, -.16, .84), siku_ka=(1, .3, 0), kepala_rot=(3, 5*S(t*7), 0), condong=(7, 3*S(t*7), 0)), .4),
             (b, lambda t: dict(v='teriak', mata='lebar', alis=-1, naik=5, keringat=3, ki=(-.50, -.22, 1.28+.10*q), ka=(.50, -.22, 1.24-.10*q), siku_ki=(-1, .1, -.5), siku_ka=(1, .1, -.5), bentuk_ki='buka', bentuk_ka='buka', kaki_ki=(-.16, -.16*q, .05), kaki_ka=(.16, .16*q, .05), kepala_rot=(0, 26, 0)), .35))
    return g
def p13():
    set_adegan('arena', dx=3.4, dy=3); jauh(3)
    if not tokoh_(): return
    B = E('rol', -.15, -1.0, 0); PI = piala_panci(B.badan, (.66, -.20, 1.42), .95); L = [(E(g_, *p, 0), i+1) for i, (g_, p) in enumerate((('bergo', (-1.35, -.1)), ('keriting', (1.75, .1)), ('cepol', (-.75, 1.2)), ('pashmina', (.55, 1.4)), ('senam', (-2.0, 1.5))))]
    def g(t):
        h = 1.36+.06*S(t*7); PI.location = (.66, -.20, h+.06); rot_(PI, (0, 5*S(t*7), 0)); main(B, t, 0, (0, lambda t: {**sorak(t*1.6, .7), 'v': 'tawa', 'mata': 'senang', 'naik': 3, 'ki': (-.42, -.10, 1.42), 'ka': (.60, -.18, h), 'siku_ka': (1, .1, -.6), 'jempol_ka': (-1, -.3, .2), 'kepala_rot': (0, -5, 0), 'bentuk_ki': 'kepal'}, 1)); [main(T, t, i, (0, RIANG(i), 1)) for T, i in L]
    return g
def p14():
    set_adegan('arena', dx=3.4, dy=9, umbul=False); jauh(8, 50, 2.55, fok=(0, 0, 1.8), f=4)
    if not tokoh_(): return
    from mathutils import Quaternion; n = 9; L = []
    for i in range(n): p = (-1.45+.44*i, -1.5+1.05*i, -24); T = D(*p) if i == 0 else SL(i, *p); L.append(T); T.G.rotation_mode = 'QUATERNION'; T.dasar = Quaternion((0, 0, 1), math.radians(-24))
    def g(t):
        for i, T in enumerate(reversed(L)):
            a = 57.35+.115*i; u = seg(t, a, .42); d = Vector((-.55, -1, 0)).normalized(); ax = Vector((0, 0, 1)).cross(d); T.G.rotation_quaternion = Quaternion(ax, math.radians(84*u*u+3*busur(t, a+.42, .16)*-1)) @ T.dasar.copy(); T.G.location.z = .16*u
            main(T, t, i, (0, dict(LESU, mata='sipit'), 1), (a-.25, lambda t: dict(v='nganga', mata='lebar' if i % 2 else 'rapat', alis=-1, naik=4, ki=(-.46, -.16, 1.10+.10*S(t*15)), ka=(.46, -.16, 1.10-.10*S(t*15)), bentuk_ki='buka', bentuk_ka='buka'), .3))
    return g
def p15():
    set_adegan('arena', dx=3.2, dy=14, s=1.35, baris=3, umbul=False); jauh(6, f=4)
    if not tokoh_(): return
    A, B = D(-1.05, -.9, 18), E('rol', .85, -.8, -14); tas(B.badan, (.345, -.115, .645), -60, .82); TS = dict(ka=(.34, -.10, .66), siku_ka=(1, .25, .1))
    def g(t):
        main(A, t, 0, (0, LESU, 1), (59.7, dict(v='datar', mata='buka', naik=2, lirik=(3, 0), kepala_rot=(4, 0, 12)), .5), (61.0, dict(v='o', mata='lebar', alis=-.6, naik=4, lirik=(3, 1), kepala_rot=(-2, 0, 10), ki=(-.36, -.24, .92), ka=(.36, -.24, .92)), .45), (61.75, lambda t: dict(v='tawa', mata='', alis=-.6, naik=6, ki=(-.42, -.28, 1.24+.05*S(t*10)), ka=(.42, -.28, 1.24+.05*S(t*10)), siku_ki=(-1, .2, -.6), siku_ka=(1, .2, -.6), kepala_rot=(-6, 6*S(t*5), 0), angkat=.13*abs(S(t*5.2))), .4)); t > 61.84 and mata_bintang(A, 1+.10*S(t*9))
        main(B, t, 1, (0, {**TS, 'v': 'senyum', 'mata': 'sipit', 'ki': (-.285, -.10, .80), 'siku_ki': (-1, .45, 0), 'kepala_rot': (0, 0, -8)}, 1), (60.55, {**TS, 'v': ('senyum', 'o', 'tawa', 'monyong'), 'mata': 'buka', 'naik': 2, 'ki': (-.36, -.32, 1.0), 'siku_ki': (-1, .3, -.3), 'bentuk_ki': 'buka', 'jempol_ki': (0, 0, 1), 'kepala_rot': (0, 4, -10)}, .5), (61.3, lambda t: {**TS, 'v': ('senyum', 'o', 'tawa') if t < 62.45 else 'tawa', 'mata': 'sipit' if t < 62.4 else 'senang', 'naik': 3, 'ki': (-.58+.03*S(t*5), .06, 1.42), 'siku_ki': (-1, .3, -.3), 'bentuk_ki': 'tunjuk', 'jempol_ki': (0, -.6, .8), 'kepala_rot': (-3, 6, -10), 'condong': (-4, 0, 0)}, .5))
    return g
def p16():
    set_adegan('arena', dx=3.2, dy=14, s=1.35, baris=3, umbul=False); jauh(6, f=4)
    if not tokoh_(): return
    L = [(D(0, -.45, 0) if i == 0 else SL(i-1, *p, -5*p[0]), i) for i, p in enumerate(((0, -.45), (-1.25, .1), (1.25, .1), (-.68, 1.35), (.70, 1.35), (-2.05, 1.6), (2.05, 1.6)))]; B = E('rol', -9, -1.75, 90-14); GL = empty((-9, -1.75, .31)); G2 = galon(GL, (0, 0, 0), 1.5, True); BK = 65.22
    def g(t):
        w = min(t, BK)-62.7
        for T, i in L:
            f = lambda k: joget(w*2.0+(i % 2), ('kucing', 'gantian', 'angkat', 'pompa')[(i+k) % 4], 1.1); k = int(w/1.0); d = campur({**DASAR, **f(k-1)}, {**DASAR, **f(k)}, io(seg(w-k, 0, .22)) if k else 1); d.pop('v'); d['mata'] = 'lebar' if t > BK else 'senang' if type(T) is not Haris else 'sipit'
            if t > BK: d |= dict(alis=-.9, naik=4, lirik=(max(-3, min(3, 1.6*(-2.9+1.4*(t-65.2)-T.G.location.x))), -1)); d['gepeng'] += .008*S(2*pi*(t*.5+i*.3))
            pose(T, 'nganga' if t > BK else 'tawa', **d)
        x = -3.3+1.32*(t-65.0) if t > 65 else -9; ke(B, x, -1.75); GL.location.x = x+1.05; G2.rotation_euler = (0, 1.05*x/.31+1.9, 0); r = lari(t*1.05); main(B, t, 8, (0, {**r, 'condong': (6, 0, 0), 'angkat': 0, 'pinggul': (0, 0, -.02), 'ki': (-.30, -.42, .74+.03*S(t*6)), 'ka': (.30, -.42, .74-.03*S(t*6)), 'siku_ki': (-1, .3, -.3), 'siku_ka': (1, .3, -.3), 'jempol_ki': (0, -1, 0), 'bentuk_ki': 'buka', 'bentuk_ka': 'buka', 'kepala_rot': (0, 0, -32), 'v': ('senyum', 'o', 'tawa', 'senyum') if t < 67.4 else 'senyum', 'naik': 2, 'lirik': (-2, 0)}, 1))
    return g

def bangun(n, lapis, var=0): LAPIS[0] = lapis; VAR[0] = var; reset(); _ST.clear(); return globals()[f'p{n}']()
def batas_(n): r = bpy.context.scene.render; r.use_border = True; r.use_crop_to_border = False; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = 0, 1, .08, {7: 1, 12: .92, 13: .74, 5: .74}.get(n, .69)  # di atas kepala selalu kosong
def cepat(p): s = bpy.context.scene; s.render.film_transparent = True; s.render.use_persistent_data = True; s.cycles.adaptive_threshold = .05; s.cycles.diffuse_bounces = s.cycles.glossy_bounces = 1; s.world.cycles.sampling_method = 'NONE'; render(p, 1080, 1920, 3)
def simpan(p, akhir, **k): from PIL import Image; im = Image.open(p+'.png'); (im.convert('RGB') if akhir == 'jpg' else im).save(p+'.tmp', 'JPEG' if akhir == 'jpg' else 'WEBP', **k); os.rename(p+'.tmp', f'{p}.{akhir}'); os.remove(p+'.png')
if __name__ == '__main__':
    cara, F, daftar, *S_ = sys.argv[1:]; F = os.path.abspath(F); os.makedirs(F, exist_ok=True)
    for q in daftar.split(','):
        n, *w = q.split('@'); n, _, v = n.partition('v'); n = int(n); t0 = time.time(); b = 0
        if cara == 'latar': bangun(n, 'latar', int(v or 0)); p = f'{F}/p{n:02d}'+(f'v{v}' if v else ''); rupa(p+'.png', float(S_[0]) if S_ else 1, int(S_[1]) if S_ else 16, False); simpan(p, 'jpg', quality=93)
        elif cara == 'uji':
            g = bangun(n, 'tokoh')
            for x in w: g(float(x)); p = f'{F}/p{n:02d}_{round(float(x)*100):05d}'; rupa(p+'.png', float(S_[0]), int(S_[1]), True); simpan(p, 'webp', quality=90)
        else:
            a, z = rentang(n); g = None
            for f in (range(*map(int, w[0].split('-')), int(S_[0])) if w else range(0, math.ceil((z-a)*60)+int(S_[0]), int(S_[0]))):  # no@awal-akhir: rapatkan rentang yang geraknya cepat
                p = f'{F}/p{n:02d}_{f:04d}'
                if os.path.exists(p+'.webp'): continue
                try: os.close(os.open(p+'.kunci', os.O_CREAT | os.O_EXCL))
                except FileExistsError: continue
                g = g or bangun(n, 'tokoh'); batas_(n); g(a+f/60); cepat(p+'.png'); simpan(p, 'webp', quality=90, method=2); os.remove(p+'.kunci'); b += 1
        print('SELESAI', cara, q, b, 'detik', round(time.time()-t0), flush=True)
