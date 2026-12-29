"""Video perpisahan, dua adegan helikopter di dealer Imbon Pontianak (30 fps, nomor frame video).
  python pisah_imbon_heli.py <folder> <awal> <akhir> [skala] [sampel]      # f0510.png dst; skala .5 = 540x960; file yang sudah ada dilewati
f 510-629   mendarat   siang hangat: helikopter turun, Pak Wisnu dan Bu Mukti menunggu, Pak Muhajir terlihat di jendela
f 900-959   jendela    menjelang senja: Pak Wisnu di dalam, tersenyum haru menatap keluar (larut 12 frame ke adegan berikut)
f 960-1079  berangkat  helikopter terangkat pelan, Pak Muhajir dan Bu Mukti melambai
Perlu di folder yang sama: helikopter.py, dealer_imbon*.py + tex_imbon/ + daihatsu-logo.svg (claude/dealer-imbon), wisnu.py, muhajir.py, mukti.py, pisah_gerak.py (claude/karakter-wisnu), tokoh.py + dio.py (pilot).
Langit sepertiga atas kosong untuk tulisan. Tanpa blur; bilah baling terlihat, bukan cakram. Set disimpan sementara sebagai .blend supaya pemakaian berikutnya cepat."""
import sys, os, tempfile; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tokoh, dealer_imbon as DI, pisah_gerak as PG, helikopter as HK, lib
from helikopter import *
FPS = 30; hal = PG.hal; seg = PG.seg_; ADEGAN = {}
HELI, ARAH = (2.3, 2.0), -38                                                 # titik mendarat, arah moncong (serong ke kamera)
ORANG = ((-2.50, -13.0, 0), (-1.05, -12.2, 0))                                # latar depan kiri, lebih dari 14 satuan dari poros baling
LARUT = (954, 965)

def buka_set(suas):
    f = f'{tempfile.gettempdir()}/imbon_heli_{suas}.blend'
    if not os.path.exists(f): DI.muka(suas); bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=f)
    bpy.ops.wm.open_mainfile(filepath=f); lib._m.clear()
def cahaya_lunak(ke, dari, e, col, uk=4):
    l = bpy.data.lights.new('lunak', 'AREA'); l.energy = e; l.size = uk; l.color = lin(col); o = bpy.data.objects.new('lunak', l); bpy.context.scene.collection.objects.link(o); o.location = dari; o.rotation_euler = (Vector(ke)-Vector(dari)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = o.visible_glossy = False
class Umbul:
    """empat umbul-umbul di belakang helikopter; kain bergelombang lebih kuat saat baling dekat tanah"""
    def __init__(s):
        s.L = []; k = DI.SK
        for i, (x, y) in enumerate(((-9.2, 11.5), (-7.2, 12.2), (8.0, 12.2), (10.0, 11.5))):
            a = bpy.data.objects.get(f'umbul_{i % 2}'); me = a.data.copy(); o = bpy.data.objects.new(f'umbul_heli_{i}', me); bpy.context.scene.collection.objects.link(o); o.location = (x, y, 1.55*k); o.scale = (k,)*3; cyl(.045, 5.0*k, (x, y, 0), mat('#C9CED4', .3, .8), None, 0, n=14); cyl(.33, .14, (x, y, 0), mat('#4A4F57', .5), None, .02, n=24)
            c = np.empty(len(me.vertices)*3); me.vertices.foreach_get('co', c); c = c.reshape(-1, 3); s.L.append((o, c, i))
    def gerak(s, t, kuat):
        for o, c, i in s.L:
            u = np.clip((c[:, 0]-c[:, 0].min())/np.ptp(c[:, 0]), 0, 1); v = c[:, 2]; w = 7.5+2.5*kuat; q = c.copy(); q[:, 1] = (.05+.17*kuat)*u*np.sin(5.5*u+1.6*v-w*t+i*1.7)+.04*kuat*u*np.sin(11*u-13*t+3*v+i); q[:, 0] -= .05*kuat*u*u*(1+np.sin(3.1*t+i))
            o.data.vertices.foreach_set('co', q.ravel()); o.data.update(); o.rotation_euler[2] = .35*kuat*math.sin(1.3*t+i)*.5

def siap_pilot(H):
    """Dio di kursi pilot: tangan di kemudi, headset hitam. Badannya dibuat sekali; sesudah itu hanya kepalanya yang digerakkan (sama dengan pisah_balikpapan.py)"""
    P = ADEGAN['P'] = tokoh.Tokoh('dio', (0, 0, 0), 0, 1.5); H.duduk(P, 'pilot', kaki_ki=(-.075, -.366, 0), kaki_ka=(.075, -.366, 0), arah_ki=(0, 0, 0), arah_ka=(0, 0, 0), mulut='senyum', mata='buka', ki=(-.12, -.40, .86), ka=(.14, -.40, .84), bentuk_ki='kepal', bentuk_ka='kepal'); bpy.context.view_layer.update(); inv = P.kpl.matrix_world.inverted(); V = []
    for o in P.kpl.children_recursive:
        if o.type == 'MESH' and len(o.data.vertices): V.append(np.array([(inv @ o.matrix_world @ v.co)[:] for v in o.data.vertices]))
    V = np.concatenate(V); tgh = V[np.abs(V[:, 1]) < .10]; w = float(tgh[np.abs(tgh[:, 2]) < .12][:, 0].max()); h = float(tgh[np.abs(tgh[:, 0]) < .08][:, 2].max()); hit, abu = mat('#17191E', .4), mat('#8A9099', .3, .7)
    tokoh.selang([Vector(((w+.02)*Co(a), .02, max(0, S(a))*(h+.02))) for a in np.linspace(0, pi, 33)], [.024]*33, hit, P.kpl)
    for sg in (-1, 1): lib.ball(.105, (sg*(w+.015), .02, -.01), hit, P.kpl, 4, (.50, 1, 1.15)); lib.ball(.06, (sg*(w+.055), .02, -.01), abu, P.kpl, 3, (.35, 1, 1.1))
    y0 = float(V[(np.abs(V[:, 0]) < .1) & (np.abs(V[:, 2]+.18) < .06)][:, 1].min()); tokoh.selang([Vector((-(w+.03), -.03, -.06)), Vector((-w*.92, y0*.62, -.20)), Vector((-w*.52, y0*1.02, -.25))], [.010]*3, hit, P.kpl); lib.ball(.026, (-w*.50, y0*1.03, -.25), hit, P.kpl, 3)
def pilot(t):
    ADEGAN['P'].kpl.rotation_euler = [math.radians(v) for v in (-2+1.2*S(1.3*t), 1.0*S(.9*t), 3*S(.8*t))]
def kamera_lebar(t, dur, dari=(-.55, -23.9, 2.9), maju=.55):
    """kamera tenang, hanya mendekat sangat pelan; geser lensa supaya garis gedung tetap tegak dan langit luas"""
    c = ADEGAN['kam']; c.location = (dari[0], dari[1]+maju*hal(t/dur), dari[2]); c.rotation_euler = (pi/2, 0, 0); c.data.shift_y = .150; c.data.lens = 33; bpy.context.scene.camera = c

def bangun_mendarat():
    buka_set('siang'); H = Helikopter(pilot=False); siap_pilot(H); U = Umbul(); kam = kamera((0, -20, 3), (0, 0, 3), 33); ADEGAN['kam'] = kam
    M = PG.Muhajir(); W = PG.Wisnu(ORANG[0], 78, 1.5); B = PG.Mukti(ORANG[1], 58, 1.5); H.duduk(M, 'bos_ka'); cahaya_lunak((-2, -12.8, 2.4), (2.5, -19, 4.5), 420, '#FFE9CC')
    def g(t, f):
        u = hal((t+.9)/3.9); z = 7.6*(1-u); g_ = min(1, z/2.0)                                # menyentuh tanah pada detik 3
        H.letak((HELI[0]+.10*S(1.9*t)*g_, HELI[1]+.08*S(1.4*t+1)*g_, z), ARAH+3*(1-u), 3.2*S(pi*u)*g_, 1.0*S(1.6*t)*g_); H.baling(0, .5, sudut=f*29); H.pintu(0, 'kanan'); H.lampu(t, 1, 0, 2.4)
        pilot(t); PG.duduk(M, t, 1, kepala_rot=(3, 0, -48+4*S(.8*t)), senyum=.35+.4*seg(t, .8, 1.6)); U.gerak(t, .35+.65*u*(1-.5*seg(t, 3.1, .9)))
        q = 1-u; PG.idle(W, t, .3, kepala_rot=(-4-9*q, 0, -12+7*q), senyum=.25+.55*seg(t, 1.2, 1.8)); PG.idle(B, t, 1.9, kepala_rot=(-3-9*q, 0, -4+8*q), **PG.mukti.EKSPRESI['senyum'], **{k: v for k, v in PG.mukti.POSE['lipat'].items()}); kamera_lebar(t, 4)
    return g
def bangun_senja():
    buka_set('sore')
    for o in bpy.context.scene.objects:                                            # matahari senja sedikit lebih netral: badan putih tetap putih, langit tetap hangat
        if o.type == 'LIGHT' and o.data.type == 'SUN': o.data.color = [c+(1-c)*.45 for c in o.data.color]
    H = Helikopter(pilot=False); siap_pilot(H); U = Umbul(); kam = kamera((0, -20, 3), (0, 0, 3), 33); ADEGAN['kam'] = kam; dekat = kamera((0, -9, 3), (0, 0, 3), 50)
    W = PG.Wisnu(); M = PG.Muhajir(ORANG[0], 72, 1.5); B = PG.Mukti(ORANG[1], 50, 1.5); H.duduk(W, 'bos_ka'); cahaya_lunak((-2, -12.8, 2.4), (3.0, -19, 4.2), 560, '#FFE2C8')
    H.letak((*HELI, 0), ARAH); p0 = H.dunia((-.42, -.8, 1.50)); arah = (H.dunia((-.42, -1.8, 1.50))-p0).normalized(); sisi = Vector((-arah.y, arah.x, 0)); kc = p0+arah*6.0+sisi*1.0+Vector((0, 0, -.05)); cahaya_lunak(p0, p0+arah*5+sisi*3.2+Vector((0, 0, 1.2)), 330, '#FFE4CE', 2.2)
    def jendela(t, f):
        H.letak((*HELI, 0), ARAH); H.baling(0, .5, sudut=f*29); H.lampu(t, 1, 0, 1.7); e = hal(seg(t, .3, 1.3)); pilot(t); PG.duduk(W, t, 1, kepala_rot=(-1-2*e, 0, -52-9*e), senyum=.12+.58*e, haru=seg(t, .3, .9), alis=-.12*e); U.gerak(t, .5)
        dekat.location = kc-arah*.35*hal(t/2.4); dekat.rotation_euler = (p0+Vector((0, 0, .15))-dekat.location).to_track_quat('-Z', 'Y').to_euler(); dekat.data.lens = 50; bpy.context.scene.camera = dekat
    def pergi(t, f):
        s = max(0, t-2.0); u = hal(s/6.4)*2; z = 7.4*u; g_ = min(1, z/1.2); H.letak((HELI[0]+.08*S(1.9*t)*g_, HELI[1]+.6*u, z), ARAH-5*u, -2.5*u, 1.0*S(1.5*t)*g_); H.baling(0, .5, sudut=f*29); H.lampu(t, 1, 0, 2.4)
        pilot(t); PG.duduk(W, t, 1, kepala_rot=(5*u, 0, -56), senyum=.7, haru=1); U.gerak(t, .6+.4*hal(s)*(1-.5*u))
        PG.lambai(M, s-.35, 'ki', None, .4, kepala_rot=(-4-9*u, 0, -8), senyum=.65, haru=.6); PG.lambai(B, s-.75, 'ka', None, 1.8, kepala_rot=(-3-9*u, 0, -2), **PG.mukti.EKSPRESI['haru']); kamera_lebar(s, 4)
    return dict(jendela=jendela, pergi=pergi)
def siap(n):
    if ADEGAN.get('n') != n: ADEGAN.clear(); g = (bangun_mendarat if n == 'mendarat' else bangun_senja)(); ADEGAN.update(n=n, g=g)
    return ADEGAN['g']
def bingkai(f, bagian=None):
    """menyiapkan satu frame; bagian 'jendela' | 'pergi' untuk frame larut"""
    if f < 700: siap('mendarat')((f-510)/FPS, f)
    else: siap('senja')[bagian or ('jendela' if f < 960 else 'pergi')]((f-900)/FPS, f)
    bpy.context.view_layer.update()
def render(f, p, sk, spp):
    w, h = round(1080*sk/2)*2, round(1920*sk/2)*2; x = 0 if f < 700 else .12
    def satu(b, q): bingkai(f, b); jepret(q, w, h, spp, x)
    if not LARUT[0] <= f <= LARUT[1]: return satu(None, p)
    L = []
    for b in ('jendela', 'pergi'):
        q = f'{p[:-4]}_{b}.png'; satu(b, q); i = bpy.data.images.load(os.path.abspath(q)); a = np.empty(w*h*4, 'f'); i.pixels.foreach_get(a); L.append(a); bpy.data.images.remove(i); os.remove(q)
    k = hal((f-LARUT[0]+1)/(LARUT[1]-LARUT[0]+2)); i = bpy.data.images.new('larut', w, h); i.pixels.foreach_set(L[0]*(1-k)+L[1]*k); i.filepath_raw = os.path.abspath(p); i.file_format = 'PNG'; i.save(); bpy.data.images.remove(i)
if __name__ == '__main__':
    import time; A = sys.argv[1:]; os.makedirs(A[0], exist_ok=True); sk = float(A[3]) if len(A) > 3 else .5; spp = int(A[4]) if len(A) > 4 else 18; langkah = int(os.environ.get('LANGKAH', 1))
    for f in range(int(A[1]), int(A[2])+1, langkah):
        p = f'{A[0]}/f{f:04d}.png'
        if os.path.exists(p) or not (510 <= f <= 629 or 900 <= f <= 1079): continue
        t0 = time.time(); render(f, p, sk, spp); print(f'f{f} {time.time()-t0:.1f} dtk', flush=True)
