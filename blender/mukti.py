"""Bu Mukti, bos yang ramah dan keibuan: hijab segi empat abu-abu muda bermotif samar, ciput cokelat, blazer putih longgar berkerah, rok panjang hitam, pantofel hitam, jam perak di tangan kirinya (kanan layar). Setinggi Dio. Tokoh kartun, bukan potret.
  from mukti import Mukti, POSE, EKSPRESI;  M = Mukti(loc, rot, skala);  M.pose(**POSE['ajak'], **EKSPRESI['senyum'])      # skala sama dengan Dio
Kerangka Tokoh/Dio seperti wisnu.py: bagian modul dio (dan bentuk wajah di modul wisnu) diganti sementara, jadi tokoh lain tidak berubah.
POSE: 'tegak' (bawaan), 'lipat' (tangan terlipat di depan), 'ajak' (mempertemukan dua orang), 'lambai', 'tepuk', 'tepuk_buka' (selang-seling untuk tepuk tangan).
EKSPRESI: tenang, senyum, tawa, haru (mata berkaca-kaca), serius, kaget. Kedip: dio.KELOPAK. Rok mengikuti kedua kaki, jadi pose jalan biasa bisa dipakai.
bentuk tangan: 'santai' (bawaan), 'kepal', 'buka', 'jempol', 'tunjuk'. Animasi: render.use_persistent_data = False.
python mukti.py <folder> <badan,samping,belakang,serong,lipat,ajak,lambai,tepuk,wajah,wajah34,tenang,senyum,tawa,haru,serius,kaget,banding> [skala] [sampel]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import contextlib, dio, tokoh, lib, wisnu as W; from dio import *
KULIT, PUTIH, HIJAB, CIPUT, ROK, BIBIR = '#FFDECA', '#F6F6F3', '#C3C6CC', '#8A6248', '#1D1E25', '#C4685F'
MUKTI = dict(kulit=KULIT, baju=PUTIH, celana=ROK, sol='#0C0E13', sepatu='#15171C', rambut='#1A1411', lengan='pendek', nama='MUKTI', uj=.84, lis=PUTIH, jahit=ROK)
BADAN_ = [(.44, .300, .222), (.52, .292, .216), (.61, .276, .206), (.70, .260, .196), (.80, .254, .194), (.90, .262, .204), (1.0, .268, .208), (1.09, .256, .186), (1.16, .196, .146), (1.215, .120, .112)]
HEM = .445; g1_ = lambda x, w: math.exp(-(x/w)**2)
EKSPRESI = dict(tenang={}, senyum=dict(mulut='senyum', mata='sipit', naik=.8), tawa=dict(mulut='tawa', mata='senang', naik=2), haru=dict(mulut='haru', mata='haru', alis=-.42, naik=1.6), serius=dict(mulut='serius', mata='buka', alis=.16, naik=-1.2), kaget=dict(mulut='o', mata='lebar', alis=-.25, naik=2.5))
EKS = EKSPRESI
POSE = dict(tegak={}, lipat=dict(ki=(-.105, -.375, .790), siku_ki=(-1, .25, -.35), jempol_ki=(.1, -.25, 1), bentuk_ki='santai', ka=(.115, -.300, .765), siku_ka=(1, .25, -.35), jempol_ka=(-.1, -.25, 1), bentuk_ka='santai'),
            ajak=dict(ki=(-.560, -.230, .960), siku_ki=(-.3, .3, -1), jempol_ki=(0, .75, .65), bentuk_ki='buka', ka=(.560, -.230, .960), siku_ka=(.3, .3, -1), jempol_ka=(0, .75, .65), bentuk_ka='buka'),
            lambai=dict(ka=(.500, -.170, 1.385), siku_ka=(1, .1, -.8), jempol_ka=(-1, 0, .1), bentuk_ka='buka'),
            tepuk=dict(ki=(-.087, -.350, .925), siku_ki=(-.25, .1, -1), jempol_ki=(.1, .3, 1), bentuk_ki='buka', ka=(.087, -.335, .915), siku_ka=(.25, .1, -1), jempol_ka=(-.1, .3, 1), bentuk_ka='buka'))
POSE['tepuk_buka'] = dict(POSE['tepuk'], ki=(-.200, -.340, .915), ka=(.200, -.325, .895))

def kepala_(az, el, o=0):
    """oval membulat: pipi berisi terangkat, dagu kecil lembut, hidung bulat pendek"""
    a, e = math.radians(az), math.radians(el); x, y, z = S(a)*Co(e), -Co(a)*Co(e), S(e); p = 2.14; A = (az+180) % 360-180; B = abs(A)
    lebar = .955+.040*g1_(z+.30, .26)-.125*ss(-.45, -.98, z)
    r = 1/((abs(x)/lebar)**p+(abs(y)/.95)**p+(abs(z)/(1.10 if z > 0 else 1.05))**p)**(1/p)+.040*g1_(A, 12)*g1_(el+56, 9)-.010*g1_(A, 17)*g1_(el+43, 5)
    if B < 80:
        r += .050*g1_(B-34, 15)*g1_(el+15, 11)+.006*g1_(B-19, 12)*g1_(el-14, 6)                       # tulang pipi terangkat
        r += .100*g1_(A, 5.2)*g1_(el+10.5, 4.8)+.026*g1_(A, 3.8)*g1_(el-1, 8)+.044*g1_(B-6.4, 2.9)*g1_(el+12, 3.2)
        r -= .009*g1_(B-(15.5+.28*max(0, -el-12)), 2.5)*ss(-10, -16, el)*ss(-36, -27, el)
    return Vector((x, y, z))*(.43*r+o)

# -------------------------------------------------------------------- bahan
def kain_hijab():
    """voal abu-abu muda dengan motif bunga samar senada"""
    k = ('hijab_mukti',)
    if k in lib._m: return lib._m[k]
    m = kain(HIJAB, .70, 330, .07).copy(); lib._m[k] = m; t = m.node_tree; b = t.nodes['Principled BSDF']; b.inputs['Sheen Weight'].default_value = .18; N = t.nodes.new; L = t.links.new
    g = N('ShaderNodeTexCoord'); v = N('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 21; v.inputs['Randomness'].default_value = .5; L(g.outputs['Object'], v.inputs['Vector']); n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 60; n.inputs['Detail'].default_value = 1; L(g.outputs['Object'], n.inputs['Vector'])
    a = N('ShaderNodeMath'); a.operation = 'MULTIPLY_ADD'; a.inputs[1].default_value = .24; L(n.outputs[0], a.inputs[0]); L(v.outputs['Distance'], a.inputs[2]); r = N('ShaderNodeValToRGB'); L(a.outputs[0], r.inputs[0]); L(r.outputs[0], b.inputs['Base Color']); e = r.color_ramp.elements
    e[0].position = .20; e[0].color = (*lin('#B3B7C0'), 1); e[1].position = .72; e[1].color = (*lin(HIJAB), 1)
    for p, c in ((.235, '#D2D4D9'), (.30, '#CED0D6'), (.325, '#B5B9C2'), (.35, '#B7BBC4'), (.385, HIJAB)): q = e.new(p); q.color = (*lin(c), 1)
    return m

def putih():
    m = kain(PUTIH); b = m.node_tree.nodes['Principled BSDF'].inputs; b['Sheen Weight'].default_value = 0; b['Roughness'].default_value = .52; m.node_tree.nodes['Bump'].inputs['Strength'].default_value = .10; return m

def petak(nx, ny): return [(j*(nx+1)+i, j*(nx+1)+i+1, (j+1)*(nx+1)+i+1, (j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]
def tebalkan(o, t, off=1):
    q = o.modifiers.new('t', 'SOLIDIFY'); q.thickness = t; q.offset = off; b = o.modifiers.new('b', 'BEVEL'); b.width = min(.0022, t*.3); b.segments = 2; b.limit_method = 'ANGLE'; b.angle_limit = 1.0; return o

# -------------------------------------------------------------------- blazer
def lipatan_(a, z):
    """blazer longgar: tarikan ketiak, kerut pinggang lembut, kelepak bawah bergelombang"""
    A = abs((a+pi) % (2*pi)-pi); w = 0
    for a0, z0, k, t, l in ((1.12, .975, .30, .0060, .30), (1.24, .905, .34, .0052, .32), (1.38, .835, .26, .0040, .30), (2.05, .97, -.28, .0060, .34), (1.92, .885, -.30, .0048, .32), (.62, .735, .12, .0034, .24), (2.5, .77, -.10, .0040, .36)): w += t*g1_(z-z0-k*(A-a0)*.45, .015)*g1_(A-a0, l)
    return w+.0085*S(A*7.5+.6)*ss(.70, .46, z)*ss(.45, .9, A)

def kerah_(s, sg, put, gr, jh):
    """kerah jas (lapel) bertakik, dari kancing sampai bahu"""
    o = .014 if sg < 0 else .010; dalam = lambda z: .015+.40*cl((z-.795)/.335)**.9; Z0, Z1 = .795, 1.140; nz, nx = 60, 14
    def luar_(z):
        u = (z-Z0)/(1.045-Z0); t = .05+.86*min(1, u)**.85
        return dalam(z)+.012+(t-dalam(z)) if z <= 1.045 else (dalam(z)+.30 if z < 1.062 else dalam(z)+.30+.24*ss(1.062, 1.085, z))
    f = lambda i, j: (lambda z: s.torso(sg*(dalam(z)+(luar_(z)-dalam(z))*i/nx), z, o+.010*S(pi*min(1, i/nx*1.1))*cl((z-Z0)/.12)))(Z0+(Z1-Z0)*j/nz)
    ob = W.luar(mesh([f(i, j) for j in range(nz+1) for i in range(nx+1)], petak(nx, nz), put, s.badan, 60)); tebalkan(ob, .0055, 1)
    gr([f(nx, j)+Vector((0, -.0015, 0)) for j in range(nz+1)], .0017); jahit([f(nx-1.6 if 0 else nx-1, j)+(f(nx, j)-Vector((0, 0, f(nx, j).z))).normalized()*.0068 for j in range(3, 43)], jh, s.badan, .0011, .008, .005); gr([f(i, 44)+(f(i, 44)-Vector((0, 0, f(i, 44).z))).normalized()*.0062 for i in range(nx+1)], .0012)

def baju_(s):
    B = s.badan; put = putih(); ab = mat('#AEB4C0', .7); jh = mat('#BFC5CF', .7); gr = lambda P, r=.0016, m=ab: selang(P, [r]*len(P), m, B, 2); cyl(.080, .20, (0, .004, 1.14), s.k, B, 0, n=40)
    W.luar(s.patch(lambda z: (-(.015+.42*cl((z-.795)/.335)), .015+.42*cl((z-.795)/.335)), .797, 1.17, mat('#DADDE3', .6), .003))                       # blus dalam
    # tepi depan bertumpuk, melengkung di bawah
    tepi = lambda z: .075-.30*(1-math.sqrt(1-cl((.56-z)/.115)**2)) if z < .56 else .075
    vs = [s.torso(-.30+(tepi(z)+.30)*i/12, z, .0062*ss(0, .25, i/12)) for z in (HEM+(.80-HEM)*j/44 for j in range(45)) for i in range(13)]; W.luar(mesh(vs, petak(12, 44), put, B, 180))
    E = [s.torso(tepi(z), z, .0064) for z in (HEM+(.80-HEM)*j/50 for j in range(51))]; gr(E, .0024); jahit([s.torso(tepi(z)-.045, z, .0076) for z in (HEM+.01+(.785-HEM-.01)*j/50 for j in range(51))], jh, B, .0011, .008, .005)
    [kerah_(s, sg, put, gr, jh) for sg in (1, -1)]
    kc = mat('#E4DDD0', .2, 0, .8); lg = mat('#C6A35A', .25, .9)
    for z in (.775, .680): q = s.torso(.005, z, .010); ball(.0165, q, lg, B, 3, (1, .36, 1)); ball(.0135, q+Vector((0, -.0035, 0)), kc, B, 3, (1, .40, 1)); [ball(.0018, q+Vector((x*.0038, -.0088, y*.0038)), mat('#8B7B63', .6), B, 2) for x in (1, -1) for y in (1, -1)]; gr([s.torso(.045+.05*i/4, z, .0085) for i in range(5)], .0013)
    for sg in (1, -1):                                                                             # saku berpenutup, kup, jahitan
        V = [s.torso(sg*(.62+.46*i/12), .640-.012*i/12-.052*j/6-(.006*S(pi*i/12) if j == 6 else 0), .0075+.0025*S(pi*j/6)) for j in range(7) for i in range(13)]; tebalkan(W.luar(mesh(V, petak(12, 6), put, B, 180)), .005); gr([V[i] for i in range(13)], .0024); gr([V[78+i]+(V[78+i]-Vector((0, 0, V[78+i].z))).normalized()*.003 for i in range(13)], .0013); jahit([V[65+i]+(V[65+i]-Vector((0, 0, V[65+i].z))).normalized()*.0062 for i in range(13)], jh, B, .0011, .008, .005)
        gr([s.torso(sg*(.66+.10*S(pi*i/20)), .655+.30*i/20, .0022) for i in range(21)], .0012); gr([s.torso(sg*1.62, HEM+.52*i/20, .0022) for i in range(21)], .0011); gr([s.torso(sg*(.75+.85*u), 1.150-.012*S(pi*u), .0030) for u in (i/14 for i in range(15))], .0012); gr([s.torso(pi+sg*(.52-.16*S(pi*i/24)), HEM+.62*i/24, .0024) for i in range(25)], .0012)
    gr([s.torso(pi, HEM+.62*i/20, .0026) for i in range(21)], .0013); gr([s.torso(pi+.035, HEM+.16*i/8, .003) for i in range(9)], .0020); jahit([s.torso(2*pi*i/200, HEM+.022, .0022) for i in range(201)], jh, B, .0011, .008, .005)
    hijab_badan(s)

# -------------------------------------------------------------------- hijab
def hijab_badan(s):
    """juntai hijab: menutup leher dan dada, ujung segitiga di depan dan belakang; pendek di bahu supaya lengan bebas"""
    B = s.badan; m = kain_hijab(); N, K = 240, 60; dl = mat('#8F939D', .7)
    def bentuk(ujung_d, ad, ujung_b, L, o, lip, z0=1.305):
        def tepi(a):
            A = abs((a-ad+pi) % (2*pi)-pi); C = pi-abs((a+pi) % (2*pi)-pi); sm = 1.158
            return sm-(sm-ujung_d)*max(0, 1-A/L)**.92-(sm-ujung_b)*max(0, 1-C/1.15)**.92
        def p(a, u):
            za = z0-.050*max(0, Co(a))**1.5; z = za+(tepi(a)-za)*u; q = S(a); c = Co(a); t = ss(0, 1, (za-z)/(.150-.055*max(0, c))); at = Vector((.140*q, -(.150-.035*max(0, c))*c-.004, z)); bw = s.torso(a, min(z, 1.150), 0); bw.z = z
            A = abs((a-ad+pi) % (2*pi)-pi); lp = lip(a, u, z, A)*ss(.04, .30, u); d = Vector((q, -c, 0)); bh = .030*abs(q)**3*g1_(z-1.19, .05)
            return at.lerp(bw, t)+d*(o+.016+.012*S(pi*min(1, u))+lp+bh*0)
        return p, tepi
    # lapis utama: lipatan menggantung dari dagu ke bahu
    lip = lambda a, u, z, A: (.0085*S((z+.055*A*A-.02*A)*88+.9*S(a*2))*ss(1.25, .55, A)*ss(.955, 1.03, z)+.0055*S(a*13+1.2*S(a*3))*ss(.9, 1.6, A))
    def buat(p, a0, a1, tutup):
        M = N if tutup else 90; V = [p(a0+(a1-a0)*i/(M if tutup else M-1), j/K) for j in range(K+1) for i in range(M)]
        o = mesh(V, [(j*M+i, j*M+(i+1) % M, (j+1)*M+(i+1) % M, (j+1)*M+i) for j in range(K) for i in range(M if tutup else M-1)], m, B, 180); W.luar(o); tebalkan(o, .0065, 1); return V, M
    p, t = bentuk(.872, .10, .915, 1.14, .012, lip); V, M = buat(p, 0, 2*pi, True); P = V[K*M:]; o = selang([q+Vector((0, 0, .002)) for q in P], [.0050]*M, m, B, 3); o.data.splines[0].use_cyclic_u = True
    P2 = [p(2*pi*i/240, .955) for i in range(241)]; jahit([q+(q-Vector((0, 0, q.z))).normalized()*.0072 for q in P2], dl, B, .0010, .007, .005)
    # lapis atas: ujung kedua, menyilang dari kanan layar ke kiri
    lip2 = lambda a, u, z, A: .0070*S((z-.16*a)*82+.5)*ss(.99, 1.06, z)
    p2, t2 = bentuk(.965, -.32, 1.158, .86, .024, lip2); V, M = buat(p2, -1.18, .54, False); P = V[K*M:]; selang(P, [.0048]*M, m, B, 3)
    # bros mutiara kecil
    q = p2(-.62, .60); d = Vector((q.x, q.y, 0)).normalized(); q += d*.012; em = mat('#D9B25C', .22, .95); ball(.0145, q+d*.004, mat('#F6F1E8', .12, 0, 1), B, 3)
    sx = d.cross(Vector((0, 0, 1))); [ball(.0066, q+sx*.0205*Co(2*pi*i/8)+Vector((0, 0, .0205*S(2*pi*i/8))), em, B, 2) for i in range(8)]

def tepi_(ps): c, q = Co(ps), S(ps); return (40 if c > 0 else 58.5)*c*c+(53.5+1.5*max(0, -c))*q*q      # bukaan wajah: atas, bawah, samping
def arah_(ps, th): x, z, y = S(th)*S(ps), S(th)*Co(ps), -Co(th); return math.degrees(math.atan2(x, -y)), math.degrees(asin(z))

def kepala_mukti(s):
    """hijab di kepala, ciput, rona kulit"""
    H, k = s.kpl, s.k; k.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value = 0; m = kain_hijab(); N, K = 260, 110; V = []
    [tempel(oval(1.5, .7, 16), sg*3.1, -14.6, mat('#B5705A', .8), H, .002, .0005, 2) for sg in (1, -1)]
    def tb(ps, u):
        c, q = Co(ps), S(ps); bw = ss(.2, -1, c); at = ss(.55, 1, c)
        t = .050+.026*g1_(u-.32, .34)+.034*bw*ss(0, .3, u)*ss(1, .6, u)-.016*ss(.5, .9, u)+.020*at*g1_(u-.03, .07)                                 # dahi sedikit tegak
        sisi = ss(.05, .5, abs(q))*ss(.9, .3, c)
        t += (.0150*(S(u*40+2.2*ps*(1 if ps < pi else -1)+.8*S(ps*2))))*sisi*ss(.05, .14, u)*ss(.62, .36, u)                      # lipatan mengikuti wajah ke arah dagu
        t += .0060*S(ps*5+u*7)*ss(.35, .6, u)*ss(1, .8, u)
        t -= .011*g1_(u-.060, .014)*(1-.95*at)                                                                                    # lipatan tepi
        return t*min(1, .62+u*7)
    for j in range(K+1):
        u = (j/K)**1.25
        for i in range(N): ps = 2*pi*i/N; t0 = math.radians(tepi_(ps)); V.append(kepala_(*arah_(ps, t0+(pi-t0)*u), tb(ps, u)))
    mesh(V, [(j*N+i, j*N+(i+1) % N, (j+1)*N+(i+1) % N, (j+1)*N+i) for j in range(K) for i in range(N)], m, H, 180, 1e-5)
    P = [kepala_(*arah_(2*pi*i/N, math.radians(tepi_(2*pi*i/N)+.4)), tb(2*pi*i/N, 0)-.011) for i in range(N)]; o = selang(P, [.0135]*N, m, H, 6); o.data.splines[0].use_cyclic_u = True
    P = [kepala_(*arah_(2*pi*i/N, math.radians(tepi_(2*pi*i/N)+1.6)), .008) for i in range(N)]; o = selang(P, [.0150]*N, m, H, 4); o.data.splines[0].use_cyclic_u = True      # lapisan dalam, menutup celah ke wajah
    dl = mat('#9195A0', .7); f = lambda i, d: (lambda ps: kepala_(*arah_(ps, math.radians(tepi_(ps)+d)), tb(ps, math.radians(d)/(pi-math.radians(tepi_(ps))))+.0012))(2*pi*i/N); jahit([f(i, 4.2) for i in range(N+1)], dl, H, .0011, .009, .006)
    # ciput: pita kaus cokelat muda di dahi
    c1 = kain(CIPUT, .78, 500, .10); V = []; n, kk = 70, 10
    for j in range(kk+1):
        v = j/kk
        for i in range(n+1): ps = math.radians(-74+148*i/n); w = 7.2*max(0, Co(ps*1.18))**.55; V.append(kepala_(*arah_(ps, math.radians(tepi_(ps)+3-(w+3)*v)), .003+.013*S(pi*min(1, .5+.5*v))**.5))
    W.luar(mesh(V, petak(n, kk), c1, H, 180)); jahit([V[(kk-3)*(n+1)+i]*1.0025 for i in range(3, n-2)], mat('#6E4A35', .8), H, .0010, .007, .005)
    # rona pipi dan bibir lembut di kulit
    h = next(o for o in H.children if o.type == 'MESH' and len(o.data.vertices) > 60000); at = h.data.color_attributes.new('rona', 'FLOAT_COLOR', 'POINT'); a, b, d = lin(KULIT), lin('#EE7F70'), lin('#E2AE8D')
    for v in h.data.vertices:
        p = v.co.normalized(); A, E = abs(math.degrees(math.atan2(p.x, -p.y))), math.degrees(asin(p.z)); u = .30*math.exp(-((A-35)/11)**2-((E+15)/8)**2)+.10*math.exp(-(A/7)**2-((E+11)/5)**2); w = .22*g1_(A-20.5, 10)*g1_(E-7, 5)
        q = [x+(y-x)*u for x, y in zip(a, b)]; at.data[v.index].color = (*[x+(y-x)*w for x, y in zip(q, d)], 1)
    mm = k.copy(); q = mm.node_tree; n = q.nodes.new('ShaderNodeVertexColor'); n.layer_name = 'rona'; q.links.new(n.outputs[0], q.nodes['Principled BSDF'].inputs['Base Color']); h.data.materials[0] = mm

# -------------------------------------------------------------------- wajah
def senyum_mata(s, sg, X, Y, kuat=1):
    """garis senyum halus di sudut luar mata"""
    for d, z, p in ((1.0, 1.2, 4.6), (1.2, -1.0, 4.8), (.8, -3.1, 4.0)): s.sementara.append(garis([(sg*(X+12.8+d), Y+z), (sg*(X+12.8+d+p*.5), Y+z*1.35+.1), (sg*(X+12.8+d+p), Y+z*2.0)], .0024*kuat, mat('#EDC4AB', .7), s.kpl, -.0010, .15))

def mata_(s, sg, jenis, lirik, X=20.5, Y=.8):
    """mata ceria: kelopak bawah terangkat, bulu mata lentik, ujung luar sedikit naik"""
    a, H = s.sementara, s.kpl; hit = mat('#1A110E', .35, 0, .3); haru = s.haru; jenis = 'haru' if haru else jenis; rx, up, lo, r = {'buka': (10.6, 6.2, 3.7, 5.2), 'lebar': (11.0, 9.6, 7.2, 5.1), 'sipit': (11.0, 4.7, 1.7, 5.0), 'haru': (10.8, 6.0, 3.4, 5.5)}[jenis]; q = dio.KELOPAK[0]; up, lo = up*q, lo*q
    f = lambda x: max(0, 1-abs(x/rx)**2.2)**.72; U = lambda x: sg*x/rx; hi = lambda x: up*f(x)+.8*U(x); lw = lambda x: -lo*f(x)+.8*U(x); xs = [-rx+2*rx*i/28 for i in range(29)]
    a.append(tempel([(x, hi(x)) for x in xs]+[(x, lw(x)) for x in xs[-2:0:-1]], sg*X, Y, mat('#FBF7F3', .5), H, .002, .007))
    lx, ly = lirik; cx, cy = max(-4, min(4, lx*.9))-sg*.4, max(-3, min(3, ly*.7))+(1.4 if jenis == 'sipit' else .7)
    def bulat(q, m, o, x0=0, y0=0, n=36):
        P = [(cx+x0+q*Co(t), cy+y0+q*1.08*S(t)) for t in (2*pi*i/n for i in range(n))]; P = [(max(-rx+.3, min(rx-.3, x)), y) for x, y in P]; P = [(x, max(lw(x)+.08, min(hi(x)-.08, y))) for x, y in P]; mx, my = sum(p[0] for p in P)/n, sum(p[1] for p in P)/n
        a.append(tempel([(x-mx, y-my) for x, y in P], sg*X+mx, Y+my, m, H, o, .0008, 4))
    bulat(r, W.redup('#1C100B'), .0095); bulat(r*.84, W.redup('#4C2A15'), .0108); bulat(r*.60, W.redup('#6A3E1F'), .0114, 0, -r*.26); bulat(r*.45, W.redup('#0B0605'), .0121)
    if q > .5:
        bulat(1.6 if haru else 1.3, mat('#FFFFFF', .2, emit=.8), .0136, 1.6, 1.7 if jenis != 'sipit' else .9, 16); bulat(1.0 if haru else .6, mat('#FFFFFF', .2, emit=.5), .0136, -1.8, -1.4 if jenis != 'sipit' else -.4, 12)
        if haru:                                                                                   # genangan air mata dan setitik di sudut
            air = mat('#D3EEFF', .05, 0, 1, .22); a.append(garis([(sg*X+x, Y+lw(x)+.9) for x in (-rx*.86, -rx*.45, 0, rx*.45, rx*.86)], .0062, air, H, .0140, .35)); p = kepala_(sg*(X+rx*.62), Y-lo-1.6, .012); a.append(ball(.0135, p, air, H, 3, (.85, .6, 1.15))); a.append(ball(.0036, p+Vector((-.0035, -.0088, .0055)), mat('#FFFFFF', .2, emit=.8), H, 2))
    kl = mat('#F1C9AF', .55); cp = lambda x: max(-rx, min(rx, x)); tb = lambda x: (2.7 if jenis != 'lebar' else 1.7)*max(0, 1-(x/(rx*1.10))**4); X_ = [-rx*1.07+2.14*rx*i/24 for i in range(25)]
    vs = [kepala_(sg*X+x, Y+hi(cp(x))-.3+(tb(x)+.5)*v/6, .001+.0125*S(pi*(.12+.88*v/6))**.6*max(0, 1-(x/(rx*1.09))**6)) for v in range(7) for x in X_]; a.append(mesh(vs, petak(24, 6), kl, H, 180))
    a.append(garis([(sg*X+x, Y+hi(cp(x))+tb(x)+.6) for x in (-rx*.86, -rx*.4, 0, rx*.4, rx*.86)], .0034, mat('#CB9170', .7), H, .001, .25))
    a.append(garis([(sg*(X+x), Y+max(hi(sg*x), -9)+.1) for x in (-rx, -rx*.7, -rx*.3, rx*.15, rx*.6, rx*.9, rx)]+[(sg*(X+rx+1.9), Y+2.5)], .0086, hit, H, .010, .42)); a.append(garis([(sg*X+x, Y+lw(x)-.1) for x in (-rx*.85, -rx*.3, rx*.3, rx*.85)], .0032, mat('#7E4A33', .6), H, .006, .3))
    for i in range(8):                                                                             # bulu mata lentik
        x = rx*(-.35+.185*i); y0 = Y+hi(sg*x)+.3; l = 1.1+.20*i; m_ = .10+.16*i; Q = [kepala_(sg*(X+x+m_*l*t*.6), y0+l*t, .011+.022*S(pi*.5*t)*(1-.25*t)) for t in (0, .35, .7, 1)]; a.append(selang(catmull(Q, 4), [.0030*(1-.8*j/12) for j in range(13)], hit, H, 2))
    if jenis != 'lebar': a.append(garis([(sg*X+x, Y+lw(x)-2.4+(.09*x*x/rx)) for x in (-rx*.7, -rx*.25, rx*.25, rx*.7)], .0034, mat('#E3B496', .7), H, -.0008, .2))
    if jenis in ('sipit', 'haru'): senyum_mata(s, sg, X, Y)

def alis_(s, sg, y, miring, X=21):
    """alis tipis lembut melengkung, berhelai"""
    y -= 3.4; m = mat('#4A3428', .7); R = random.Random(7+sg); t = math.radians(miring*26-9); c, n = Co(t), S(t); rot = lambda x, z: (sg*(x*c-z*n), z*c+x*n); lk = lambda x: 2.9-.021*(x-3.2)**2
    P = [(x, lk(x)+h) for x, h in [(-11.6+25.2*i/14, 1.15-.95*(i/14)**1.4) for i in range(15)]]+[(x, lk(x)-h) for x, h in [(-11.6+25.2*i/14, 1.05-.9*(i/14)**1.4) for i in range(14, -1, -1)]]; Q = [rot(*p) for p in P]; my = sum(q[1] for q in Q)/len(Q); s.sementara.append(tempel([(a, b-my) for a, b in Q][::-sg], sg*X, y+my, m, s.kpl, .001, .0075, 4))
    for i in range(20): x = -11.4+1.12*i+R.uniform(-.3, .3); z = lk(x)-.9; P = [rot(x, z), rot(x+1.2, lk(x+1.2)+.1), rot(x+2.6, lk(x+2.6)+.55)]; s.sementara.append(garis([(sg*X+u, y+v) for u, v in P], .0028, m, s.kpl, .0085, .25))

def gigi_atas(s, Y, w, naik, tb, t1):
    """senyum lebar hangat memperlihatkan gigi atas"""
    q = (w, naik, tb); W.sabit(s, *q, 1.07, 1.1, 1.17, Y, mat(BIBIR, .42, 0, .15), .001, .010); W.sabit(s, *q, 1, 0, 1, Y, mat('#4E171A', .5), .0098)
    if t1 < .6: s.sementara.append(tempel(oval(8.4, tb*.20), 0, Y-tb*.76, mat('#DD6E78', .45), s.kpl, .0106, .007))
    W.sabit(s, *q, .95, -.3, t1, Y, mat('#FFFCF6', .25, 0, .4), .0114, .003); gg = mat('#E6DED3', .5); g = lambda x: naik*(abs(x)/w)**1.8; h = lambda x: max(0, 1-abs(x/w)**2.6)**.7
    for x in (-9.2, -5.6, -1.95, 1.95, 5.6, 9.2): s.sementara.append(garis([(x, Y+g(x)-.4*h(x)-.2), (x, Y+g(x)-tb*(t1-.05)*h(x)+.2)], .0009, gg, s.kpl, .0146, .8))
    W.lesung(s, Y, w+5.5)

# -------------------------------------------------------------------- jam, sepatu, rok
def jam_(s, E, f):
    """jam logam perak: gelang bersekat, muka bundar kecil"""
    add = s.sementara.append; pk, gl = mat('#D5DAE1', .20, .95), mat('#8E95A1', .3, .9); x = -.030; N = 22
    for i in range(N):
        t = 2*pi*i/N; q = Vector((x, .0585*Co(t), .0585*S(t))); o = box((.021, .0155, .0062), (0, 0, 0), pk, E, .0022); o.matrix_local = Matrix.Translation(q) @ Matrix(((1, 0, 0), (0, -S(t), Co(t)), (0, Co(t), S(t)))).to_4x4(); add(o)
    c = selang([Vector((x, .0575*Co(2*pi*i/48), .0575*S(2*pi*i/48))) for i in range(48)], [.0040]*48, gl, E, 2); c.data.splines[0].use_cyclic_u = True; add(c)
    J = empty((x, 0, -f*.0600), parent=E); J.rotation_euler = (0 if f < 0 else pi, 0, 0); add(J)
    add(cyl(.0285, .010, (0, 0, 0), pk, J, .003, n=48)); add(cyl(.0268, .0035, (0, 0, .0085), mat('#EEF1F5', .14, .95), J, .001, n=48)); add(cyl(.0228, .0012, (0, 0, .0116), mat('#F6F4EE', .25, .1, .6), J, 0, n=48)); add(cyl(.0035, .007, (0, .0285, .005), pk, J, .001, rot=(-90, 0, 0), n=16))
    for t in range(12): c, q = Co(t*pi/6), S(t*pi/6); add(selang([Vector((.0172*c, .0172*q, .0130)), Vector((.0204*c, .0204*q, .0130))], [.0010 if t % 3 else .0015]*2, mat('#5B6270', .3, .7), J, 2))
    for t, l, r in ((2.35, .0110, .0014), (.75, .0160, .0011)): add(selang([Vector((0, 0, .0134)), Vector((l*Co(t), l*S(t), .0134))], [r]*2, mat('#2A2E38', .3), J, 2))

def sepatu_(s, E):
    """pantofel hitam wanita: ujung membulat, hak rendah, gesper kecil"""
    add = s.sementara.append; y0, y1 = .085, -.225; ht = mat('#17181C', .24, 0, .6)
    lb = lambda t: (.056+.015*ss(.35, .72, t))*max(0, 1-abs(2*t-1)**3.2)**(1/2.5); tg = lambda t: (.098-.052*ss(.30, .80, t))*max(0, 1-ss(.86, 1, t)**2*.75)*(1 if t > .06 else .74+.26*(t/.06)); lt = lambda t: .034*ss(.62, .16, t)
    def P(t, th, o=0): c, q = Co(th), S(th); return Vector(((lb(t)+o)*math.copysign(abs(c)**.74, c), y0+(y1-y0)*t+(o if t < .1 else -o if t > .9 else 0), .022+lt(t)+(tg(t)+o)*max(0, q)**.8))
    vs = [P(i/40, pi*j/28) for j in range(29) for i in range(41)]; add(mesh(vs, petak(40, 28), ht, E, 180))
    def sol(a0, b0, za, zb, m, o): n = 30; R = [(lb(a0+(b0-a0)*i/n)+o, y0+(y1-y0)*(a0+(b0-a0)*i/n), a0+(b0-a0)*i/n) for i in range(n+1)]; L = R+[(-w, y, t) for w, y, t in reversed(R)]; nn = len(L); add(mesh([Vector((x, y, h(t))) for h in (za, zb) for x, y, t in L], [(i, (i+1) % nn, nn+(i+1) % nn, nn+i) for i in range(nn)]+[tuple(range(nn)), tuple(nn+i for i in range(nn))], m, E, 40))
    sol(0, 1, lambda t: .010+lt(t), lambda t: .026+lt(t), mat('#0B0C0F', .5), .005); sol(.02, .27, lambda t: 0, lambda t: .014+lt(t), mat('#0B0C0F', .4), -.002); sol(.45, .95, lambda t: 0, lambda t: .014+lt(t), mat('#0B0C0F', .6), -.003)
    add(selang([P(.62, pi*(.12+.76*i/16), .003) for i in range(17)], [.0050]*17, ht, E, 3)); add(box((.030, .006, .016), P(.62, pi/2, .006), mat('#D9B25C', .22, .95), E, .002, (-62, 0, 0)))

def rok_(s, kk, kn, lutut):
    """rok panjang yang membungkus kedua kaki, jadi ikut melangkah tanpa tertembus"""
    M = Matrix.Translation(s.badan.location) @ s.badan.rotation_euler.to_matrix().to_4x4(); C = []
    for sg, f in ((-1, kk), (1, kn)):
        A = M @ Vector((sg*.112, 0, .60)); e, b = sendi(A, Vector(f)+Vector((0, 0, .11)), .347, .347, lutut); P = lentur(A, e, b); L = [0]
        for p, q in zip(P, P[1:]): L.append(L[-1]+(q-p).length)
        C.append([di_(P, L, L[-1]*j/60) for j in range(61)])
    n = 200; V = []
    for j in range(61):
        a, b = C[0][j], C[1][j]; t = j/60; mid = (a+b)/2; h = (b-a)/2; H = Vector((h.x, h.y, 0)); l = max(H.length, 1e-4); ax = H/l; r = .118+.012*g1_(t, .3)+.022*ss(.35, 1, t)
        for i in range(n):
            w = 2*pi*i/n; d = Vector((Co(w), S(w), 0)); k = math.tanh(2.1*d.dot(ax))/.9705; am = ss(.10, .75, t); lp = am*(.0085*S(w*9+.7*S(w*2)+t*.8)+.0035*S(w*17+1+t*1.5)); V.append(mid+h*k+d*(r+lp)*(1 if abs(d.y) < .01 else 1)-Vector((0, 0, .020*ss(.8, 1, t))))
    cel = kain(ROK, .72, 500, .12); F = lambda q, b: [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(q, b) for i in range(n)]
    Q = V[60*n:]; c = sum(Q, Vector())/n; V += [c+(q-c)*.93+Vector((0, 0, .004)) for q in Q]+[c+(q-c)*.90+Vector((0, 0, .10)) for q in Q]
    o = mesh(V, F(0, 62), cel, s.akar, 180); s.sementara.append(o)
    s.sementara.append(jahit([V[57*n+i % n]+(V[57*n+i % n]-c).normalized()*.0006 for i in range(n+1)], mat('#3B3D48', .8), s.akar, .0010, .008, .006))

@contextlib.contextmanager
def jadi_mukti():
    """ganti sementara bagian Dio dengan bagian Bu Mukti"""
    ganti = [(dio, dict(bentuk_kepala=kepala_, BADAN=BADAN_, lipatan=lipatan_, baju=baju_, kepala_dio=kepala_mukti, mata=mata_, alis=alis_, sepatu=sepatu_)), (W, dict(kepala_=kepala_, BIBIR=BIBIR))]; lama = [(m, {k: getattr(m, k) for k in d}) for m, d in ganti]; g = tokoh.GAYA['dio']
    [setattr(m, k, v) for m, d in ganti for k, v in d.items()]; tokoh.GAYA['dio'] = MUKTI
    try: yield
    finally: [setattr(m, k, v) for m, d in lama for k, v in d.items()]; tokoh.GAYA['dio'] = g

SANTAI = dict(ki=(-.405, -.07, .618), siku_ki=(-1, .25, .1), jempol_ki=(.62, -.80, 0), bentuk_ki='santai', ka=(.405, -.07, .618), siku_ka=(1, .25, .1), jempol_ka=(-.62, -.80, 0), bentuk_ka='santai', kaki_ki=(-.085, 0, 0), kaki_ka=(.085, 0, 0), arah_ki=(0, 0, -10), arah_ka=(0, 0, 10), lutut=(0, -1, 0), condong=(-2, 0, 0), kepala_rot=(-2, 0, 0))

class Mukti(Tokoh):
    def __init__(s, loc=(0, 0, 0), rot=0, skala=1):
        with jadi_mukti(): super().__init__('dio', loc, rot, skala)
        s.kpl.scale = (.775,)*3; s.kpl.location.z = 1.608
    def torso(s, a, z, o=0):
        with jadi_mukti(): p = super().torso(a, z, o)
        p.y -= .022*g1_(z-1.0, .10)*g1_(abs((a+pi) % (2*pi)-pi)-.50, .42); return p
    def bangun_badan(s):
        """blazer sampai pinggul"""
        n, k = 240, 170; put = putih(); zs = [HEM+(1.215-HEM)*j/k for j in range(k+1)]; A = [2*pi*i/n for i in range(n)]
        V = [s.torso(a, HEM, -.030)+Vector((0, 0, .09)) for a in A]+[s.torso(a, HEM, -.010)+Vector((0, 0, .002)) for a in A]+[s.torso(a, z) for z in zs for a in A]
        mesh(V, [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(k+2) for i in range(n)]+[tuple((k+2)*n+i for i in range(n))], put, s.badan, 60); s.pinggul = None; baju_(s)
    def pose(s, rentang=1, **k):
        k = {**SANTAI, **k}; asli = tokoh.sendi; tokoh.sendi = lambda a, b, l1, l2, n: asli(a, b, l1*rentang, l2*rentang, n) if l1 == .27 else asli(a, b, l1, l2, n)
        try:
            with jadi_mukti():
                super().pose(**k)
                for o in s.sementara:
                    if o.type == 'CURVE' and o.parent == s.badan and o.data.bevel_depth == 1: o.data.bevel_depth = 1.09                      # lengan blazer longgar
                for o in [o for o in s.sementara if o.type == 'CURVE' and o.parent == s.akar]: s.sementara.remove(o); bpy.data.objects.remove(o)      # kaki diganti rok
        finally: tokoh.sendi = asli
        rok_(s, k['kaki_ki'], k['kaki_ka'], k['lutut']); return s
    def wajah(s, mulut='tenang', mata='buka', alis=0, **k):
        m = dict(tenang=W.tenang_, o=W.kaget_, serius=W.serius_, datar=W.serius_).get(mulut); buka = mulut in ('senyum', 'gigi', 'haru', 'tawa'); haru = s.haru = mata == 'haru'; super().wajah(mulut='' if m or buka else mulut, mata='buka' if haru else mata, alis=alis, **k)
        if m: m(s, -30.5)
        elif mulut == 'tawa': gigi_atas(s, -29.6, 16.5, 5.0, 16, .36)
        elif buka: gigi_atas(s, -30.8 if mulut != 'haru' else -30.4, *((16.5, 4.7, 8.8, .80) if mulut != 'haru' else (14.0, 4.0, 6.0, .82)))
        if mata == 'senang':
            for sg in (1, -1): senyum_mata(s, sg, 20.0, 2.5, 1.15); [s.sementara.append(garis([(sg*(20.5+x), y), (sg*(21.6+x), y+1.3), (sg*(22.9+x), y+2.2)], .0030, mat('#17130F', .3, 0, .4), s.kpl, .011, .3)) for x, y in ((5.2, 7.0), (7.4, 4.4), (9.2, 1.2))]
    tangan = W.Wisnu.tangan
    def manset_(s, E, f, sg):
        """ujung lengan blazer: tepi tebal, jahitan, tiga kancing kecil"""
        add = s.sementara.append; pt = putih(); G = 48; x0, x1 = -.150, -.058; r0, r1 = .0905, .0945; Pf = [(x0-.012, r0-.012), (x0, r0), ((x0+x1)/2, r0+.0022), (x1-.004, r1), (x1, r1-.002), (x1, r1-.008), (x1-.045, r1-.013)]
        V = [Vector((x, r*Co(2*pi*i/G), r*S(2*pi*i/G))) for x, r in Pf for i in range(G)]; add(mesh(V, [(j*G+i, j*G+(i+1) % G, (j+1)*G+(i+1) % G, (j+1)*G+i) for j in range(len(Pf)-1) for i in range(G)], pt, E, 60)); jt = mat('#BFC5CF', .7)
        add(jahit([Vector((x1-.016, (r1+.0004)*Co(2*pi*i/60), (r1+.0004)*S(2*pi*i/60))) for i in range(61)], jt, E, .0011, .008, .005)); t = math.radians(-118); u = Vector((0, Co(t), f*S(t)))
        for x in (-.078, -.100, -.122): o = ball(.0085, (0, 0, 0), mat('#E4DDD0', .2, 0, .8), E, 3); o.matrix_local = Matrix.Translation(Vector((x, 0, 0))+u*(r0+.004)) @ u.to_track_quat('Z', 'Y').to_matrix().to_4x4() @ Matrix.Diagonal((1, 1, .45, 1)); add(o)
        if sg > 0: jam_(s, E, f)

def tinggi():
    """tinggi tiap tokoh di adegan, menurut posisi x"""
    bpy.context.view_layer.update(); T = {}
    for o in bpy.data.objects:
        if o.type != 'MESH' or not o.parent or len(o.data.vertices) < 2000: continue
        t = o
        while t.parent: t = t.parent
        x = round(t.location.x, 2); T[x] = max(T.get(x, 0), max((o.matrix_world @ v.co).z for v in o.data.vertices))
    return {k: round(v, 3) for k, v in T.items()}

if __name__ == '__main__':
    A = sys.argv[1:]; k = float(A[2]) if len(A) > 2 else 1; spp = int(A[3]) if len(A) > 3 else 40; os.makedirs(A[0], exist_ok=True)
    for n in A[1].split(','):
        reset(); bpy.context.scene.render.use_persistent_data = False; stage('#AEB9C6', power=1.65, fill=.46); w, h = 1080, 1920
        if n == 'banding':
            from muhajir import Muhajir
            W.Wisnu((-.98, 0, 0), 0).pose(); Mukti((0, 0, 0), 0).pose(**POSE['lipat'], **EKSPRESI['senyum']); Muhajir((.98, 0, 0), 0).pose(); w, h = 1920, 1620; camera((0, 0, 1.05), 9, 0, 3, 118)
        else:
            M = Mukti((0, 0, 0), {'samping': 90, 'belakang': 180, 'wajah34': 35, 'serong': 35}.get(n, 0)); wj = {} if n in ('serius',) else EKSPRESI['senyum']; M.pose(**(dict(EKSPRESI[n]) if n in EKSPRESI else {**POSE.get('lipat' if n == 'serong' else n, {}), **wj}))
            if n in EKSPRESI: camera((0, 0, 1.72), 8, 0, 2, 262); h = 1080
            elif n in ('wajah', 'wajah34'): camera((0, 0, 1.70), 8, 0, 2, 185)
            else: camera((0, 0, 1.05), 9, 0, 3, 100 if n in ('ajak', 'lambai') else 118)
        print('TINGGI', n, tinggi(), flush=True); render(os.path.abspath(f'{A[0]}/{n}.png'), round(w*k), round(h*k), spp)
