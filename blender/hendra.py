"""Pak Hendra, SPV galak (dari lembar karakter kartun lama): kulit kuning langsat, rambut hitam klimis, alis tebal menukik, tanpa kumis, kemeja putih lengan panjang, dasi merah.
  from hendra import Hendra;  H = Hendra(loc, rot, skala);  H.pose(mulut='bentak', mata='lebar', urat=1)      # skala sama dengan Dio; tinggi tambahan sudah dihitung
Turunan spv.Spv. mulut: 'cemberut' (bawaan), 'geram', 'bentak', 'sinis', 'senyum' (santai). mata: 'buka', 'lebar', 'sipit'.
python hendra.py <folder> <badan,samping,belakang,wajah,wajah34,santai,geram,bentak,sinis,tinggi,poster,marah> [skala] [sampel]"""
import spv, dio, tokoh, contextlib; from spv import *
from spv import g1_
HENDRA = dict(SPV, kulit='#EDB98F', baju='#FAFAF7', celana='#1E1F24', rambut='#0F0D0D', lengan='panjang', nama='HENDRA', uj=.93, manset='#F1F1EE', lis='#DADDE2', kelopak='#D39A74', garis_mata='#96583F')

def kepala_(az, el, o=0):
    """lebih muda dan mulus dari SPV: pipi bulat, rahang tegas, hidung sedang"""
    a, e = math.radians(az), math.radians(el); x, y, z = S(a)*Co(e), -Co(a)*Co(e), S(e); p = 2.62; A = (az+180) % 360-180; B = abs(A); lebar = .925+.028*g1_(z+.40, .26)-.030*ss(.35, .9, z)-.05*ss(-.55, -.95, z)
    r = 1/((abs(x)/lebar)**p+(abs(y)/.955)**p+(abs(z)/1.09)**p)**(1/p); r += .042*g1_(A, 15)*g1_(el+55, 13)
    if B < 60:
        r += .020*g1_(B-17, 13)*g1_(el-14, 5.5)-.008*g1_(A, 5)*g1_(el-10, 6)+.128*g1_(A, 4.9)*g1_(el+9.6, 4.7)+.062*g1_(A, 3.6)*g1_(el-1, 9)+.052*g1_(B-7.0, 2.8)*g1_(el+11.8, 3.2)
        r -= .008*g1_(B-(15.5+.20*max(0, -el-12)), 2.4)*ss(-10, -15, el)*ss(-34, -27, el)
    return Vector((x, y, z))*(.43*r+o)

def kepala_hendra(s):
    H, k = s.kpl, s.k
    for sg in (1, -1):
        ball(.104, kepala_(sg*91, -5, .006), k, H, 4, (.42, .74, 1.08)); ball(.060, kepala_(sg*85, -4, .034), mat('#CB8A66', .7), H, 3, (.30, .55, 1.0)); ball(.034, kepala_(sg*90, -17, .02), k, H, 3, (.6, .8, 1))
        P = catmull([kepala_(sg*b, e, .044+h) for b, e, h in ((84, 1, -.012), (88, 9, .006), (94, 9, .012), (99, 1, .010), (99, -8, .006), (95, -17, .002), (89, -20, -.006))], 6); selang(P, [.0130*(.55+.45*S(pi*i/(len(P)-1))) for i in range(len(P))], k, H)
        tempel(oval(1.7, .75, 14), sg*3.7, -14.8, mat('#A9654E', .8), H, .002, .0005, 2)
    lk = mat('#C48A66', .7); L = lambda P, r=.0060, o=-.0012: garis(P, r, lk, H, o, .15)
    for sg in (1, -1): L([(sg*2.6, 8), (sg*3.3, 12), (sg*2.6, 16.5)], .0075); L([(sg*12, -14), (sg*16, -19), (sg*17.5, -25)], .0055); L([(sg*13, -7), (sg*19, -8.8), (sg*26, -6.4)], .0045)
    m = s.k.copy(); t = m.node_tree; b = t.nodes['Principled BSDF']; g = t.nodes.new('ShaderNodeTexCoord'); L_ = t.links.new; warna = None              # rona pipi lembut, menyatu dengan kulit
    for sg in (1, -1):
        c = kepala_(sg*33, -13); mp = t.nodes.new('ShaderNodeVectorMath'); mp.operation = 'DISTANCE'; mp.inputs[1].default_value = c; L_(g.outputs['Object'], mp.inputs[0]); r = t.nodes.new('ShaderNodeMapRange'); r.interpolation_type = 'SMOOTHERSTEP'; L_(mp.outputs['Value'], r.inputs[0])
        for i, q in ((1, .02), (2, .125), (3, .36), (4, 0)): r.inputs[i].default_value = q
        x = t.nodes.new('ShaderNodeMixRGB'); L_(r.outputs[0], x.inputs[0]); x.inputs[2].default_value = (*lin('#E0745C'), 1)
        if warna: L_(warna, x.inputs[1])
        else: x.inputs[1].default_value = b.inputs['Base Color'].default_value
        warna = x.outputs[0]
    L_(warna, b.inputs['Base Color']); kulit_ = max((o for o in H.children if o.type == 'MESH'), key=lambda o: len(o.data.vertices)); kulit_.data.materials.clear(); kulit_.data.materials.append(m)
    spv.rambut_(s, [(0, 35), (12, 35.5), (24, 36), (34, 34), (42, 28), (49, 18), (56, 7), (63, -2), (71, -10), (79, -10), (86, 3), (94, 3), (103, -16), (114, -31), (130, -37), (180, -39)], kepala_, False, '#0F0D0D', (.24, 0, .55), .050)

def alis_(s, sg, y, miring, X=20.5):
    """alis hitam tebal lurus menukik tajam ke hidung"""
    y = y-19+14.6; m = mat('#0E0B0A', .5); th = .46+.10*miring; c, n = Co(th), S(th); P = [(-13.8, -3.1), (-14.6, .2), (-13.0, 3.3), (0, 3.7), (12.6, 2.4), (14.4, .2), (12.4, -2.2), (0, -3.2)]; Q = [(p[0], p[1]) for p in catmull([Vector((x, z, 0)) for x, z in P+P[:1]], 6)][:-1]
    rot = lambda x, z: (sg*(x*c-z*n), z*c+x*n); s.sementara.append(tempel([rot(x, z) for x, z in Q][::sg], sg*X, y, m, s.kpl, .001, .024, 6))
    for i in range(13): x = -12+1.8*i; s.sementara.append(garis([(sg*X+u, y+v) for u, v in (rot(x, -2.2), rot(x+1.5, .3), rot(x+3.2, 2.4))], .0050, m, s.kpl, .021, .15))

@contextlib.contextmanager
def jadi_hendra():
    """ganti sementara bagian Dio dengan bagian Hendra"""
    ganti = dict(bentuk_kepala=kepala_, BADAN=spv.BADAN_, lipatan=spv.lipatan_, baju=spv.baju_, kepala_dio=kepala_hendra, mata=spv.mata_, alis=alis_, sepatu=spv.sepatu_); lama = {k: getattr(dio, k) for k in ganti}; g = tokoh.GAYA['dio']
    [setattr(dio, k, v) for k, v in ganti.items()]; tokoh.GAYA['dio'] = HENDRA
    try: yield
    finally: [setattr(dio, k, v) for k, v in lama.items()]; tokoh.GAYA['dio'] = g

class Hendra(Spv): jadi = staticmethod(jadi_hendra); papan = 'HENDRA'; perut = .095; kumis = False; urat_ = (24, 29)

if __name__ == '__main__':
    from ruang import *; A = sys.argv[1:]; k = float(A[2]) if len(A) > 2 else 1; spp = int(A[3]) if len(A) > 3 else 40; os.makedirs(A[0], exist_ok=True)
    DIO_ = dict(ki=(-.27, -.12, .68), siku_ki=(-1, .25, .1), ka=(.36, -.06, .68), kaki_ki=(-.14, 0, 0), kaki_ka=(.14, 0, 0), arah_ki=(0, 0, -12), arah_ka=(0, 0, 14))
    for n in A[1].split(','):
        reset(); vw = bpy.context.scene.view_settings
        if n in ('poster', 'marah'):
            marketing(); cahaya_marketing(); vw.exposure = -.22
            if n == 'poster': B = Hendra((0, -1, 0), 8, 1.5); B.pose(ki=(-.30, -.13, .66), siku_ki=(-1, .3, .2), ka=(.30, -.13, .66), siku_ka=(1, .3, .2), kepala_rot=(4, 0, -8), condong=(3, 0, 0)); lampu_area((-3.5, -6, 5), 2, 200, '#FFE0B8', (0, -1, 2.3)); lampu_area((2.8, 1.4, 4.6), 1.2, 210, '#FFC68F', (0, -1, 2.6)); camera((0, 0, 2.25), 13, 0, 1.5, 88); fok = (0, -1.3, 2.4)
            else:
                B = Hendra((.78, -1, 0), -34, 1.5); B.pose(ka=(.30, -.13, .66), siku_ka=(1, .3, .2), ki=(-.40, -.44, 1.13), siku_ki=(-.6, .2, -1), bentuk_ki='tunjuk', jempol_ki=(0, 0, 1), mulut='bentak', mata='lebar', alis=.5, urat=1, condong=(7, 0, 0), kepala_rot=(4, 0, -4))
                D = Tokoh('dio', (-.88, -1, 0), 30, 1.5); D.pose(ki=(-.16, -.27, .86), ka=(.16, -.27, .86), siku_ki=(-1, .5, -.3), siku_ka=(1, .5, -.3), mulut='gelombang', mata='lebar', alis=-.9, naik=1, lirik=(3, 1.5), keringat=2, condong=(-7, 0, 0), kepala_rot=(-3, 0, 4)); lampu_area((-3.5, -6, 5), 2, 200, '#FFE0B8', (0, -1, 2.3)); lampu_area((3.2, 1.4, 4.6), 1.2, 170, '#FFC68F', (0, -1, 2.6)); camera((0, 0, 2.05), 13, 0, 2.5, 74); fok = (0, -1.2, 2.3)
            c = bpy.context.scene.camera.data; c.dof.use_dof = True; c.dof.focus_object = empty(fok); c.dof.aperture_fstop = .5; render(os.path.abspath(f'{A[0]}/{n}.png'), round(1080*k), round(1920*k), spp); continue
        stage('#D9DCE1', power=1.35, fill=.5); B = Hendra((0, 0, 0), {'samping': 90, 'belakang': 180, 'wajah34': 32, 'tinggi': 6}.get(n, 0)); w, h = 800, 1200
        if n in ('badan', 'samping', 'belakang'): B.pose(**(dict(ki=(-.30, -.13, .66), siku_ki=(-1, .3, .2), ka=(.30, -.13, .66), siku_ka=(1, .3, .2)) if n == 'badan' else {})); camera((0, 0, 1.19), 9, 0, 4, 116)
        elif n == 'tinggi': B.G.location = (.52, 0, 0); B.pose(lirik=(-3, -1), kepala_rot=(3, 0, -10)); D = Tokoh('dio', (-.52, 0, 0), 6); D.pose(**DIO_); camera((0, 0, 1.24), 9, 0, 4, 116); w = 1200
        else: B.pose(mulut=dict(geram='geram', bentak='bentak', sinis='sinis', santai='senyum').get(n, 'cemberut'), mata=dict(bentak='lebar', sinis='sipit', santai='lebar').get(n, 'buka'), urat=n == 'bentak', alis=dict(geram=.4, bentak=.4, santai=-.8).get(n, 0), naik=1 if n == 'santai' else 0); camera((0, 0, 1.92), 8, 0, 2, 225); h = 800
        render(os.path.abspath(f'{A[0]}/{n}.png'), round(w*k), round(h*k), spp)
