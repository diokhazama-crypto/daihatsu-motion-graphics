"""Set dealer Astra Daihatsu Balikpapan (Klandasan, Jalan Jenderal Sudirman), versi Seri Sales, detail tinggi.
Bentuk gedung mengikuti model drone (dibangun dari foto dan peta asli): sayap utama 2 lantai berkaca, pita merah + logo, kanopi,
kotak glass block bersudut bulat dengan jendela berbingkai merah, blok ukiran Dayak putih, atap parkir stok unit. Semua dari kode.

    import dealer_balikpapan as DB
    DB.muka('siang')            # atau 'pagi', 'sore', 'malam' : bagian luar, isi showroom terlihat lewat kaca
    DB.showroom('siang')        # gedung yang sama, titik nol pindah ke tengah showroom, kaca depan tidak menghalangi kamera
    D = Tokoh('dio', DB.titik('dio'), 0, 1.5)              # tokoh Seri Sales memakai skala 1.5
    G = sigra(DB.titik('utama'), -38, 1.38)                # mobil Seri Sales memakai skala 1.38
    camera((0, 0, 2.85), 15.8, 0, 8, 60); DB.mutu(18)

ATURAN RUANG
- Satuan adegan = satuan Seri Sales (1 meter asli = K = 1.38). Lantai z = 0, muka gedung menghadap -Y, kamera dari -Y.
- muka(): (0,0,0) = titik berdiri tokoh di halaman. showroom(): (0,0,0) = titik berdiri tokoh di lantai showroom.
- titik(nama) memberi posisi (x, y, z) menurut set yang sedang dibuka; ke(x, y, z) mengubah meter denah menjadi satuan adegan.

TITIK PASANG (kolom kanan: arah hadap mobil yang pas, derajat, 0 = moncong ke +X)
  luar  : dio, utama (mobil di samping tokoh, -38), parkir1 (-60), parkir2 (-60), kanopi (-150), pintu, trotoar, jalan_kiri (0, lajur ke timur),
          jalan_kanan (180, lajur ke barat), gerbang (90)
  dalam : dio_dalam, podium1 .. podium5 (mobil pajangan; kosongkan dengan isi=(...)), resepsionis (berdiri di belakang meja), tamu (di depan meja resepsionis),
          meja1, meja2 (kursi sales), kursi1, kursi2 (kursi tamu), sofa
  helikopter : heli (tengah helipad halaman; bebas rintangan: jari-jari baling-baling sampai 6 m denah = 8.2 satuan), heli_atap (jari-jari sampai 7.5 m = 10 satuan),
          barisan1 .. barisan5 (anak buah melambai di depan kanopi, menghadap kiri)
PILIHAN
  heli='halaman' | 'atap' : gambar lingkaran H tempat mendarat; 'atap' mengosongkan dua baris stok unit terdepan
  mobil=False      : tanpa mobil parkir di halaman (podium dan atap tetap terisi)
  isi=(1, 2, ...)  : podium yang diisi mobil pajangan
  atap=False       : tanpa stok unit di atap (hemat memori bila atap tidak terlihat)
  kota=False       : tanpa bangunan sekitar
  seberang=True    : ruko seberang jalan terlihat kamera (bawaan: hanya tampak di pantulan kaca)
Tokoh atau mobil tambahan memakai modul masing-masing; set ini diam, jadi cukup dibangun sekali per adegan.
Grading: warna dasar diatur di mutu(); sentuhan akhir memakai saringan ffmpeg GRADE[suas] (python dealer_balikpapan.py memakainya otomatis).

Waktu render per frame (4 inti CPU, 540x960, 18 sampel, termasuk Dio): luar siang 10-12 dtk, luar malam 12-13 dtk, dalam showroom 19-23 dtk; membangun set 5 dtk sekali per adegan.
Gambar contoh: python dealer_balikpapan.py <folder> <pagi,siang,malam,drone,dalam,dio,heliatap> [lebar] [sampel]
"""
import sys, os, re, json, math, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from lib import *
from mathutils import Matrix
ASET = os.path.join(HERE, 'dealer_aset'); SIMPAN = os.path.join(HERE, '..', 'out', 'cache_dealer')
K = 1.38; S, Co, pi = math.sin, math.cos, math.pi
MERAH = '#D3122E'
NOL = dict(muka=(-4.0, 15.6, .19), showroom=(.3, 29.2, .92))          # titik nol tiap set, dalam meter denah
SET = dict(nol=NOL['muka'], suas='siang', akar=None, grup={})
N_ = dict(pagi=.12, siang=0., sore=.55, malam=1.)                                # seberapa menyala lampu
X0, X1, Y0, Y1 = -20, 15, 23, 63; YB = Y0+13.95                        # sayap utama; YB = dinding belakang showroom
BX0, BX1, BY0, BY1 = 15, 32, 13, 33                                    # kotak glass block
DX0, DX1, DY0, DY1 = -33, -20.6, 11.5, 24                              # blok Dayak
Z1, Z2 = .92, 8.56                                                     # lantai 1 dan 2
PODIUM = {1: (-7.0, Y0+3.3, 2.75, 'rocky', '#EDB81C'), 2: (5.6, Y0+9.0, -2.45, 'ayla', '#D01020'), 3: (-9.6, Y0+9.3, -.60, 'sigra', '#EEF1F4'), 4: (11.5, Y0+4.0, -2.2, 'granmax', '#1B1D21'), 5: (-16.4, Y0+4.6, -.9, 'sigra', '#9AA0A8')}
HELI = dict(halaman=(-4.6, 15.6, 4.4, .194), atap=(-2.4, 32.0, 6.2, 18.225))                # x, y, jari-jari lingkaran, tinggi
TITIK = dict(dio=(-4, 15.6, .19), utama=(-2.2, 18.3, .19), parkir1=(-17.6, 18.6, .19), parkir2=(-13.9, 18.6, .19), kanopi=(7.2, 16.4, .19), pintu=(7.4, 24.2, .92), trotoar=(-4, 9.0, .18),
             jalan_kiri=(0, 2.0, 0), jalan_kanan=(0, -3.6, 0), heli=(*HELI['halaman'][:2], .20), heli_atap=(*HELI['atap'][:2], 18.24), **{f'barisan{i+1}': (3.2+i*1.75, 12.3+(i % 2)*1.0, .19) for i in range(5)}, gerbang=(2.5, 11.5, .19), dio_dalam=(.3, 29.2, .92), resepsionis=(-1.2, YB-1.35, .92), tamu=(-1.2, YB-3.6, .92),
             meja1=(-17.7, YB-2.4, .92), kursi1=(-15.8, YB-2.4, .92), meja2=(-13.4, YB-2.4, .92), kursi2=(-11.5, YB-2.4, .92), sofa=(12.6, YB-3.2, .92), **{f'podium{i}': (*v[:2], .97) for i, v in PODIUM.items()})
def ke(x, y, z=.19): o = SET['nol']; return Vector(((x-o[0])*K, (y-o[1])*K, (z-o[2])*K))
def titik(nama): return ke(*TITIK[nama])

# ================================================================ bahan
_b = {}
class B_:
    """perangkai node kecil"""
    def __init__(s, nama): s.m = bpy.data.materials.new('DB_'+nama); s.m.use_nodes = True; s.t = s.m.node_tree; s.t.nodes.clear()
    def n(s, j, **kw):
        x = s.t.nodes.new('ShaderNode'+j); [setattr(x, k, v) for k, v in kw.items()]; return x
    def isi(s, sok, v): (setattr(sok, 'default_value', (*v, 1) if isinstance(v, tuple) and len(v) == 3 and sok.type == 'RGBA' else v) if isinstance(v, (int, float, tuple)) else s.t.links.new(v, sok))
    def f(s, op, *a):
        x = s.n('Math', operation=op); [s.isi(x.inputs[i], v) for i, v in enumerate(a)]; return x.outputs[0]
    def campur(s, f, a, b, mode='MIX'):
        x = s.n('Mix', data_type='RGBA', blend_type=mode); [s.isi(x.inputs[i], v) for i, v in ((0, f), (6, a), (7, b))]; return x.outputs[2]
    def pos(s): return s.n('TexCoord').outputs['Object']
    def bising(s, skala, det=3, a=.35, b=.65, ulur=None, v0=0., v1=1.):
        v = s.pos()
        if ulur: q = s.n('Mapping'); q.inputs['Scale'].default_value = ulur; s.t.links.new(v, q.inputs[0]); v = q.outputs[0]
        x = s.n('TexNoise'); x.inputs['Scale'].default_value = skala; x.inputs['Detail'].default_value = det; s.t.links.new(v, x.inputs['Vector'])
        return s.peta(x.outputs[0], a, b, v0, v1)
    def peta(s, x, a, b, v0=0., v1=1.):
        r = s.n('MapRange'); s.isi(r.inputs[0], x); [s.isi(r.inputs[i+1], v) for i, v in enumerate((a, b, v0, v1))]; return r.outputs[0]
    def ubin(s, uk, nat, geser=(0, 0)):
        """(1 di nat, acak per ubin) pada bidang datar"""
        p = s.n('SeparateXYZ'); s.t.links.new(s.pos(), p.inputs[0]); T = []; I = []
        for i in (0, 1):
            u = s.f('DIVIDE', s.f('ADD', p.outputs[i], 400+geser[i]), uk); I.append(s.f('FLOOR', u)); T.append(s.f('PINGPONG', u, .5))
        d = s.f('MULTIPLY', s.f('MINIMUM', *T), uk); c = s.n('CombineXYZ'); [s.t.links.new(I[i], c.inputs[i]) for i in (0, 1)]; w = s.n('TexWhiteNoise'); s.t.links.new(c.outputs[0], w.inputs[0])
        return s.f('LESS_THAN', d, nat/2), w.outputs[0]
    def bsdf(s, warna, kasar=.5, logam=0., pernis=0., spek=.5, nyala=0., wn=None, tinggi=None, kuat=.2, jarak=.02):
        b = s.n('BsdfPrincipled'); I = b.inputs; s.isi(I['Base Color'], warna); s.isi(I['Roughness'], kasar); s.isi(I['Metallic'], logam); s.isi(I['Coat Weight'], pernis); I['Coat Roughness'].default_value = .03; I['Specular IOR Level'].default_value = spek
        if not isinstance(nyala, (int, float)) or nyala: s.isi(I['Emission Color'], wn or warna); s.isi(I['Emission Strength'], nyala)
        if tinggi is not None: q = s.n('Bump'); q.inputs['Strength'].default_value = kuat; q.inputs['Distance'].default_value = jarak; s.t.links.new(tinggi, q.inputs['Height']); s.t.links.new(q.outputs[0], I['Normal'])
        return b.outputs[0]
    def selesai(s, sh): o = s.n('OutputMaterial'); s.t.links.new(sh, o.inputs[0]); s.m.cycles.emission_sampling = 'NONE'; return s.m
    def vc(s): return s.n('VertexColor', layer_name='Col').outputs[0]
    def gambar(s, nama):
        i = bpy.data.images.load(f'{ASET}/{nama}.png', check_existing=True); t = s.n('TexImage', image=i); s.t.links.new(s.n('UVMap').outputs[0], t.inputs[0]); return t.outputs[0]

def bahan(n):
    """bahan menurut nama; kekuatan cahaya mengikuti suasana set"""
    if n in _b: return _b[n]
    g = N_[SET['suas']]; s = B_(n); L = lin; W = lambda a, b: a+(b-a)*g
    polos = {   # warna, kasar, logam, pernis
        'putih': ('#F1F2F3', .32, 0, .25), 'fasia': ('#EFF1F2', .30, 0, .35), 'plinth': ('#3D4248', .34, 0, .3), 'gelap': ('#15181C', .45, 0, 0), 'hitam': ('#0B0C0E', .42, 0, .2), 'celah': ('#2E3237', .8, 0, 0),
        'kusen': ('#A9AFB6', .26, .85, 0), 'baja': ('#C9CED4', .18, 1, 0), 'dinding': ('#ECEAE6', .7, 0, 0), 'plafon_gelap': ('#33363B', .7, 0, 0), 'sofa': ('#3A3F48', .8, 0, 0), 'sofam': ('#B5122A', .7, 0, 0),
        'pot': ('#E9E8E4', .4, 0, .2), 'tanah': ('#3B2A1E', .95, 0, 0), 'karet': ('#111215', .8, 0, 0), 'ac': ('#D9DBDA', .5, 0, 0), 'galvanis': ('#9AA1A8', .42, .75, 0), 'tangki': ('#E07A1C', .45, 0, .2), 'kayu_meja': ('#8A5A34', .4, 0, .3), 'batang': ('#6B4B33', .9, 0, 0),
        'kerb_h': ('#16181B', .7, 0, 0), 'kerb_p': ('#EDEDEB', .7, 0, 0), 'cat': ('#F4F3EE', .55, 0, 0), 'kuning': ('#E5A91C', .7, 0, 0), 'biru': ('#1C5FB8', .4, 0, .3), 'atap_putih': ('#D9DCDE', .55, 0, 0), 'garis_atap': ('#F6F6F3', .6, 0, 0), 'kawat': ('#3A3E44', .5, .4, 0)}
    if n in polos: c, r, m, k = polos[n]; sh = s.bsdf(L(c), r, m, k)
    elif n in ('warna', 'daun', 'cat_mobil'):
        c = s.vc(); sh = s.bsdf(c, .72 if n == 'warna' else .5)
        if n == 'daun': t = s.n('BsdfTranslucent'); s.isi(t.inputs[0], s.campur(1., c, (1.5, 1.7, .7), 'MULTIPLY')); x = s.n('MixShader'); x.inputs[0].default_value = .30; s.t.links.new(sh, x.inputs[1]); s.t.links.new(t.outputs[0], x.inputs[2]); sh = x.outputs[0]
    elif n == 'plafon': sh = s.bsdf(L('#ECEBE8'), .8, nyala=W(.16, .13), wn=(1, .95, .88))
    elif n == 'merah': sh = s.bsdf(L(MERAH), .28, 0, .5, nyala=W(0, .42))
    elif n == 'merah_neon': sh = s.bsdf(L('#E8142F'), .3, 0, .4, nyala=W(.05, 1.5))
    elif n == 'huruf': sh = s.bsdf(L('#FAFBFC'), .35, nyala=W(.10, 1.25), wn=(1, .97, .92))
    elif n == 'huruf_m': sh = s.bsdf(L(MERAH), .35, nyala=W(.02, .75))
    elif n == 'led': sh = s.bsdf(L('#FFFFFF'), .4, nyala=W(1.0, 3.2), wn=(1, .86, .66))
    elif n == 'lampu': sh = s.bsdf(L('#FFFFFF'), .4, nyala=W(2.2, 3.6), wn=(1, .92, .80))
    elif n == 'lampu_jalan': sh = s.bsdf(L('#F3F3EE'), .4, nyala=W(0, 7), wn=(1, .80, .52))
    elif n == 'jendela_nyala': sh = s.bsdf(L('#22303A'), .08, 0, .4, .8, nyala=W(.02, 1.1), wn=(1, .72, .38))
    elif n == 'jendela_besar': z = s.n('SeparateXYZ'); s.t.links.new(s.pos(), z.inputs[0]); sh = s.bsdf(L('#1E2B35'), .08, 0, .4, .8, nyala=s.peta(z.outputs[2], 3.4, 11.2, W(0, .16), W(.03, .80)), wn=(1, .60, .27))
    elif n == 'jendela': sh = s.bsdf(L('#1C2A34'), .05, 0, .5, .9)
    elif n == 'halaman':      # ubin putih bersih 1,2 m
        q, w = s.ubin(1.2, .014); c = s.campur(s.f('MULTIPLY', w, .5), L('#F0EEEA'), L('#E2E0DC')); c = s.campur(q, c, L('#8D949B')); sh = s.bsdf(c, s.f('ADD', .16, s.f('MULTIPLY', w, .07)), 0, 0, .6, tinggi=s.f('MULTIPLY', q, -1), kuat=.25, jarak=.01)
    elif n == 'lantai':       # ubin krem polos mengilap, tanpa urat
        q, w = s.ubin(1.0, .008, (.3, .2)); c = s.campur(s.f('MULTIPLY', w, .35), L('#E3DBCE'), L('#D9CFC0')); c = s.campur(q, c, L('#94897A')); sh = s.bsdf(c, .055, 0, 0, .75)
    elif n == 'paving':       # conblock trotoar
        q = s.n('TexBrick'); q.inputs['Scale'].default_value = 1; q.inputs['Mortar Size'].default_value = .012; q.inputs['Brick Width'].default_value = .42; q.inputs['Row Height'].default_value = .21; q.inputs['Color1'].default_value = (*L('#A9A6A2'), 1); q.inputs['Color2'].default_value = (*L('#8B8783'), 1); q.inputs['Mortar'].default_value = (*L('#55524F'), 1); s.t.links.new(s.pos(), q.inputs['Vector'])
        sh = s.bsdf(s.campur(s.bising(.6, 4, v1=.35), q.outputs[0], L('#7A7470')), .8, tinggi=q.outputs[1], kuat=-.5, jarak=.015)
    elif n == 'aspal':
        b = s.bising(34, 2, .3, .7); c = s.campur(s.bising(1, 2, ulur=(.05, .9, 1)), L('#5A5C60'), L('#696B6E')); c = s.campur(s.f('MULTIPLY', b, .35), c, L('#8C8D8F')); c = s.campur(s.bising(.10, 4, .52, .66, v1=.5), c, L('#4A4C50')); sh = s.bsdf(c, s.bising(.16, 3, .4, .62, v0=W(.62, .34), v1=W(.36, .16)), tinggi=b, kuat=W(.35, .12), jarak=.012)
    elif n == 'rumput': b = s.bising(24, 4); c = s.campur(b, L('#2F6A1E'), L('#7DB53C')); c = s.campur(s.bising(.8, 3, v1=.45), c, L('#4C8A2A')); sh = s.bsdf(c, .9, tinggi=b, kuat=.9, jarak=.05)
    elif n == 'bukit': c = s.campur(s.bising(.25, 6), L('#2C5A22'), L('#76A03E')); c = s.campur(s.bising(.05, 4, .55, .68, v1=.7), c, L('#A88B5C')); sh = s.bsdf(c, .95)
    elif n == 'beton': c = s.campur(s.bising(.7, 5, v1=.6), L('#B9B7B2'), L('#97958F')); c = s.campur(s.bising(1, 4, .5, .75, (1.4, 1.4, .1), v1=.5), c, L('#77746E')); sh = s.bsdf(c, .85)
    elif n == 'laut': sh = s.bsdf(L('#1C7F9E'), .12, tinggi=s.bising(.35, 5), kuat=.5, jarak=.4)
    elif n == 'genteng': b = s.n('TexWave', bands_direction='DIAGONAL'); b.inputs['Scale'].default_value = 1.1; s.t.links.new(s.pos(), b.inputs[0]); c = s.campur(s.bising(2.2, 4, v1=.4), s.vc(), L('#5A3A2C')); sh = s.bsdf(c, .7, tinggi=b.outputs[1], kuat=.6, jarak=.08)
    elif n == 'kayu':         # kisi kayu dinding belakang
        c = s.campur(s.bising(3, 5, .35, .65, (2.5, 2.5, .22)), L('#A8713F'), L('#7C4D28')); c = s.campur(.6, c, s.vc(), 'MULTIPLY'); sh = s.bsdf(c, .42, 0, .15)
    elif n == 'gblock':       # balok kaca: tiap balok berbeda terang (warna sudut), malam menyala hangat
        v = s.n('VertexColor', layer_name='Col'); c = v.outputs[0]; w = s.campur(s.bising(3.5, 2), (.92, .96, .95), (.70, .79, .78)); w = s.campur(1., w, c, 'MULTIPLY'); al = s.f('MULTIPLY', v.outputs[1], s.f('ADD', .65, s.f('MULTIPLY', s.bising(.16, 2), .5)))
        sh = s.bsdf(w, .10, 0, .6, .8, nyala=s.f('MULTIPLY', al, W(.03, 1.2)), wn=s.campur(s.f('MULTIPLY', v.outputs[1], .85), (1, .42, .10), (1, .72, .36)))
    elif n == 'gsiar': sh = s.bsdf(L('#C9CDCF'), .6, nyala=W(0, .10), wn=(1, .7, .4))
    elif n == 'dayak': sh = s.bsdf(L('#F6F5F1'), .38, 0, .2, nyala=W(0, .32), wn=(1, .85, .66))
    elif n == 'dayak_latar':  # ruang di balik ukiran: gelap saat siang, disorot hangat dari bawah saat malam
        z = s.n('SeparateXYZ'); s.t.links.new(s.pos(), z.inputs[0]); sh = s.bsdf(L('#3A3F45'), .6, nyala=s.f('MULTIPLY', s.peta(z.outputs[2], 3.2, 17.5, 1., .25), W(0, .50)), wn=(1, .50, .16))
    elif n in ('spanduk', 'layar'): c = s.gambar(n); sh = s.bsdf(c, .6, nyala=(W(0, .10) if n == 'spanduk' else W(.55, 1.0)))
    elif n in ('kaca', 'kaca_pagar'):    # kaca jernih: pantulan menurut sudut, bayangan tembus
        gl = s.n('BsdfGlossy'); gl.inputs[0].default_value = (.96, .98, 1, 1); gl.inputs[1].default_value = .015; tr = s.n('BsdfTransparent'); tr.inputs[0].default_value = (.86, .93, .94, 1)
        fr = s.n('LayerWeight'); fr.inputs[0].default_value = .30; lp = s.n('LightPath'); ge = s.n('NewGeometry'); f = s.f('ADD', s.f('MULTIPLY', fr.outputs[0], .75), W(.055, .03)); f = s.f('MULTIPLY', f, s.f('SUBTRACT', 1., lp.outputs['Is Shadow Ray'])); f = s.f('MULTIPLY', f, s.f('SUBTRACT', 1., s.f('MULTIPLY', ge.outputs['Backfacing'], .8)))
        x = s.n('MixShader'); s.t.links.new(f, x.inputs[0]); s.t.links.new(tr.outputs[0], x.inputs[1]); s.t.links.new(gl.outputs[0], x.inputs[2]); sh = x.outputs[0]
    elif n in ('sapu', 'sapu_dalam'):    # berkas lampu sorot di dinding (UV: v = 1 di dekat lampu)
        uv = s.n('SeparateXYZ'); s.t.links.new(s.n('UVMap').outputs[0], uv.inputs[0]); v = uv.outputs[1]; u = s.f('ABSOLUTE', s.f('SUBTRACT', s.f('MULTIPLY', uv.outputs[0], 2.), 1.)); d = s.f('SUBTRACT', 1., v); le = s.f('ADD', .30, s.f('MULTIPLY', s.f('POWER', d, .7), .70)); q = s.f('DIVIDE', u, le)
        a = s.f('POWER', s.f('MAXIMUM', s.f('SUBTRACT', 1., s.f('MULTIPLY', q, q)), 0.), 1.8); a = s.f('MULTIPLY', a, s.f('POWER', s.f('MAXIMUM', v, 0.), 1.5)); e = s.n('Emission'); e.inputs[0].default_value = (1, .66, .34, 1); s.isi(e.inputs[1], s.f('MULTIPLY', a, W(0, 1.1) if n == 'sapu' else W(.45, .8))); ad = s.n('AddShader'); s.t.links.new(s.n('BsdfTransparent').outputs[0], ad.inputs[0]); s.t.links.new(e.outputs[0], ad.inputs[1]); sh = ad.outputs[0]
    else: raise KeyError(n)
    _b[n] = s.selesai(sh); return _b[n]

# ================================================================ pembangun bentuk
def _pola():
    """kotak bersudut tumpul: 24 titik, 26 muka"""
    P = [(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]; id_ = {p: i for i, p in enumerate(P)}; V = [(p, a) for p in P for a in range(3)]; F = []
    for a in range(3):
        b, c = (a+1) % 3, (a+2) % 3
        for q in (-1, 1):
            f = []
            for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1)): p = [0]*3; p[a], p[b], p[c] = q, u, v; f.append(id_[tuple(p)]*3+a)
            F.append(f)
        for u in (-1, 1):
            for v in (-1, 1):
                r = [];
                for w in (-1, 1): p = [0]*3; p[a], p[b], p[c] = w, u, v; r.append(id_[tuple(p)]*3)
                F.append([r[0]+b, r[1]+b, r[1]+c, r[0]+c])
    F += [[i*3, i*3+1, i*3+2] for i in range(8)]; X = np.array([[p[k]*(1 if k == a else .8) for k in range(3)] for p, a in V], float)
    for i, f in enumerate(F):
        q = X[f]; n = np.cross(q[1]-q[0], q[2]-q[0])
        if n@q.mean(0) < 0: F[i] = f[::-1]
    return np.array([p for p, a in V], float), np.array([[0 if k == a else 1 for k in range(3)] for p, a in V], float), F
_TANDA, _DALAM, _MUKA = _pola()
class Tumpuk:
    """kumpulan muka per bahan, dijadikan satu mesh"""
    def __init__(s): s.V, s.F, s.U, s.C, s.M = [], [], [], [], []; s.n = 0
    def muka(s, m, V, F, UV=None, c=(1, 1, 1)):
        o = s.n; s.V.extend(map(tuple, V)); s.n += len(V)
        for i, f in enumerate(F): s.F.append([o+k for k in f]); s.U.extend(UV[i] if UV else [(0, 0)]*len(f)); w = c[i] if isinstance(c, list) else c; s.C.extend([w if len(w) == 4 else (*w, 1)]*len(f)); s.M.append(m)
    def bidang(s, m, a, b, c, d, uv=((0, 0), (1, 0), (1, 1), (0, 1)), w=(1, 1, 1)): s.muka(m, [a, b, c, d], [(0, 1, 2, 3)], [list(uv)], w)
    def lantai(s, m, x0, x1, y0, y1, z): s.bidang(m, (x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z))
    def tegak(s, m, x0, x1, y, z0, z1, uv=(0, 0, 1, 1)): s.bidang(m, (x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1), ((uv[0], uv[1]), (uv[2], uv[1]), (uv[2], uv[3]), (uv[0], uv[3])))
    def kotak(s, m, x0, x1, y0, y1, z0, z1, t=.018, c=(1, 1, 1), a=0, p=None):
        """kotak; t = tumpul sudut; a = putar (radian) terhadap p atau titik tengah"""
        d = np.array([x1-x0, y1-y0, z1-z0])/2; q = np.array([x1+x0, y1+y0, z1+z0])/2; t = min(t, d.min()*.45); V = _TANDA*(d-_DALAM*t)+q
        if a: p = p or (q[0], q[1]); u, v = V[:, 0]-p[0], V[:, 1]-p[1]; V = np.stack([p[0]+u*Co(a)-v*S(a), p[1]+u*S(a)+v*Co(a), V[:, 2]], 1)
        s.muka(m, V.tolist(), _MUKA, None, c)
    def pipa(s, m, a, b, r, r2=None, n=12, c=(1, 1, 1)):
        a, b = Vector(a), Vector(b); d = (b-a).normalized(); u = d.orthogonal().normalized(); w = d.cross(u); r2 = r if r2 is None else r2
        s.muka(m, [q+(u*Co(2*pi*i/n)+w*S(2*pi*i/n))*k for q, k in ((a, r), (b, r2)) for i in range(n)], [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]+[tuple(range(n-1, -1, -1)), tuple(range(n, 2*n))], None, c)
    def cincin(s, m, x, y, z, r, w=.07, h=.09, n=48):
        Q = [(x+q*Co(2*pi*k/n), y+q*S(2*pi*k/n), zz) for zz, q in ((z, r-w), (z, r), (z+h, r), (z+h, r-w)) for k in range(n)]; s.muka(m, Q, [(a*n+k, a*n+(k+1) % n, ((a+1) % 4)*n+(k+1) % n, ((a+1) % 4)*n+k) for a in range(4) for k in range(n)])
    def jadi(s, nama, induk=None, tampak=True):
        if not s.F: return
        me = bpy.data.meshes.new(nama); me.from_pydata(s.V, [], s.F); me.uv_layers.new(name='UVMap').data.foreach_set('uv', np.array(s.U, 'f').ravel()); me.color_attributes.new('Col', 'FLOAT_COLOR', 'CORNER').data.foreach_set('color', np.array(s.C, 'f').ravel())
        ms = list(dict.fromkeys(s.M)); [me.materials.append(bahan(m)) for m in ms]; ix = {m: i for i, m in enumerate(ms)}; me.polygons.foreach_set('material_index', [ix[m] for m in s.M]); me.polygons.foreach_set('use_smooth', [m == 'spanduk' and nama == 'halaman' for m in s.M]); me.update()
        if not tampak: return me
        o = bpy.data.objects.new(nama, me); bpy.context.scene.collection.objects.link(o); o.parent = induk or SET['akar']; SET['grup'].setdefault(nama.split('.')[0], []).append(o); return o
def tempat(me, loc, rot=0, skala=1, grup='isi', warna=None):
    """salinan ringan: mesh dipakai bersama"""
    o = bpy.data.objects.new(me.name, me); o.location = loc; o.rotation_euler[2] = rot; o.scale = (skala,)*3 if isinstance(skala, (int, float)) else skala; o.parent = SET['akar']; bpy.context.scene.collection.objects.link(o); SET['grup'].setdefault(grup, []).append(o)
    if warna: o.color = (*lin(warna), 1)
    return o

# ================================================================ logo & ukiran (kurva -> bentuk 3D)
def _jalur(d, n=8):
    """jalur SVG -> daftar kontur titik"""
    K_ = []; P = []; x = y = 0; c2 = None
    for c, a in re.findall(r'([A-Za-z])([^A-Za-z]*)', d):
        v = [float(q) for q in re.findall(r'-?\d*\.?\d+', a)]; r = c.islower(); C = c.upper()
        if C == 'M': P = []; K_.append(P); x, y = (x+v[0], y+v[1]) if r else v[:2]; P.append((x, y)); v = v[2:]; C = 'L'
        if C == 'Z': x, y = P[0]
        elif C == 'H': x = x+v[0] if r else v[0]; P.append((x, y))
        elif C == 'V': y = y+v[0] if r else v[0]; P.append((x, y))
        elif C == 'L':
            for i in range(0, len(v), 2): x, y = (x+v[i], y+v[i+1]) if r else (v[i], v[i+1]); P.append((x, y))
        elif C == 'C':
            for i in range(0, len(v), 6):
                o = (x, y) if r else (0, 0); q = [(x, y)]+[(o[0]+v[i+k], o[1]+v[i+k+1]) for k in (0, 2, 4)]
                for j in range(1, n+1): t = j/n; w = ((1-t)**3, 3*t*(1-t)**2, 3*t*t*(1-t), t**3); P.append(tuple(sum(a_*b_[e] for a_, b_ in zip(w, q)) for e in (0, 1)))
                x, y = q[3]
    return K_
def _isi(nama, kontur, m, tebal, ujung=0):
    """bidang berlubang dari kontur, diberi tebal; menghadap -Y"""
    cu = bpy.data.curves.new(nama, 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'; cu.extrude = tebal/2; cu.bevel_depth = ujung; cu.bevel_resolution = 0
    for P in kontur:
        P = [p for i, p in enumerate(P) if math.dist(p, P[i-1]) > 1e-4]; sp = cu.splines.new('POLY'); sp.points.add(len(P)-1); sp.use_cyclic_u = True; [setattr(q, 'co', (*p, 0, 1)) for q, p in zip(sp.points, P)]
    o = bpy.data.objects.new(nama, cu); bpy.context.scene.collection.objects.link(o); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); me.name = nama
    me.transform(Matrix.Rotation(pi/2, 4, 'X')); me.materials.clear(); me.materials.append(bahan(m)); return me
def logo_mesh():
    """dua mesh: kotak putih + tulisan DAIHATSU, dan lambang D merah; tinggi kotak = 1, titik nol = kiri tengah"""
    t = open(f'{ASET}/logo.svg').read(); J = re.findall(r'<path class="(\w+)" d="([^"]+)"', t); u = lambda P: [((x-4.3)/70, (39.4-y)/70) for x, y in P]
    H = _isi('huruf', [u(P) for c, d in J if c == 'st0' for P in _jalur(d)], 'huruf', .06, .004); K_ = _isi('kotak_logo', [u([(4.3, 74.4), (123.3, 74.4), (123.3, 4.4), (4.3, 4.4)])], 'huruf', .03, .004); D = _isi('lambang', [u(P) for c, d in J if c == 'st1' for P in _jalur(d)], 'huruf_m', .05, .003); return H, K_, D
def tanda(x, y, z, h, grup='muka', rot=0):
    """papan nama, mulai kiri; h = tinggi kotak logo"""
    if 'logo' not in SET: SET['logo'] = logo_mesh()
    for me, d in zip(SET['logo'], (0, 0, -.03)): tempat(me, (x-d*h*S(rot), y+d*h*Co(rot), z), rot, h, grup)

# ================================================================ mobil ringan (satu mesh per tipe, dipakai berulang)
_CAT = '#A1B2C3'
def unit(nama, batas=90000):
    """mesh gabungan dari mobil_<nama>.py, warna cat ikut warna objek; disimpan di out/cache_dealer"""
    f = f'{SIMPAN}/{nama}_{batas}.blend'; k = 'unit_'+nama
    if k in SET: return SET[k]
    if not os.path.exists(f):
        import subprocess; subprocess.run([sys.executable, os.path.abspath(__file__), '_unit', nama, str(batas)], check=True, stdout=subprocess.DEVNULL)
    with bpy.data.libraries.load(f) as (a, b): b.meshes = [n for n in a.meshes if n.startswith('unit_')]
    SET[k] = b.meshes[0]
    for m in SET[k].materials: m.cycles.emission_sampling = 'NONE'
    return SET[k]
def _buat_unit(nama, batas):
    reset(); G = getattr(__import__('mobil_'+nama), nama)((0, 0, 0), 0, 1, color=_CAT); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); O = []
    for o in list(bpy.data.objects):
        if o.type not in ('MESH', 'CURVE', 'FONT', 'SURFACE') or o.hide_render: continue
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg)
        if not len(me.polygons): continue
        me.transform(o.matrix_world); o.matrix_world.determinant() < 0 and me.flip_normals(); n = len(me.polygons)*2; q = bpy.data.objects.new('p', me); bpy.context.scene.collection.objects.link(q); O.append(q)
    total = sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in O); bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in O]; bpy.context.view_layer.objects.active = O[0]; bpy.ops.object.join(); a = bpy.context.view_layer.objects.active
    if total > batas: d = a.modifiers.new('d', 'DECIMATE'); d.ratio = batas/total; bpy.ops.object.modifier_apply(modifier='d')
    C = lin(_CAT)
    for m in a.data.materials:
        if not m or not m.node_tree: continue
        for nd in list(m.node_tree.nodes):
            for i in nd.inputs:
                if i.type == 'RGBA' and not i.is_linked and all(abs(i.default_value[j]-C[j]) < .004 for j in range(3)): m.node_tree.links.new(m.node_tree.nodes.new('ShaderNodeObjectInfo').outputs['Color'], i)
    a.data.name = 'unit_'+nama; os.makedirs(SIMPAN, exist_ok=True); bpy.data.libraries.write(f'{SIMPAN}/{nama}_{batas}.blend', {a.data})
def pajang(nama, warna, x, y, z, a, grup='mobil', batas=90000): return tempat(unit(nama, batas), (x, y, z), a, 1, grup, warna)

# ================================================================ tanaman
def pohon_mesh(seed, h, r, n=2600, uk=.17, bak=True):
    R = np.random.default_rng(seed); T = Tumpuk(); T.pipa('batang', (0, 0, 0), (.08, 0, h*.62), .16, .10, 9); cl = [(R.normal(0, r*.42), R.normal(0, r*.42), h*.74+R.normal(0, h*.08), r*R.uniform(.42, .66)) for _ in range(9)]
    for c in cl: T.pipa('batang', (.05, 0, h*.45), c[:3], .07, .03, 6)
    _daun(T, R, cl, n, uk*r/1.9, .74); return T.jadi(f'pohon{seed}', tampak=False)
def _daun(T, R, cl, n, uk, gepeng):
    V, F, C = [], [], []
    for i in range(n):
        c = cl[i % len(cl)]; d = R.normal(size=3); d /= np.linalg.norm(d); d[2] = abs(d[2]) if R.random() < .75 else d[2]*.5; p = np.array(c[:3])+d*c[3]*R.uniform(.72, 1.05)*np.array([1, 1, gepeng]); q = d+R.normal(0, .45, 3); q /= np.linalg.norm(q); t = np.cross(q, [.3, .2, 1]); t /= np.linalg.norm(t); w = np.cross(q, t); s = uk*R.uniform(.7, 1.3)
        k = len(V); V += [p-t*s, p-w*s*.45+q*s*.12, p+t*s, p+w*s*.45+q*s*.12]; F.append((k, k+1, k+2, k+3)); g = R.uniform(.75, 1.2)*(.55+.45*(d[2]*.5+.5)); C.append(tuple(np.array([(.10, .30, .035), (.16, .38, .05), (.24, .46, .07)][R.integers(3)])*g))
    T.muka('daun', [tuple(v) for v in V], F, None, C)
def semak_mesh(seed): R = np.random.default_rng(seed); T = Tumpuk(); _daun(T, R, [(R.normal(0, .22), R.normal(0, .16), .30, R.uniform(.28, .40)) for _ in range(5)], 520, .085, .85); return T.jadi(f'semak{seed}', tampak=False)
def tanaman_mesh(seed, pot=True):
    """tanaman hias berdaun lebar di pot"""
    R = random.Random(seed); T = Tumpuk()
    if pot: T.pipa('pot', (0, 0, 0), (0, 0, .46), .19, .27, 24); T.cincin('pot', 0, 0, .44, .285, .05, .05, 24); T.pipa('tanah', (0, 0, .44), (0, 0, .455), .24, .24, 20)
    for k in range(20):
        a = k*2.4; r = R.uniform(.25, .62); h = R.uniform(.75, 1.45); sd = (-S(a), Co(a)); P = [(r*u**1.5, .44+h*math.sin(u*1.9)/.95) for u in (0, .25, .5, .75, 1)]; w = [.02, .085, .11, .08, .0]; V = []
        for (q, z), b in zip(P, w): V += [(q*Co(a)-sd[0]*b, q*S(a)-sd[1]*b, z), (q*Co(a), q*S(a), z-.02-b*.3), (q*Co(a)+sd[0]*b, q*S(a)+sd[1]*b, z)]
        T.muka('daun', V, [f for i in range(4) for f in ((i*3, i*3+1, i*3+4, i*3+3), (i*3+1, i*3+2, i*3+5, i*3+4))], None, tuple(np.array((.10, .32, .06))*R.uniform(.7, 1.5)))
    return T.jadi(f'tanaman{seed}', tampak=False)

# ================================================================ gedung
def kaca_bingkai(T, G, x0, x1, y, z0, z1, n, tebal=(3,), palang=(), tk=.07):
    """dinding kaca: kusen aluminium berjarak, palang, karet hitam, tiang penguat putih tiap beberapa bilah"""
    T.bidang('kaca', (x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)); w = (x1-x0)/n
    for i in range(n+1):
        x = x0+w*i; b = i % 4 == 0 and 0 < i < n; G.kotak('putih' if b else 'kusen', x-(.075 if b else tk/2), x+(.075 if b else tk/2), y-(.10 if b else .06), y+(.24 if b else .16), z0, z1, .01); G.kotak('hitam', x-tk/2-.012, x+tk/2+.012, y-.012, y+.012, z0, z1, 0)
    for z, h in ((z0, .10), (z1-.08, .08), *((p, .055) for p in palang)): G.kotak('kusen', x0, x1, y-.055, y+.14, z, z+h, .01)
def gedung():
    T, G, F = Tumpuk(), Tumpuk(), Tumpuk()                               # kaca, muka gedung, badan
    # --- badan sayap utama
    F.kotak('plinth', X0, X1, Y0, Y1, 0, .90, .03); F.lantai('lantai', X0+.5, X1, Y0, Y0+14, Z1); F.lantai('lantai', X0+.5, X1, Y0+.3, Y0+14, Z2)
    F.kotak('dinding', X0+.5, X1, Y0+14, Y1-.02, .9, 14.6, 0); F.kotak('putih', X0, X0+.5, Y0, Y1, .9, 14.6, .02); F.kotak('putih', X1-.02, X1+.15, BY1, Y1, .9, 14.6, .02); F.kotak('dinding', X1-.25, X1, Y0+.3, Y0+14, .9, 14.6, 0)
    F.kotak('dinding', X0+.4, X1, Y0+.2, Y0+14, 6.32, 8.54, 0); F.lantai('plafon', X0+.5, X1, Y0+.2, Y0+14, 6.29); F.lantai('plafon', X0+.5, X1, Y0+.2, Y0+14, 14.50)
    # --- muka: sekat lantai putih, pita merah berpanel, lis
    G.kotak('putih', X0-.35, X1+.15, Y0-.92, Y0+.2, 5.86, 6.20, .03); G.kotak('celah', X0-.2, X1+.1, Y0-.70, Y0+.18, 6.18, 8.37, 0); G.kotak('putih', X0-.4, X1+.15, Y0-1.06, Y0+.2, 8.35, 8.74, .03); n = 9; w = (X1-X0+.3)/n
    for i in range(n): G.kotak('merah', X0-.25+i*w+.008, X0-.25+(i+1)*w-.008, Y0-.78, Y0-.60, 6.215, 8.335, .022)
    G.kotak('led', X0-.3, 1.4, Y0-.95, Y0-.925, 5.98, 6.03, 0); G.kotak('led', X0-.3, X1, Y0-1.09, Y0-1.065, 8.52, 8.57, 0)
    tanda(-19.2, Y0-.83, 7.28, 1.72)
    # --- kaca lantai 1 dengan dua pintu, lantai 2
    PINTU = ((-11.2, -4.9), (3.9, 11.2)); xs = [X0+.5, *PINTU[0], *PINTU[1], X1]
    for a, b in ((xs[0], xs[1]), (xs[2], xs[3]), (xs[4], xs[5])): kaca_bingkai(T, G, a, b, Y0, Z1, 5.86, max(2, round((b-a)/1.45)), palang=(3.75,))
    kaca_bingkai(T, G, X0+.5, X1, Y0, 8.74, 14.42, 24, palang=(11.9,))
    for a, b in PINTU:
        kaca_bingkai(T, G, a, b, Y0, 3.95, 5.86, 4); G.kotak('merah', a, b, Y0-.10, Y0+.20, 3.72, 3.97, .02); G.kotak('gelap', a+.9, b-.9, Y0-.13, Y0-.09, 3.79, 3.90, .01)
        for x in (a, b): G.kotak('putih', x-.09, x+.09, Y0-.10, Y0+.26, Z1, 5.86, .015)
        q = (b-a)/4                                                       # dua daun di pinggir tetap, dua daun tengah terbuka (bergeser ke balik daun tetap)
        for x, y in ((a+.05, Y0), (b-q-.05, Y0), (a+.40, Y0+.10), (b-q-.40, Y0+.10)):
            T.bidang('kaca', (x, y, Z1+.05), (x+q, y, Z1+.05), (x+q, y, 3.72), (x, y, 3.72)); G.kotak('merah', x+.07, x+q-.07, y-.006, y+.006, 2.05, 2.15, 0)
            for u in (x, x+q-.07): G.kotak('kusen', u, u+.07, y-.035, y+.035, Z1+.02, 3.72, .008)
            for z in (Z1+.02, 3.62): G.kotak('kusen', x, x+q, y-.035, y+.035, z, z+.10, .008)
        for x in (a+q+.36, b-q-.36): G.pipa('baja', (x, Y0-.02, 1.6), (x, Y0-.02, 2.7), .022)
        for i in range(4): G.kotak('halaman' if 0 else 'putih', a-.5, b+.5, Y0-1.65+i*.40, Y0+.02, .19, .365+i*.183, .015); G.kotak('gelap', a-.4, b+.4, Y0-1.64+i*.40, Y0-1.58+i*.40, .36+i*.183, .3685+i*.183, 0)
        for x in (a-.32, b+.32):
            G.pipa('baja', (x, Y0-1.5, .3), (x, Y0-1.5, 1.32), .026); G.pipa('baja', (x, Y0-.15, .85), (x, Y0-.15, 1.92), .026); G.pipa('baja', (x, Y0-1.62, 1.27), (x, Y0-.08, 1.94), .03); G.pipa('baja', (x, Y0-1.5, .85), (x, Y0-.15, 1.45), .016)
        F.kotak('gelap', a+.6, b-.6, Y0+.35, Y0+1.75, Z1, Z1+.012, 0)       # keset
    # --- fasia putih: panel aluminium bersambung
    F.kotak('celah', X0-.46, X1+.0, Y0-1.42, Y0-.05, 14.44, 19.18, 0); F.kotak('putih', X0-.42, X1+.36, Y0-.05, Y1+.36, 14.42, 18.2, .02)
    nx = 12; wx = (X1-X0+.5)/nx; ZF = (14.42, 16.0, 17.62, 19.25)
    for i in range(nx):
        for a, b in zip(ZF, ZF[1:]): x = X0-.5+i*wx; G.kotak('fasia', x+.012, x+wx-.012, Y0-1.50, Y0-1.38, a+.012, b-.012, .02)
    ny = 14; wy = (Y1-Y0+1.9)/ny
    for i in range(ny):
        for a, b in zip(ZF, ZF[1:]):
            y = Y0-1.5+i*wy; G.kotak('fasia', X0-.5, X0-.38, y+.012, y+wy-.012, a+.012, b-.012, .02)
            if y > BY1-1: G.kotak('fasia', X1+.33, X1+.45, max(y, BY1)+.012, y+wy-.012, a+.012, b-.012, .02)
    F.lantai('plafon', X0-.45, X1+.4, Y0-1.45, Y0-.02, 14.43); G.kotak('led', X0-.45, X1, Y0-1.53, Y0-1.505, 14.45, 14.50, 0)
    for i in range(14): x = X0+1.2+i*2.5; F.pipa('lampu', (x, Y0-.75, 14.40), (x, Y0-.75, 14.435), .10, .10, 16)
    F.lantai('atap_putih', X0-.4, X1+.4, Y0-1.4, Y1+.3, 18.215)
    for a in ((X0-.44, X1-.02, Y0-.30, Y0-.03), (X0-.38, X1+.4, Y1+.05, Y1+.35), (X0-.38, X0-.08, Y0-1.35, Y1), (X1+.05, X1+.35, BY1, Y1)): F.kotak('putih', *a, 18.2, 19.2, .02)
    for a in ((X0-.56, X1-.02, Y0-1.56, Y0-.02), (X0-.56, X1+.5, Y1, Y1+.45), (X0-.56, X0-.02, Y0-.015, Y1-.005), (X1, X1+.5, BY1-.2, Y1-.005)): F.kotak('baja' if 0 else 'putih', *a, 19.22, 19.32, .02)
    # sisi belakang & samping: talang, jendela jalusi, unit AC
    for y in np.arange(29, Y1, 8.5): F.pipa('galvanis', (X0-.12, y, .3), (X0-.12, y, 14.3), .09); [F.kotak('galvanis', X0-.24, X0, y-.13, y+.13, z, z+.06, .005) for z in (3, 7, 11)]
    for y in np.arange(BY1+4, Y1, 8.5): F.pipa('galvanis', (X1+.27, y, .3), (X1+.27, y, 14.3), .09)
    # --- atap: garis parkir, rumah tangga, tandon, AC, pipa, talang
    for y in (28, 36, 44, 52):
        for i in range(12): x = X0+1.2+i*2.85; F.lantai('garis_atap', x-.05, x+.05, y-2.5, y+2.6, 18.225)
        F.lantai('garis_atap', X0+1.15, X0+1.25+11*2.85, y+2.6, y+2.7, 18.225)
    F.kotak('putih', 8.2, 14.2, 56.6, 62.2, 18.2, 21.6, .03); F.kotak('fasia', 7.9, 14.5, 56.3, 62.5, 21.6, 21.9, .03); F.kotak('gelap', 9.0, 10.3, 56.52, 56.62, 18.25, 20.6, .01); F.kotak('kusen', 11.2, 13.4, 56.54, 56.62, 19.4, 20.7, .01)
    for i in range(9): F.kotak('celah', 11.3, 13.3, 56.50, 56.56, 19.48+i*.13, 19.54+i*.13, 0)
    for x in (-17.5, -15.6): F.pipa('tangki', (x, 60.5, 18.9), (x, 60.5, 20.7), .75, .75, 28); F.pipa('tangki', (x, 60.5, 20.7), (x, 60.5, 21.0), .75, .3, 28); F.kotak('galvanis', x-.7, x+.7, 59.8, 61.2, 18.2, 18.9, .02)
    for i in range(6): _ac(F, -12.2+i*2.1, 60.6, 18.22)
    F.pipa('galvanis', (-13.2, 59.6, 18.45), (.2, 59.6, 18.45), .07); F.pipa('galvanis', (-13.2, 59.35, 18.45), (.2, 59.35, 18.45), .05)
    F.kotak('galvanis', X0-.05, X1+.0, Y0-1.0, Y0-.78, 18.22, 18.27, .01); _kanopi(G, F, T); _balok(G, F, T); _dayak(G, F, T)
    return T, G, F
def _ac(F, x, y, z, a=0):
    F.kotak('ac', x-.75, x+.75, y-.42, y+.42, z+.12, z+1.32, .04); F.kotak('celah', x-.66, x+.66, y-.44, y-.41, z+.2, z+1.24, 0); [F.kotak('galvanis', x+q-.05, x+q+.05, y-.4, y+.4, z, z+.12, 0) for q in (-.5, .5)]
    F.pipa('hitam', (x, y, z+1.32), (x, y, z+1.36), .36, .36, 24); [F.cincin('galvanis', x, y, z+1.36, r, .018, .012, 24) for r in (.36, .26, .16)]; [F.kotak('ac', x-.64, x+.64, y-.455, y-.435, z+.26+.1*i, z+.29+.1*i, 0) for i in range(10)]
def _kanopi(G, F, T):
    a, b, c = 1.5, 14.6, 11.5; F.kotak('celah', a+.06, b-.06, c+.06, Y0-.9, 6.12, 7.30, 0); n = 5; w = (b-a)/n
    for i in range(n): G.kotak('fasia', a+i*w+.01, a+(i+1)*w-.01, c, c+.10, 6.10, 7.36, .02)
    m = 4; h = (Y0-.9-c)/m
    for i in range(m): G.kotak('fasia', a, a+.10, c+i*h+.01, c+(i+1)*h-.01, 6.10, 7.36, .02); G.kotak('fasia', b-.10, b, c+i*h+.01, c+(i+1)*h-.01, 6.10, 7.36, .02)
    F.kotak('putih', a+.02, b-.02, c+.02, Y0-.8, 7.30, 7.40, .02); G.kotak('led', a-.022, b, c-.025, c-.002, 6.15, 6.20, 0); G.kotak('led', a-.024, a-.002, c, Y0-.95, 6.15, 6.20, 0)
    nx, ny = 6, 5; px, py = (b-a-.3)/nx, (Y0-1-c)/ny                      # plafon kanopi berpanel + lampu tanam
    for i in range(nx):
        for j in range(ny): x, y = a+.15+i*px, c+.12+j*py; G.kotak('fasia', x+.01, x+px-.01, y+.01, y+py-.01, 6.07, 6.13, .008); (i+j) % 2 == 0 and G.pipa('lampu', (x+px/2, y+py/2, 6.055), (x+px/2, y+py/2, 6.075), .15, .15, 20); (i+j) % 2 == 0 and G.cincin('kusen', x+px/2, y+py/2, 6.05, .19, .04, .03, 20)
    for z0, z1 in ((.55, 2.4), (2.4, 4.25), (4.25, 6.08)): G.kotak('fasia', 12.3, 13.7, 12.2, 13.6, z0+.01, z1-.01, .03)
    G.kotak('celah', 12.36, 13.64, 12.26, 13.54, .19, 6.08, 0); G.kotak('plinth', 12.24, 13.76, 12.14, 13.66, .19, .56, .03); G.kotak('merah', 12.27, 13.73, 12.17, 13.63, 2.32, 2.48, .01)
def _balok(G, F, T):
    """kotak balok kaca bersudut bulat: tiap balok dibuat timbul"""
    r, uk = 1.3, .50; P = [(BX0, BY1)]
    for cx, cy, a0 in ((BX0+r, BY0+r, 180), (BX1-r, BY0+r, 270)): P += [(cx+r*Co(math.radians(a0+k*7.5)), cy+r*S(math.radians(a0+k*7.5))) for k in range(13)]
    P.append((BX1, BY1)); D = [0]
    for p, q in zip(P, P[1:]): D.append(D[-1]+math.dist(p, q))
    def di(s): i = min(max(int(np.searchsorted(D, s))-1, 0), len(P)-2); u = (s-D[i])/(D[i+1]-D[i]); p, q = Vector(P[i]), Vector(P[i+1]); d = (q-p).normalized(); return p.lerp(q, u), Vector((d.y, -d.x))
    z0, z1 = 3.42, 21.42; nz = round((z1-z0)/uk); nl = round(D[-1]/uk); hz, hl = (z1-z0)/nz, D[-1]/nl; R = random.Random(5); W0, W1, WZ = 17.6, 24.4, 11.2; tr = (0, .07, .24, .5, .76, .93, 1); tg = lambda e: (-.02 if e < .02 else .012 if e < .08 else .035 if e < .26 else .022)
    V, Fc, C = [], [], []
    for i in range(nl):
        kol = [di((i+u)*hl) for u in tr]; tengah = kol[3][0]
        for j in range(nz):
            z = z0+j*hz
            if abs(tengah.y-BY0) < .01 and W0-.62 < tengah.x < W1+.62 and z < WZ+.62: continue
            k = len(V); g = R.uniform(.74, 1.0) if R.random() > .16 else R.uniform(.40, .55)
            for (p, n), u in zip(kol, tr):
                for v in tr: d = tg(min(u, 1-u, v, 1-v)); q = p+n*d; V.append((q.x, q.y, z+v*hz))
            m = len(tr)
            for a in range(m-1):
                for b in range(m-1): e = a in (0, m-2) or b in (0, m-2); Fc.append((k+a*m+b, k+(a+1)*m+b, k+(a+1)*m+b+1, k+a*m+b+1)); C.append((.78, .78, .78, .10) if e else (*(g*q for q in ((1, 1, 1) if (a+b) % 2 else (.88, .92, .94))), (.55+.45*g)*(1 if a in (2, 3) and b in (2, 3) else .72 if a in (2, 3) or b in (2, 3) else .50)))   # alfa = terang saat malam
    G.muka('gblock', V, Fc, None, C); A = [(p[0], p[1]) for p in P]
    for i, (p, q) in enumerate(zip(A, A[1:])): F.bidang('gsiar', (*p, z0), (*q, z0), (*q, z1), (*p, z1))
    F.muka('atap_putih', [(*p, z1+.02) for p in A], [tuple(range(len(A)))]); F.kotak('fasia', BX0+.8, BX1-.8, BY0+.8, BY1-.6, z1-.3, z1+.42, .04); F.kotak('atap_putih', BX0+1, BX1-1, BY0+1, BY1-.8, z1+.40, z1+.44, 0); F.kotak('gsiar', BX0, BX1, BY1-.2, BY1, .3, z1, 0)
    for i in range(3): _ac(F, 20+i*2.4, 29.5, z1+.44)
    F.kotak('putih', 26.5, 30, 26, 30.5, z1+.44, z1+2.9, .03); F.pipa('galvanis', (17.5, 30, z1+.4), (17.5, 30, z1+1.7), .22, .22, 20); F.pipa('galvanis', (17.5, 30, z1+1.8), (17.5, 30, z1+1.95), .36, .05, 20)
    # alas batu gelap + pelat putih
    F.kotak('celah', BX0+.35, BX1-.35, BY0+.38, BY1, 0, 3.0, 0); w = (BX1-BX0-.7)/8
    for i in range(8): [G.kotak('plinth', BX0+.35+i*w+.008, BX0+.35+(i+1)*w-.008, BY0+.30, BY0+.42, a, b, .012) for a, b in ((.19, 1.55), (1.566, 3.0))]
    for i in range(12): y = BY0+.4+i*1.6; G.kotak('plinth', BX1-.42, BX1-.30, y+.008, y+1.592, .19, 3.0, .012); y < Y0-1 and G.kotak('plinth', BX0+.30, BX0+.42, y+.008, y+1.592, .19, 3.0, .012)
    G.kotak('putih', BX0-.25, BX1+.4, BY0-.5, BY1, 3.0, 3.42, .04); G.kotak('led', BX0-.2, BX1+.35, BY0-.525, BY0-.502, 3.05, 3.10, 0)
    # jendela besar berbingkai merah
    y = BY0; G.kotak('merah', W0-.60, W0, y-.62, y+.1, 3.42, WZ, .03); G.kotak('merah', W1, W1+.60, y-.62, y+.1, 3.42, WZ, .03); G.kotak('merah', W0-.60, W1+.60, y-.62, y+.1, WZ, WZ+.60, .03)
    F.kotak('gelap', W0, W1, y+.02, y+.08, 3.42, WZ, 0); T.bidang('kaca', (W0, y-.30, 3.42), (W1, y-.30, 3.42), (W1, y-.30, WZ), (W0, y-.30, WZ)); F.tegak('jendela_besar', W0, W1, y-.02, 3.42, WZ)
    for i in range(4): x = W0+(W1-W0)*i/3; G.kotak('putih', x-.07, x+.07, y-.40, y-.12, 3.42, WZ, .015)
    for z in (3.42, WZ-.1): G.kotak('putih', W0, W1, y-.36, y-.16, z, z+.10, .012)
    for x in (W0+1.13, (W0+W1)/2, W1-1.13): F.kotak('lampu', x-.35, x+.35, y-.10, y-.03, 10.3, 10.42, 0)
def _dayak(G, F, T):
    """rangka putih + panel ukir Dayak (bentuk 3D berlubang)"""
    F.kotak('halaman', DX0, DX1, DY0+.5, DY1+38, .19, .22, 0); F.kotak('dayak_latar', DX0+.9, DX1-1.0, DY0+1.0, DY1+38, 3.7, 16.6, 0)
    for z0, z1 in ((3.0, 3.72), (16.6, 17.4)): F.kotak('fasia', DX0, DX1, DY0, DY1+38, z0, z1, .035)
    F.kotak('atap_putih', DX0+.3, DX1-.3, DY0+.3, DY1+37.7, 17.38, 17.42, 0); F.kotak('putih', DX0, DX1, DY0, DY0+.25, 17.4, 17.95, .02); F.kotak('putih', DX0, DX0+.25, DY0+.252, DY1+38, 17.4, 17.95, .02); F.kotak('putih', DX1-.25, DX1, DY0+.252, DY1+38, 17.4, 17.95, .02)
    [_ac(F, -29.5+i*2.3, 33, 17.42) for i in range(3)]; F.kotak('fasia', -31.5, -27.5, 46, 51, 17.42, 19.9, .03); F.kotak('gelap', -30.2, -29.1, 45.97, 46.03, 17.45, 19.4, .01); F.pipa('galvanis', (-23.5, 26, 17.6), (-23.5, 56, 17.6), .08); [F.kotak('garis_atap', DX0+.4, DX1-.4, y, y+.08, 17.42, 17.44, 0) for y in (20, 28, 37, 44, 54)]
    for z in (7.9, 12.3): F.kotak('putih', DX0+.4, DX1-.4, DY0+.4, DY1+38, z, z+.25, .02)
    F.kotak('dinding', DX0+.1, DX1-.1, DY1+36.6, DY1+36.9, .19, 3.05, 0)
    for x, y in ((DX0, DY0), (DX1-.6, DY0), (DX1-.6, DY1-1.4), (DX0, DY1+37), (DX0, DY1), (DX1-.6, DY1+18), (DX0, DY1+18)): F.kotak('fasia', x-.03, x+.63, y-.03, y+.63, .19, 17.36, .035)
    for i in range(1, 9):                                                # rangka kawat hitam di belakang ukiran
        x = DX0+.6+i*1.37; G.kotak('hitam', x, x+.05, DY0+.30, DY0+.35, 3.7, 16.6, 0); y = DY0+.6+i*1.35; y < DY1-1.5 and G.kotak('hitam', DX1-.35, DX1-.30, y, y+.05, 3.7, 16.6, 0)
    for i in range(1, 16): z = 3.7+i*.83; G.kotak('hitam', DX0+.6, DX1-.6, DY0+.31, DY0+.34, z, z+.04, 0); G.kotak('hitam', DX1-.34, DX1-.31, DY0+.6, DY1-1.4, z, z+.04, 0)
    if 'ukir' not in SET: SET['ukir'] = _isi('ukir', json.load(open(f'{ASET}/dayak.json')), 'dayak', .09/2.8)
    def panel(x, y, w, rot): o = tempat(SET['ukir'], (x, y, 3.92), rot, (w, w, 12.45), 'muka')
    for x in (-32.0, -28.1, -24.2): panel(x, DY0-.06, 2.8, 0)
    for y in (12.6, 16.1, 19.6): panel(DX1+.06, y, 2.7, pi/2)
    for i in range(3): G.kotak('gelap', DX0+2+i*3.9, DX0+2.4+i*3.9, DY0-.55, DY0-.35, 3.0, 3.14, .02)
    for i in range(6):                                                   # berkas lampu sorot dari bawah
        x = DX0+1.1+i*2.05; G.bidang('sapu', (x-1.0, DY0-.14, 14), (x+1.0, DY0-.14, 14), (x+1.0, DY0-.14, 3.75), (x-1.0, DY0-.14, 3.75)) if i % 2 == 0 else None

# ================================================================ isi showroom
def dalam(isi):
    I = Tumpuk(); R = random.Random(4); layar = lambda x0, x1, z0, z1, i: (I.kotak('hitam', x0-.06, x1+.06, YB-.30, YB-.20, z0-.06, z1+.06, .015), I.tegak('layar', x0, x1, YB-.305, z0, z1, (i/3, 0, (i+1)/3, 1)))
    for z, zt in ((Z1, 6.29), (Z2, 14.50)):
        I.kotak('gelap', X0+.5, X1-.2, YB-.04, YB+.04, z, z+2.75, 0)
        for i in range(int((X1-X0-1)/.30)): x = X0+.62+i*.30; I.kotak('kayu', x, x+.20, YB-.14, YB-.03, z+.14, z+2.68, .012, (R.uniform(.75, 1.1),)*3)
        I.kotak('kayu', X0+.5, X1-.2, YB-.17, YB-.03, z, z+.14, .01, (.6,)*3); n = 10; w = (X1-X0-.8)/n
        for i in range(n): I.kotak('merah', X0+.55+i*w+.006, X0+.55+(i+1)*w-.006, YB-.22, YB-.02, z+2.75, z+3.85, .015)
        for q in (2.69, 3.87): I.kotak('led', X0+.55, X1-.25, YB-.25, YB-.20, z+q, z+q+.05, 0)
        for cx in ((-3.05,) if z < 2 else (-13, 4)): tanda(cx, YB-.25, z+3.30, .70, 'dalam')
        for i in range(12): x = X0+2.2+i*2.85; I.bidang('sapu_dalam', (x-1.15, YB-.155, z+.14), (x+1.15, YB-.155, z+.14), (x+1.15, YB-.155, z+2.68), (x-1.15, YB-.155, z+2.68))
        # plafon: turun di pinggir, celah cahaya, lampu tanam, rel sorot, AC kaset, sprinkler
        I.kotak('plafon', X0+.5, X1-.25, YB-3.1, YB-.02, zt-.40, zt+.02, .02); I.kotak('led', X0+.6, X1-.3, YB-3.16, YB-3.11, zt-.12, zt-.05, 0); I.kotak('plafon', X0+.5, X1-.25, Y0+.2, Y0+1.7, zt-.30, zt+.02, .02)
        for i in range(16): x = X0+1.6+i*2.15; [I.pipa('lampu', (x, y, zz-.02), (x, y, zz), .11, .11, 16) or I.cincin('putih', x, y, zz-.03, .15, .04, .035, 18) for y, zz in ((YB-1.6, zt-.40), (Y0+.95, zt-.30))]
        for y in (Y0+3.4, Y0+6.4, Y0+9.0):
            I.kotak('hitam', X0+1.5, X1-1.6, y-.03, y+.03, zt-.10, zt-.04, 0)
            for i in range(11): x = X0+2.4+i*2.95; I.pipa('hitam', (x, y, zt-.12), (x+.05, y+.09, zt-.36), .065, .075, 12); I.pipa('lampu', (x+.05, y+.09, zt-.36), (x+.052, y+.093, zt-.368), .055, .055, 12)
        for x in (-13.0, -1.0, 9.0): I.kotak('putih', x-.55, x+.55, Y0+4.35, Y0+5.45, zt-.06, zt+.01, .015); [I.kotak('gelap', x-.42, x+.42, y-.03, y+.03, zt-.068, zt-.05, 0) for y in (Y0+4.45, Y0+5.35)]; [I.kotak('ac', x-.34, x+.34, Y0+4.6+.075*k, Y0+4.63+.075*k, zt-.066, zt-.05, 0) for k in range(9)]
        for x in (-12.2, 13.2):                                           # kolom berlapis aluminium
            for a, b in ((z+.15, z+2.4), (z+2.4, zt)): I.kotak('fasia', x-.42, x+.42, YB-3.9, YB-3.06, a+.008, b-.008, .05)
            I.kotak('plinth', x-.45, x+.45, YB-3.93, YB-3.03, z, z+.16, .02); I.kotak('merah', x-.43, x+.43, YB-3.91, YB-3.05, z+2.36, z+2.44, .005)
    # --- dinding barat: kisi kayu, pita merah, poster promo menyala
    a, b = Y0+2.0, YB-.2; xw = X0+.5
    for z in (Z1, Z2):
        for i in range(int((b-a)/.30)): y = a+i*.30; I.kotak('kayu', xw, xw+.10, y, y+.20, z+.14, z+2.68, .012, (R.uniform(.75, 1.1),)*3)
        I.kotak('gelap', xw, xw+.03, a, b, z, z+2.75, 0); I.kotak('kayu', xw, xw+.13, a, b, z, z+.14, .01, (.6,)*3); w = (b-a)/4
        for i in range(4): I.kotak('merah', xw, xw+.18, a+i*w+.006, a+(i+1)*w-.006, z+2.75, z+3.85, .015)
        for q in (2.69, 3.87): I.kotak('led', xw+.17, xw+.21, a, b, z+q, z+q+.05, 0)
        tanda(xw+.21, a+3.9, z+3.30, .70, 'dalam', pi/2)
        for i, k in enumerate((1, 0, 2)): y = a+1.0+i*3.5; I.kotak('hitam', xw+.10, xw+.20, y-.06, y+2.66, z+.99, z+2.51, .015); u = xw+.205; I.bidang('layar', (u, y, z+1.05), (u, y+2.6, z+1.05), (u, y+2.6, z+2.45), (u, y, z+2.45), ((k/3, 0), ((k+1)/3, 0), ((k+1)/3, 1), (k/3, 1)))
    # --- resepsionis
    y = YB-2.75; I.kotak('putih', -3.6, 1.2, y, y+.75, Z1+.10, Z1+1.05, .04); I.kotak('gelap', -3.55, 1.15, y+.05, y+.7, Z1, Z1+.10, 0); I.kotak('kayu_meja', -3.7, 1.3, y-.08, y+.85, Z1+1.05, Z1+1.12, .015); I.kotak('merah', -3.62, 1.22, y-.02, y+.02, Z1+.62, Z1+.74, .005); I.kotak('led', -3.6, 1.2, y-.03, y-.005, Z1+.10, Z1+.13, 0)
    for i in range(9): x = -3.45+i*.56; I.kotak('fasia', x, x+.50, y-.02, y, Z1+.16, Z1+.58, .008)
    tanda(-2.05, y-.03, Z1+.88, .21, 'dalam')
    for x in (-2.6, -.2): I.kotak('hitam', x-.27, x+.27, y+.42, y+.45, Z1+1.27, Z1+1.60, .01); I.pipa('hitam', (x, y+.46, Z1+1.12), (x, y+.46, Z1+1.35), .02); I.kotak('hitam', x-.12, x+.12, y+.36, y+.56, Z1+1.12, Z1+1.135, .004)
    for x in (.55, -3.1): I.kotak('putih', x, x+.22, y+.1, y+.38, Z1+1.12, Z1+1.17, .004)
    I.pipa('pot', (.95, y+.3, Z1+1.12), (.95, y+.3, Z1+1.28), .07, .09, 16)
    layar(-8.6, -5.5, Z1+.95, Z1+2.55, 0); layar(3.0, 6.1, Z1+.95, Z1+2.55, 1); layar(-17.2, -14.4, Z1+.95, Z1+2.45, 2)
    # --- meja sales, sofa, rak brosur, standing banner
    for x in (-16.7, -12.4): _meja(I, x, YB-2.4, Z1)
    _sofa(I, 12.9, YB-2.0, Z1, 0, 2.6); _sofa(I, 10.4, YB-1.1, Z1, 0, 1.6, 'sofam'); I.kotak('kayu_meja', 9.8, 11.0, YB-2.7, YB-2.0, Z1+.34, Z1+.40, .012); [I.pipa('hitam', (x, q, Z1), (x, q, Z1+.34), .02) for x in (9.9, 10.9) for q in (YB-2.6, YB-2.1)]; I.kotak('biru', 10.1, 10.4, YB-2.5, YB-2.3, Z1+.40, Z1+.415, .002); I.kotak('merah', 10.45, 10.7, YB-2.45, YB-2.2, Z1+.40, Z1+.42, .002)
    for i, (p, k) in enumerate(((1, 0), (2, 1), (3, 2), (4, 3), (5, 2))):   # podium: piringan putih, bibir merah, cincin cahaya, lampu gantung cincin, papan nama tipe
        x, yy = PODIUM[p][:2]; I.pipa('fasia', (x, yy, Z1), (x, yy, Z1+.05), 2.55, 2.52, 72); I.pipa('merah', (x, yy, Z1), (x, yy, Z1+.03), 2.63, 2.63, 72); I.cincin('led', x, yy, Z1+.005, 2.71, .05, .025, 72); I.cincin('led', x, yy, 5.10, 1.9, .07, .08, 64); I.cincin('putih', x, yy, 5.18, 1.93, .13, .05, 64); I.cincin('led', x, yy, 5.38, 1.2, .06, .08, 56); I.cincin('putih', x, yy, 5.46, 1.23, .12, .05, 56)
        for q in (0, 2.1, 4.2): I.pipa('hitam', (x+1.86*Co(q), yy+1.86*S(q), 5.2), (x+.05*Co(q), yy+.05*S(q), 6.29), .010, .010, 5); I.pipa('hitam', (x+1.17*Co(q+1), yy+1.17*S(q+1), 5.5), (x+.05*Co(q), yy+.05*S(q), 6.29), .010, .010, 5)
        a = {1: .45}.get(p, -.9 if x > 0 else -2.2); sx, sy = x+2.95*Co(a), yy+2.95*S(a); sy = max(sy, Y0+.75); I.pipa('baja', (sx, sy, Z1+.02), (sx, sy, Z1+1.0), .02); I.pipa('baja', (sx, sy, Z1), (sx, sy, Z1+.025), .19, .17, 24)
        P = [(sx-.36, sy-.10, Z1+.98), (sx+.36, sy-.10, Z1+.98), (sx+.36, sy+.10, Z1+1.40), (sx-.36, sy+.10, Z1+1.40)]; u = .5+.125*k; I.bidang('spanduk', *P, ((u, 0), (u+.125, 0), (u+.125, .12), (u, .12))); I.bidang('hitam', *[(a_, b_+.012, c_-.004) for a_, b_, c_ in (P[1], P[0], P[3], P[2])])
        if p in isi: pajang(PODIUM[p][3], PODIUM[p][4], x, yy, Z1+.05, PODIUM[p][2], 'dalam')
    # --- lantai 2: lounge
    for x in (-15.5, -9, 8): _meja(I, x, YB-3.0, Z2)
    _sofa(I, 1.5, YB-1.6, Z2, 0, 2.2); _sofa(I, -3.5, YB-1.6, Z2, 0, 2.2, 'sofam')
    I.jadi('dalam')
    t = [tanaman_mesh(i) for i in range(3)]
    for i, (x, y, z) in enumerate(((14.0, YB-3.6, Z1), (-19, YB-.8, Z1), (2.1, YB-.7, Z1), (-9.6, YB-.9, Z1), (-19, Y0+1.0, Z1), (14.2, Y0+.9, Z1), (-3.4, Y0+.8, Z1), (2.7, Y0+.8, Z1), (-19, Y0+1.2, Z2), (-6, Y0+1.2, Z2), (5, Y0+1.2, Z2), (14, Y0+1.2, Z2))): tempat(t[i % 3], (x, y, z), i*1.7, 1.12, 'dalam')
    for i in range(4): pajang(('sigra', 'rocky', 'ayla', 'granmax')[i], ('#EEF1F4', '#B5122A', '#EDB81C', '#EEF1F4')[i], X0+5+i*7.4, Y0+4.2, Z2, -1.2, 'dalam')
def _kursi(I, x, y, z, a, m='sofa'):
    p = (x, y); I.kotak(m, x-.27, x+.27, y-.27, y+.27, z+.42, z+.54, .04, a=a, p=p); I.kotak(m, x-.29, x-.20, y-.25, y+.25, z+.54, z+1.05, .035, a=a, p=p); I.pipa('baja', (x, y, z+.03), (x, y, z+.42), .035); [I.pipa('baja', (x, y, z+.08), (x+.28*Co(a+q), y+.28*S(a+q), z+.02), .022) for q in (0, 1.57, 3.14, 4.71)]
def _meja(I, x, y, z):
    I.kotak('kayu_meja', x-.62, x+.62, y-.55, y+.55, z+.72, z+.77, .015); I.kotak('putih', x-.56, x-.50, y-.5, y+.5, z, z+.72, .01); I.kotak('putih', x+.50, x+.56, y-.5, y+.5, z, z+.72, .01); I.kotak('merah', x-.50, x+.50, y+.10, y+.13, z+.30, z+.70, .005)
    I.kotak('hitam', x-.40, x-.37, y-.24, y+.24, z+.90, z+1.20, .008); I.pipa('hitam', (x-.42, y, z+.77), (x-.42, y, z+1.0), .018); I.kotak('putih', x+.05, x+.30, y-.30, y-.02, z+.77, z+.785, .002); I.kotak('biru', x+.08, x+.28, y+.12, y+.32, z+.77, z+.782, .002); _kursi(I, x-1.0, y, z, 0); _kursi(I, x+.95, y-.32, z, pi, 'sofam'); _kursi(I, x+.95, y+.38, z, pi, 'sofam')
def _sofa(I, x, y, z, a, L, m='sofa'):
    p = (x, y); h = L/2; I.kotak(m, x-h, x+h, y-.42, y+.42, z+.12, z+.34, .05, a=a, p=p); I.kotak(m, x-h, x+h, y+.22, y+.46, z+.3, z+.90, .06, a=a, p=p); [I.kotak(m, x+q-.10, x+q+.10, y-.44, y+.44, z+.10, z+.64, .05, a=a, p=p) for q in (-h, h)]; n = max(2, round(L/.8)); w = (L-.24)/n
    [I.kotak(m, x-h+.12+i*w+.01, x-h+.12+(i+1)*w-.01, y-.45, y+.20, z+.34, z+.50, .05, a=a, p=p) for i in range(n)]; [I.pipa('baja', (x+u, y+v, z), (x+u, y+v, z+.12), .025) for u in (-h+.1, h-.1) for v in (-.35, .35)]

# ================================================================ halaman, trotoar, jalan
def halaman(mobil):
    H = Tumpuk(); H.kotak('halaman', -40, 38, 10.5, 66, 0, .19, 0); H.bidang('halaman', (-7, 7.0, .02), (12, 7.0, .02), (12, 8.0, .19), (-7, 8.0, .19)); H.lantai('halaman', -7, 12, 8.0, 10.5, .19)
    for i in range(6): x = -19.6+i*3.55; i < 5 and H.lantai('kuning', x-.05, x+.05, 16.0, 21.2, .194)                   # petak parkir
    H.lantai('kuning', -19.65, -5.35, 21.2, 21.3, .194)
    for i in range(3): x = -19.6+3.55*(i+.5); H.kotak('karet', x-.85, x+.85, 20.7, 20.9, .19, .32, .03); [H.kotak('kuning', x+q-.09, x+q+.09, 20.69, 20.91, .20, .325, .03) for q in (-.5, .5)]
    for y in (13.2, 14.0): H.muka('merah', [(8.6-q*.62, y+q*.10+.2, .194) if 0 else p for q, p in enumerate(((3.2, y, .194), (4.4, y+1.0, .194), (4.4, y+1.45, .194), (2.6, y+.0, .194)))], [(0, 1, 2, 3)]) if 0 else None
    H.kotak('dinding', -39.95, -39.7, 26.5, 66, .15, 3.4, .02); H.kotak('plinth', -40, -39.65, 26.5, 66, 3.4, 3.5, .02); H.kotak('dinding', -39.7, X0, 65.7, 65.95, .15, 3.4, .02)
    # pagar rendah: tembok putih, lis, pagar besi, bak tanaman
    for a, b in ((-33, -7.4), (12.5, 33)):
        H.kotak('fasia', a, b, 10.28, 10.52, .18, .82, .02); H.kotak('plinth', a-.04, b+.04, 10.22, 10.58, .80, .88, .015); H.kotak('merah', a, b, 10.262, 10.285, .60, .68, 0); H.kotak('putih', a, b, 11.25, 11.38, .18, .52, .02); H.lantai('tanah', a, b, 10.5, 11.27, .42)
        n = round((b-a)/1.7); [H.kotak('kusen', a+(b-a)*i/n-.035, a+(b-a)*i/n+.035, 10.365, 10.435, .86, 1.52, .008) for i in range(n+1)]; [H.pipa('kusen', (a, 10.40, z), (b, 10.40, z), .022, n=8) for z in (1.12, 1.32)]; H.kotak('kusen', a-.03, b+.03, 10.36, 10.44, 1.50, 1.55, .01)
    for x in (-7.4, 12.5): H.kotak('fasia', x-.35, x+.35, 10.05, 10.75, .18, 1.75, .03); H.kotak('merah', x-.36, x+.36, 10.04, 10.76, 1.35, 1.47, .005); H.kotak('plinth', x-.40, x+.40, 10.0, 10.8, 1.75, 1.84, .02); H.kotak('lampu_jalan', x-.17, x+.17, 10.23, 10.57, 1.84, 2.12, .02)
    # umbul-umbul (dua sisi, tulisan terbaca dari depan dan belakang) + bendera
    LU = [(0, 0, .125, 1), (.125, 0, .25, 1), (.25, 0, .375, 1), (.375, 0, .5, 1)]; R = random.Random(8)
    def kain(x, y, z, w, h, uv, a, nx, nz, amp, lepas):
        for sisi in (0, 1):
            V = [(x+(Co(a)*u*w), y+S(a)*u*w+amp*S(u*4.2+v*3+x)*u-.006*(1-2*sisi)*Co(a)*-1*-1, z+v*h-lepas*u*u) for u in np.linspace(0, 1, nx+1) for v in np.linspace(0, 1, nz+1)]; m = nz+1; F = [(i*m+j, (i+1)*m+j, (i+1)*m+j+1, i*m+j+1) for i in range(nx) for j in range(nz)]
            f = lambda i, j: ((uv[0]+(uv[2]-uv[0])*((i/nx) if not sisi else 1-i/nx)), uv[1]+(uv[3]-uv[1])*j/nz); U = [[f(i, j), f(i+1, j), f(i+1, j+1), f(i, j+1)] for i in range(nx) for j in range(nz)]
            if sisi: F = [q[::-1] for q in F]; U = [q[::-1] for q in U]; V = [(p[0], p[1]+.012, p[2]) for p in V]
            H.muka('spanduk', V, F, U)
    for i, x in enumerate((-31.5, -28.2, -24.9, -21.6, -18.3, -15.0, -11.7, 15.2, 18.3, 21.4, 24.5, 27.6, 30.7)):
        H.pipa('putih', (x, 10.85, .4), (x, 10.85, 5.7), .038, .026, 10); H.pipa('putih', (x, 10.85, 5.62), (x+.9, 10.85-.18, 5.66), .018, .012, 6); H.pipa('putih', (x, 10.85, 5.7), (x, 10.85, 5.78), .05, .02, 10); kain(x+.04, 10.85, 1.75, .86, 3.75, LU[i % 4], -.2, 6, 12, .10, .10)
    for i, x in enumerate((-30.4, -28.9, -27.4) if 0 else ()): pass
    for i, x in enumerate((-37.6, -36.0, -34.4)): H.pipa('baja', (x, 12, .19), (x, 12, 11.5), .06, .04, 12); H.pipa('kuning', (x, 12, 11.5), (x, 12, 11.65), .08, .03, 12); H.kotak('plinth', x-.3, x+.3, 11.7, 12.3, .19, .45, .02); kain(x+.05, 12, 9.4, 2.7, 1.8, (.52, .70, .98, .98) if i == 1 else (.505, .40, .995, .67), -.25, 14, 6, .24, .16)
    H.jadi('halaman'); sm = [semak_mesh(i) for i in range(4)]; SET['semak'] = sm; tn = [tanaman_mesh(10+i) for i in range(2)]
    for a, b in ((-32.6, -7.9), (13.2, 32.6)): [tempat(sm[int(R.random()*4)], (x+R.uniform(-.1, .1), 10.92, .40), R.random()*6, R.uniform(.95, 1.2), 'halaman') for x in np.arange(a, b, .82)]
    for i, (x, y) in enumerate(((2.6, 21.0), (12.0, 21.2), (-12.6, 22.2), (-3.6, 22.2), (1.2, 22.1), (12.0, 14.4))): tempat(tn[i % 2], (x, y, .19), i*1.3, 1.25, 'halaman')
    if mobil: pajang('ayla', '#D01020', 7.2, 16.4, .19, math.radians(-150)); pajang('rocky', '#EDB81C', -17.8, 18.4, .19, math.radians(-72)); pajang('sigra', '#9AA0A8', -14.2, 18.4, .19, math.radians(-72))
def helipad(di):
    """lingkaran H tempat helikopter mendarat"""
    x, y, r, z = HELI[di]; H = Tumpuk(); n = 72
    for m, a, b, dz in (('merah', r, r-.22, .004), ('cat' if di == 'atap' else 'kuning', r-.40, r-.52, .004)):
        P = [(x+q*Co(2*pi*k/n), y+q*S(2*pi*k/n), z+dz) for q in (b, a) for k in range(n)]; H.muka(m, P, [(k, n+k, n+(k+1) % n, (k+1) % n) for k in range(n)])
    u = r*.36; [H.lantai('merah', x+q*u-.22, x+q*u+.22, y-u*1.35, y+u*1.35, z+.004) for q in (-1, 1)]; H.lantai('merah', x-u+.22, x+u-.22, y-.22, y+.22, z+.004)
    for k in range(12): a = 2*pi*k/12; H.pipa('kusen', (x+(r+.25)*Co(a), y+(r+.25)*S(a), z), (x+(r+.25)*Co(a), y+(r+.25)*S(a), z+.03), .11, .10, 16); H.pipa('lampu', (x+(r+.25)*Co(a), y+(r+.25)*S(a), z+.03), (x+(r+.25)*Co(a), y+(r+.25)*S(a), z+.045), .07, .06, 12)
    H.jadi('helipad')
def jalan():
    J = Tumpuk(); xa, xb = -230, 230; J.lantai('aspal', xa, xb, -8.6, 7.0, 0)
    for x in range(xa, xb, 6): [J.lantai('cat', x, x+3, y-.07, y+.07, .008) for y in (3.6, -5.1)]
    for y in (6.65, .65, -2.05, -8.25): J.lantai('cat', xa, xb, y-.06, y+.06, .008)
    BUKA = (-7, 12); ZC = (-41, 34)
    for i in range(int(xa/1.2), int(xb/1.2)):
        x = i*1.2; m = 'kerb_p' if i % 2 else 'kerb_h'
        if not BUKA[0]-1.2 < x < BUKA[1]: J.kotak(m, x+.006, x+1.194, 7.0, 7.3, 0, .24, .03)
        J.kotak(m, x+.006, x+1.194, -8.9, -8.6, 0, .24, .03)
        if any(c-.7 < x < c+4 for c in ZC): continue
        J.kotak(m, x+.006, x+1.194, -1.7, -1.45, 0, .32, .03); J.kotak(m, x+.006, x+1.194, .05, .3, 0, .32, .03); J.lantai('rumput', x, x+1.2, -1.45, .05, .27)
    J.kotak('paving', xa, BUKA[0], 7.3, 10.5, 0, .18, 0); J.kotak('paving', BUKA[1], xb, 7.3, 10.5, 0, .18, 0); J.kotak('paving', xa, xb, -14.2, -8.9, 0, .18, 0)
    for a, b in ((xa, BUKA[0]), (BUKA[1], xb)): J.lantai('kuning', a, b, 8.63, 8.97, .184); [J.lantai('kuning', a, b, 8.68+.075*k, 8.71+.075*k, .189) for k in range(4)]     # ubin pemandu
    J.lantai('kuning', xa, xb, -10.6, -10.26, .184); [J.lantai('cat', c, c+3.4, -8.1+k*1.5, -7.35+k*1.5, .010) for c in ZC for k in range(10)]
    for x in (-188, -157, -126, -95, -64, -35, 36, 65, 96, 127, 158, 189):                                    # lampu jalan dua lengan di median
        J.pipa('galvanis', (x, -.7, .25), (x, -.7, 9.0), .11, .07, 12); J.kotak('galvanis', x-.2, x+.2, -.9, -.5, .25, .6, .02)
        for q in (-1, 1): J.pipa('galvanis', (x, -.7, 8.9), (x, -.7+q*2.1, 9.5), .05, .04, 8); J.kotak('galvanis', x-.16, x+.16, *sorted((-.7+q*2.0, -.7+q*2.9)), 9.46, 9.56, .03); J.kotak('lampu_jalan', x-.11, x+.11, *sorted((-.7+q*2.1, -.7+q*2.8)), 9.44, 9.465, 0)
    for x in (-24, 22): J.kotak('gelap', x-.28, x+.28, 7.6, 8.1, .18, .95, .03); J.kotak('kusen', x-.30, x+.30, 7.58, 8.12, .93, 1.0, .02)
    J.jadi('jalan'); R = random.Random(3); sm = SET['semak']; bk = lambda x: any(c-1.5 < x < c+4.6 for c in ZC); [tempat(R.choice(sm), (x, -.7+R.uniform(-.25, .25), .24), R.random()*6, R.uniform(.7, 1.25), 'jalan') for x in np.arange(-150, 150, 1.9) if not bk(x) and R.random() < .8]
    T = SET['pohon'] = [pohon_mesh(1, 6.4, 2.3), pohon_mesh(2, 5.6, 2.0), pohon_mesh(3, 7.4, 2.7, 3200)]
    for x in (-88, -74, -60, -47, 72, 86, 100, 114): tempat(R.choice(T), (x, 9.9, .1), R.random()*6, 1, 'kota')

# ================================================================ kota sekitar
def bukit(x, y): t = min(max((y-120)/360, 0), 1); t = t*t*(3-2*t); return t*(25+13*S(x*.013+1)+11*S(y*.017+x*.007)+7*S(x*.029-y*.011))
def _ruko(w, d, fl, c, lis, R, balkon=False):
    T = Tumpuk(); h = 4.2+(fl-1)*3.4; T.kotak('warna', 0, w, 0, d, 0, h, .04, c); T.kotak('beton', .2, w-.2, .2, d-.2, h, h+.03, 0); [T.kotak('warna', *a, h, h+.95, .02, c) for a in ((0, w, 0, .2), (0, w, d-.2, d), (0, .2, 0, d), (w-.2, w, 0, d))]; T.kotak('warna', -.04, w+.04, -.08, .24, h+.93, h+1.05, .02, lis)
    T.kotak('jendela_nyala', .4, w-.4, -.04, .02, .3, 2.9, .01); [T.kotak('putih', x-.05, x+.05, -.10, .02, .15, 3.0, .01) for x in np.linspace(.4, w-.4, 4)]; T.kotak('warna', .2, w-.2, -.22, 0, 3.15, 4.05, .02, lis); T.muka('warna', [(.1, -.1, 3.12), (w-.1, -.1, 3.12), (w-.1, -1.6, 2.72), (.1, -1.6, 2.72)], [(0, 1, 2, 3)], None, lis)
    n = max(2, round(w/2.2))
    for f in range(1, fl):
        z = 4.2+(f-1)*3.4; T.kotak('warna', -.03, w+.03, -.14, .1, z-.15, z+.05, .02, lis)
        for k in range(n):
            x = w*(k+.5)/n; q = w/n*.33; T.kotak('putih', x-q-.09, x+q+.09, -.10, .05, z+.75, z+2.65, .02); T.kotak('jendela_nyala' if R.random() < .45 else 'jendela', x-q, x+q, -.115, .05, z+.85, z+2.55, 0); T.kotak('putih', x-.03, x+.03, -.14, 0, z+.85, z+2.55, 0); T.kotak('putih', x-q-.12, x+q+.12, -.26, 0, z+.66, z+.76, .015)
        if balkon: T.kotak('warna', 0, w, -1.3, 0, z-.18, z+.02, .02, lis); T.kotak('warna', 0, w, -1.3, -1.2, z+.9, z+1.0, .02, lis); [T.kotak('warna', x, x+.10, -1.29, -1.21, z, z+.9, 0, lis) for x in np.arange(.1, w, .35)]
        if R.random() < .7: x = w*R.uniform(.25, .75); T.kotak('ac', x-.42, x+.42, -.45, -.12, z+.02, z+.62, .03); T.kotak('celah', x-.32, x+.12, -.465, -.44, z+.08, z+.55, 0)
    T.pipa('tangki' if R.random() < .6 else 'biru', (w*.3, d*.6, h+.4), (w*.3, d*.6, h+1.8), .6, .55, 16); T.kotak('warna', w*.55, w*.95, d*.55, d*.9, h, h+2.4, .03, c); return T.jadi('ruko', tampak=False)
def _rumah(i, R):
    """rumah bukit: dinding cat, atap genteng limas, jendela"""
    T = Tumpuk(); w, d, h = R.uniform(7, 10), R.uniform(6.5, 8.5), R.choice((3.6, 6.8, 6.8)); c = [(.86, .82, .72), (.80, .84, .84), (.88, .76, .60), (.90, .89, .85), (.72, .80, .74), (.86, .66, .54)][i % 6]; g = [(.52, .15, .07), (.42, .12, .07), (.30, .13, .09), (.58, .22, .09), (.20, .24, .29)][i % 5]
    T.kotak('warna', -w/2, w/2, -d/2, d/2, -6, h, .03, c); X, Y = w/2+.6, d/2+.6; r = X-Y*.85; q = 2.3; T.muka('genteng', [(-X, -Y, h), (X, -Y, h), (X, Y, h), (-X, Y, h), (-r, 0, h+q), (r, 0, h+q)], [(0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4)], None, g); T.kotak('putih', -X, X, -Y, Y, h-.14, h, .02)
    for f in range(round(h/3.4)):
        for s_ in (-1, 1):
            for x in (-w*.28, w*.28): T.kotak('putih', x-.75, x+.75, s_*d/2-.06, s_*d/2+.06, f*3.3+.95, f*3.3+2.45, .02); T.kotak('jendela_nyala' if R.random() < .5 else 'jendela', x-.65, x+.65, s_*d/2-.075, s_*d/2+.075, f*3.3+1.05, f*3.3+2.35, 0)
            for y in (0,): T.kotak('jendela', s_*w/2-.05, s_*w/2+.05, y-.7, y+.7, f*3.3+1.05, f*3.3+2.35, 0)
    return T.jadi(f'rumah{i}', tampak=False)
def kota(seberang):
    R = random.Random(12); A = [(.88, .86, .80), (.74, .82, .86), (.90, .80, .62), (.84, .85, .87), (.80, .70, .58), (.70, .82, .76)]; Lz = [(.10, .32, .62), (.62, .10, .08), (.16, .42, .30), (.85, .45, .08), (.22, .25, .30), (.45, .16, .32)]
    M = [_ruko(5.6, 14, 2+i % 3, A[i], Lz[i], R, i % 3 == 0) for i in range(6)]
    for i in range(12): tempat(M[(i*5+1) % 6], (-41.5-i*5.65, 12.5, .15), 0, 1, 'kota')
    for i in range(24): tempat(M[(i*5+2) % 6], (90+i*5.65, 12.5, .15), 0, 1, 'kota')
    for i in range(24): o = tempat(M[(i*5) % 6], (-58+i*5.65, -14.3, .15), pi, 1, 'seberang'); o.visible_camera = o.visible_shadow = seberang
    # Gedung Parkir Klandasan (tetangga kanan): krem-oranye, 7 lantai, menara silinder kaca
    P = Tumpuk(); a, b, y0, y1 = 42, 80, 25, 62; ORG, KRM = (.86, .36, .03), (.90, .79, .56)
    for l in range(8):
        z = .15 if l == 0 else 5+(l-1)*3.35; P.kotak('beton', a+.3, b-.3, y0+.3, y1, z-.3, z, 0)
        if 0 < l < 7: P.kotak('warna', a+9, b-15, y0, y0+.25, z-.5, z+1.0, .02, KRM); P.kotak('warna', a+9, b-15, y0-.35, y0, z-.62, z-.25, .02, ORG); P.kotak('warna', a, a+.25, y0+6, y1, z-.5, z+1.0, .02, KRM); P.kotak('merah', a+9, b-15, y0-.08, y0-.02, z+1.35, z+1.42, 0)
    zt = 25.1; P.kotak('gelap', a+3, b-3, y0+14, y1-1, .2, zt-.3, 0); [P.kotak('warna', x, x+.7, y0-.1, y0+.6, .2, zt, .02, KRM) for x in np.arange(a+9, b-14, 6.6)]; [P.kotak('warna', a-.02, a+.7, y, y+.7, .2, zt, .02, KRM) for y in np.arange(y0+6, y1, 6.5)]
    for i in range(5): [P.kotak('warna', a+i*1.8+.02, a+(i+1)*1.8-.02, y0-.6, y0+6, .2+k*2.8, .2+(k+1)*2.8-.04, .03, ORG) for k in range(9)]
    P.kotak('warna', b-15, b, y0+.2, y0+14, .2, zt+3.6, .04, ORG); P.kotak('warna', a+9, b-13, y0+3, y1-1, zt, zt+4.6, .04, (.92, .88, .80)); P.kotak('jendela', a+10, b-14, y0+2.94, y0+3.02, zt+1, zt+3.6, 0); P.kotak('warna', a+8, b-12, y0+1.6, y1-.6, zt+4.6, zt+5.5, .04, ORG)
    P.pipa('warna', (b-4.6, y0+2.2, .2), (b-4.6, y0+2.2, zt+6.6), 5, 5, 40, ORG); [P.pipa('jendela', (b-4.6, y0+2.2, z), (b-4.6, y0+2.2, z+1.75), 5.06, 5.06, 40) for z in np.arange(2, 26, 3.35)]; P.lantai('paving', 34, 84, 10.5, 30, .16)
    # medan: rata lalu bukit di utara, laut di selatan
    xs, ys = np.linspace(-520, 520, 66), np.concatenate([[-60, 8], np.linspace(60, 700, 40)]); n = len(xs); P.muka('bukit', [(x, y, bukit(x, y)-.06) for y in ys for x in xs], [(j*n+i, j*n+i+1, (j+1)*n+i+1, (j+1)*n+i) for j in range(len(ys)-1) for i in range(n-1)]); P.lantai('laut', -1500, 1500, -1500, -60, -1.2); P.kotak('beton', -520, 520, -61, -60, -2, .5, 0); P.jadi('kota')
    H = [_rumah(i, R) for i in range(10)]; T = SET['pohon']
    for y in np.arange(72, 560, 13.5):
        for x in np.arange(-90-y*.62, 90+y*.62, 13.0):
            if R.random() < .30: tempat(R.choice(T), (x, y, bukit(x, y)-.2), R.random()*6, R.uniform(.9, 1.3), 'kota'); continue
            u, v = x+R.uniform(-2, 2), y+R.uniform(-2, 2); tempat(R.choice(H), (u, v, bukit(u, v)-.2), R.choice((0, 0, pi, pi/2))+R.uniform(-.2, .2), R.uniform(.9, 1.15), 'kota')
            if R.random() < .8: u += 6.5; tempat(R.choice(T), (u, v+R.uniform(-3, 3), bukit(u, v)-.2), R.random()*6, R.uniform(.7, 1.1), 'kota')
def stok(kosong=()):
    W = [('sigra', '#EEF1F4'), ('ayla', '#D01020'), ('granmax', '#EEF1F4'), ('rocky', '#EDB81C'), ('sigra', '#9AA0A8'), ('ayla', '#EEF1F4'), ('rocky', '#B5122A'), ('sigra', '#1B1D21'), ('granmax', '#5A6068'), ('sigra', '#EEF1F4'), ('ayla', '#E08A1A')]; R = random.Random(2)
    for y in (28, 36, 44, 52):
        for i in range(11):
            n, c = R.choice(W)
            if y in kosong: continue
            pajang(n, c, X0+2.62+i*2.85, y, 18.225, -pi/2, 'atap')

# ================================================================ cahaya, langit, mutu
def _lampu(jenis, p, ke_, kuat, warna, uk=1., uk2=None, sudut=None, silau=False):
    l = bpy.data.lights.new('DB', jenis); l.energy = kuat*(K*K if jenis != 'SUN' else 1); l.color = lin(warna)
    if jenis == 'AREA': l.shape = 'RECTANGLE'; l.size, l.size_y = uk*K, (uk2 or uk)*K
    elif jenis == 'SPOT': l.spot_size = sudut or 1.2; l.spot_blend = .8; l.shadow_soft_size = uk
    o = bpy.data.objects.new('DB', l); bpy.context.scene.collection.objects.link(o); a, b = ke(*p), ke(*ke_); o.location = a; o.rotation_euler = (b-a).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False; o.visible_glossy = silau; return o
LANGIT = dict(   # puncak, tengah, cakrawala, awan terang, awan teduh, kuat, tutupan awan, arah matahari, kuat, warna, sudut
    siang=('#3A7FD6', '#69B0EE', '#C6E4F8', '#FFFFFF', '#BCD0E6', 1.0, .56, (-.60, -.66, .62), 3.7, '#FFF3E2', 1.0),
    pagi=('#3478CC', '#8FBFEA', '#FFDDB0', '#FFF9F0', '#B3C4E2', .84, .56, (.84, -.40, .36), 5.6, '#FFCB8E', .8),
    sore=('#2C5FB0', '#6FA3DC', '#FFC58A', '#FFE3C0', '#8E9CC4', .80, .55, (-.86, -.50, .30), 4.4, '#FFB468', 1.2),
    malam=('#12357A', '#2A66BC', '#F2B48C', '#90A2D2', '#2A4E98', .85, .57, (-.6, -.5, .6), .35, '#9DB8FF', 3))
def langit(suas):
    a, b, h, c1, c2, k, tu, ar, em, cm, sd = LANGIT[suas]; w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; t = w.node_tree; L = t.links.new; N = lambda x, **q: (lambda o: ([setattr(o, i, v) for i, v in q.items()], o)[1])(t.nodes.new('ShaderNode'+x)); bg = t.nodes['Background']; g = N('TexCoord'); x = N('SeparateXYZ'); L(g.outputs['Generated'], x.inputs[0]); z = x.outputs[2]
    r = N('ValToRGB'); L(z, r.inputs[0]); e = r.color_ramp; e.interpolation = 'EASE'; e.elements[0].position = 0; e.elements[0].color = (*lin(h), 1); e.elements[1].position = .62; e.elements[1].color = (*lin(a), 1); q = e.elements.new(.20); q.color = (*lin(b), 1)
    dv = N('Math', operation='ADD'); L(z, dv.inputs[0]); dv.inputs[1].default_value = .22; cb = N('CombineXYZ'); [L(dv.outputs[0], cb.inputs[i]) for i in range(3)]; vv = N('VectorMath', operation='DIVIDE'); L(g.outputs['Generated'], vv.inputs[0]); L(cb.outputs[0], vv.inputs[1])
    def aw(gs): m = N('Mapping'); m.inputs[1].default_value = gs; L(vv.outputs[0], m.inputs[0]); n = N('TexNoise'); n.inputs['Scale'].default_value = 1.15; n.inputs['Detail'].default_value = 6; n.inputs['Roughness'].default_value = .50; L(m.outputs[0], n.inputs['Vector']); return n.outputs[0]
    n1, n2 = aw((3.1, 1.7, 0)), aw((3.1-.10, 1.7-.09, 0)); mk = N('MapRange', interpolation_type='SMOOTHSTEP'); L(n1, mk.inputs[0]); mk.inputs[1].default_value = tu-.02; mk.inputs[2].default_value = tu+.07; hz = N('MapRange'); L(z, hz.inputs[0]); hz.inputs[1].default_value = .02; hz.inputs[2].default_value = .14; mu = N('Math', operation='MULTIPLY'); L(mk.outputs[0], mu.inputs[0]); L(hz.outputs[0], mu.inputs[1]); mv = N('Math', operation='MULTIPLY'); L(mu.outputs[0], mv.inputs[0]); mv.inputs[1].default_value = .92 if suas != 'malam' else .6
    df = N('Math', operation='SUBTRACT'); L(n1, df.inputs[0]); L(n2, df.inputs[1]); lt = N('MapRange'); L(df.outputs[0], lt.inputs[0]); lt.inputs[1].default_value = -.05; lt.inputs[2].default_value = .035; cw = N('MixRGB'); L(lt.outputs[0], cw.inputs[0]); cw.inputs[1].default_value = (*lin(c2), 1); cw.inputs[2].default_value = (*lin(c1), 1); mx = N('MixRGB'); L(mv.outputs[0], mx.inputs[0]); L(r.outputs[0], mx.inputs[1]); L(cw.outputs[0], mx.inputs[2]); L(mx.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = k; w.cycles.sampling_method = 'MANUAL'; w.cycles.sample_map_resolution = 256
    l = bpy.data.lights.new('surya', 'SUN'); l.angle = math.radians(sd); l.energy = em; l.color = lin(cm); o = bpy.data.objects.new('surya', l); bpy.context.scene.collection.objects.link(o); o.rotation_euler = Vector(ar).to_track_quat('Z', 'Y').to_euler(); o.visible_glossy = False
def cahaya_set(suas):
    langit(suas); g = N_[suas]; W = lambda a, b: a+(b-a)*g
    for z, p in ((5.9, W(1250, 1000)), (14.0, W(800, 1000))): _lampu('AREA', (-2.5, Y0+7, z), (-2.5, Y0+7, 0), p, '#FFF8EE' if suas == 'siang' else '#FFE6C6', 33, 11)
    for i, (x, y, *_) in PODIUM.items(): _lampu('SPOT', (x-1.4, y-1.9, 6.0), (x, y, 1.5), W(420, 420), '#FFF0DA', .12, sudut=1.3)
    _lampu('AREA', (-1.2, YB-1.2, 5.6), (-1.2, YB-2.6, 1), 120, '#FFE2B8', 5, .6)
    if g:
        _lampu('AREA', (8, 17, 5.9), (8, 17, 0), 750*g, '#FFD9A6', 11, 9); _lampu('AREA', (-6, 5, 7.5), (-6, 23, 6), 500*g, '#FFDDB4', 26, 1.5)
        for x in (-31, -27, -23): _lampu('SPOT', (x, DY0-1.6, 3.2), (x, DY0, 11), 900*g, '#FFC98A', .1, sudut=1.1)
        for x in (-17, -11, -5, 1, 7, 13): _lampu('SPOT', (x, Y0-3.4, 14.0), (x, Y0-1.5, 17.4), 420*g, '#FFD7A4', .15, sudut=1.5)
        for x in (-31, 0, 31): [_lampu('SPOT', (x-.0, -.7+q*2.5, 9.4), (x, -.7+q*3.4, 0), 2600*g, '#FFC27A', .2, sudut=2.2) for q in (-1, 1)]
def mutu(spp=18, akhir=False):
    """pengaturan render + warna. akhir=True untuk gambar diam"""
    s = bpy.context.scene; s.render.engine = 'CYCLES'; c = s.cycles; c.device = 'CPU'; c.samples = spp; c.use_adaptive_sampling = True; c.adaptive_threshold = .015 if akhir else .03; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.denoising_prefilter = 'ACCURATE'; c.denoising_quality = 'HIGH' if akhir else 'BALANCED'
    c.max_bounces = 5; c.diffuse_bounces = 3 if akhir else 2; c.glossy_bounces = 3 if akhir else 2; c.transmission_bounces = 3; c.transparent_max_bounces = 14; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4; c.sample_clamp_direct = 0; c.use_light_tree = True; s.render.use_persistent_data = False
    v = s.view_settings; v.view_transform = 'Khronos PBR Neutral'; v.look = 'None'; v.exposure = dict(pagi=-.02, siang=-.05, sore=.0, malam=.45)[SET['suas']]; v.gamma = 1
GRADE = {k: f"curves=master='{m}',eq=saturation={s},colorbalance={b},unsharp=3:3:0.35:3:3:0" for k, (m, s, b) in dict(
    siang=('0/0 0.12/0.105 0.30/0.29 0.55/0.575 0.80/0.835 1/0.995', 1.05, 'rs=0:bs=0:rh=0.01:bh=-0.005'), pagi=('0/0 0.12/0.085 0.30/0.265 0.55/0.57 0.80/0.845 1/0.995', 1.06, 'rs=-0.05:bs=0.06:rh=0:bh=0.01'), sore=('0/0 0.12/0.085 0.30/0.27 0.55/0.575 0.80/0.84 1/0.99', 1.08, 'rs=-0.03:bs=0.05:rh=0.02:bh=-0.02'), malam=('0/0.004 0.10/0.085 0.30/0.285 0.55/0.58 0.80/0.84 1/0.985', 1.08, 'rs=-0.02:bs=0.01:rh=0.01:bh=-0.01')).items()}

# ================================================================ antarmuka
def _bangun(jenis, suas, mobil, isi, atap, kota_, seberang, heli=None):
    for k in [k for k in SET if k not in ('nol', 'suas', 'akar', 'grup')]: del SET[k]
    _b.clear(); SET.update(nol=NOL[jenis], suas=suas, grup={}); o = SET['nol']; A = bpy.data.objects.new('dealer', None); bpy.context.scene.collection.objects.link(A); A.scale = (K,)*3; A.location = [-q*K for q in o]; SET['akar'] = A
    T, G, F = gedung(); T.jadi('muka.kaca'); G.jadi('muka'); F.jadi('badan'); halaman(mobil); jalan(); dalam(isi); kota_ and kota(seberang); atap and stok((28, 36) if heli == 'atap' else ()); heli and helipad(heli); cahaya_set(suas); mutu(); bpy.context.view_layer.update(); return A
def muka(suas='siang', mobil=True, isi=(1, 2, 3, 4, 5), atap=True, kota=True, seberang=False, heli=None):
    """bagian luar; (0,0,0) = tokoh di halaman. Panggil reset() lebih dulu."""
    return _bangun('muka', suas, mobil, isi, atap, kota, seberang, heli)
def showroom(suas='siang', mobil=True, isi=(1, 2, 3, 4, 5), atap=False, kota=True, depan=False):
    """bagian dalam; (0,0,0) = tokoh di lantai showroom. depan=False: kaca, kusen, dan benda halaman tidak terlihat kamera (kamera boleh mundur ke luar gedung);
    depan=True bila kamera berada di dalam dan melihat ke jalan."""
    A = _bangun('showroom', suas, mobil, isi, atap, kota, True)
    if not depan:
        for g in ('muka', 'halaman', 'jalan', 'mobil', 'kota', 'seberang'): [setattr(o, 'visible_camera', False) for o in SET['grup'].get(g, [])]
    return A
def bidik(dari, ke_, lensa=24):
    """kamera dari meter denah"""
    if not bpy.context.scene.camera: camera((0, 0, 0), 10, 0, 10, lensa)
    c = bpy.context.scene.camera; c.data.lens = lensa; c.data.dof.use_dof = False; c.data.clip_start = .1; c.data.clip_end = 4000; a, b = ke(*dari), ke(*ke_); c.location = a; c.rotation_euler = (b-a).to_track_quat('-Z', 'Y').to_euler(); return c

# ================================================================ gambar contoh
def dio_(p, rot=0, **k):
    from tokoh import Tokoh; D = Tokoh('dio', p, rot, 1.5); q = dict(ka=(.62, -.20, 1.48), siku_ka=(1, .1, -.55), bentuk_ka='buka', jempol_ka=(-1, 0, 0), ki=(-.34, -.05, .69), siku_ki=(-1, .3, -.3), mata='buka', mulut='tawa', naik=1, kepala_rot=(-3, 0, -5)); q.update(k); D.pose(**q); return D
def lalu_lintas(): pajang('sigra', '#EEF1F4', 4.0, 2.0, 0, 0); pajang('rocky', '#EDB81C', 9.5, -3.6, 0, pi)
def g_siang(): muka('siang'); dio_(titik('dio')); lalu_lintas(); bidik((23.5, -13, 5.4), (.6, 24, 9.0), 19.5)
def g_malam(): muka('malam'); dio_(titik('dio')); lalu_lintas(); bidik((23.5, -13, 5.4), (.6, 24, 9.0), 19.5)
def g_pagi(): muka('pagi', heli='halaman'); dio_(titik('barisan1'), -20); bidik((7.5, -8.5, 6.2), (-4.6, 22, 7.6), 23)
def g_heliatap(): muka('pagi', heli='atap', seberang=True); bidik((-15, -12, 36), (-1.5, 33, 15), 24)
def g_drone(): muka('siang', seberang=True); lalu_lintas(); bidik((-20, -34, 43), (-.5, 32, 5.5), 24)
def g_dalam(): showroom('siang', depan=True); dio_(ke(3.9, Y0+5.3, .92), 52); bidik((9.2, Y0+2.3, 2.5), (-4.5, Y0+9.6, 2.9), 20.5)
def g_dio():
    from mobil_sigra import sigra
    muka('siang'); dio_(titik('dio'), 34); sigra(ke(-7.4, 15.3), -92, K, steer=-14, lights=1.5, plate='SIGRA'); camera((-2.0, -.6, 5.15), 20.5, 40, 4, 41)
if __name__ == '__main__':
    if sys.argv[1] == '_unit': _buat_unit(sys.argv[2], int(sys.argv[3])); sys.exit()
    import subprocess, time; d = os.path.abspath(sys.argv[1]); w = int(sys.argv[3]) if len(sys.argv) > 3 else 1080; spp = int(sys.argv[4]) if len(sys.argv) > 4 else 128; os.makedirs(d, exist_ok=True)
    for n in sys.argv[2].split(','):
        reset(); t = time.time(); globals()['g_'+n](); mutu(spp, w >= 1000); s = bpy.context.scene; s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = w, round(w*16/9), 100; s.render.image_settings.file_format = 'PNG'; f = f'{d}/raw_{n}.png'; s.render.filepath = f; t1 = time.time(); bpy.ops.render.render(write_still=True); print(f'{n}: bangun {t1-t:.1f} dtk, render {time.time()-t1:.1f} dtk, objek {len(bpy.data.objects)}', flush=True)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f, '-vf', GRADE[SET['suas']], '-frames:v', '1', f'{d}/{n}.png'], check=True)
