"""Drone POV Astra Daihatsu Klandasan - kota 3D (Blender bpy, Cycles CPU).
python scene.py still <detik,detik..> <folder> [skala%] [spp]
python scene.py anim <f0> <f1> <folder> [skala%] [spp] [langkah] [offset]
"""
import bpy, sys, os, math, json, random, numpy as np
from mathutils import Vector, Matrix
HERE = os.path.dirname(os.path.abspath(__file__)); TEX = HERE + "/tex/"
sys.path.insert(0, HERE); from camera import FPS, NF, DUR, cam_at, night_at, level, NYALA, STOPS
rnd = random.Random(11)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; COL = sc.collection
bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'

# ================= material =================
SUN = Vector((-.80, -.50, .33)).normalized()
_img = {}
def img(n, nc=False):
    k = (n, nc)
    if k not in _img:
        i = bpy.data.images.load(TEX + n + (".jpg" if n.startswith("sky_") else ".png"), check_existing=False)
        if nc: i.colorspace_settings.name = "Non-Color"
        _img[k] = i
    return _img[k]
NG = bpy.data.node_groups.new("Night", "ShaderNodeTree")
NG.interface.new_socket("n", in_out='OUTPUT', socket_type='NodeSocketFloat')
_v = NG.nodes.new("ShaderNodeValue"); _o = NG.nodes.new("NodeGroupOutput"); NG.links.new(_v.outputs[0], _o.inputs[0])
NIGHT = _v.outputs[0]

LV = {}   # kekuatan lampu tiap kelompok (menyala bertahap saat senja); dianimasikan bersama kamera
for k_ in NYALA:
    g_ = bpy.data.node_groups.new("Lv_"+k_, "ShaderNodeTree"); g_.interface.new_socket("n", in_out='OUTPUT', socket_type='NodeSocketFloat')
    q_ = g_.nodes.new("ShaderNodeValue"); g_.links.new(q_.outputs[0], g_.nodes.new("NodeGroupOutput").inputs[0]); LV[k_] = (g_, q_.outputs[0])
KEL = dict(gblock='glass', logo='papan', red='papan', led='fasad', sorotluar='fasad', sorotdinding='fasad', dayak='fasad', lamp='ruang', sorot='ruang', interior='ruang')
class M:
    """pembungkus node kecil"""
    def __init__(s, name):
        s.m = bpy.data.materials.new(name); s.m.use_nodes = True; s.t = s.m.node_tree; s.t.nodes.clear()
    def n(s, typ, **kw):
        x = s.t.nodes.new(typ)
        for k, v in kw.items(): setattr(x, k, v)
        return x
    def l(s, a, b): s.t.links.new(a, b)
    def math(s, op, a, b=None, c=None):
        x = s.n("ShaderNodeMath", operation=op)
        for i, v in enumerate((a, b, c)):
            if v is None: continue
            if isinstance(v, (int, float)): x.inputs[i].default_value = v
            else: s.l(v, x.inputs[i])
        return x.outputs[0]
    def mixc(s, f, a, b, mode='MIX'):
        x = s.n("ShaderNodeMix", data_type='RGBA', blend_type=mode)
        for i, v in ((0, f), (6, a), (7, b)):
            if isinstance(v, (int, float)): x.inputs[i].default_value = v
            elif isinstance(v, (tuple, list)): x.inputs[i].default_value = (*v[:3], 1)
            else: s.l(v, x.inputs[i])
        return x.outputs[2]
    def night(s):
        g = s.n("ShaderNodeGroup"); g.node_tree = NG; return g.outputs[0]
    def lev(s, v):
        k = KEL.get(s.m.name)
        if not k: return v
        g = s.n("ShaderNodeGroup"); g.node_tree = LV[k][0]; return s.math('MULTIPLY', v, g.outputs[0])
    def tex(s, name, scale=1, nc=False):
        uv = s.n("ShaderNodeUVMap").outputs[0]; mp = s.n("ShaderNodeMapping")
        sc_ = scale if isinstance(scale, tuple) else (scale, scale); mp.inputs[3].default_value = (*sc_, 1); s.l(uv, mp.inputs[0])
        t = s.n("ShaderNodeTexImage"); t.image = img(name, nc); s.l(mp.outputs[0], t.inputs[0]); return t
    def lampu(s, sh, c, kuat=1.):   # cahaya lampu jalan & toko saat senja: warna permukaan x terang menurut letak (berpola per tiang, pudar ke atas & menjauh dari jalan)
        x = s.n("ShaderNodeSeparateXYZ"); s.l(s.n("ShaderNodeNewGeometry").outputs[0], x.inputs[0]); X,Y,Z = x.outputs; E = lambda v: s.math('EXPONENT', s.math('MULTIPLY', v, -1)); sq = lambda v: s.math('MULTIPLY', v, v)
        dx = s.math('SUBTRACT', s.math('PINGPONG', s.math('ADD', X, 3.5+950), 9.5), 0); tiang = s.math('ADD', .35, s.math('MULTIPLY', E(s.math('DIVIDE', sq(dx), 34)), .65))
        jauh = s.math('MAXIMUM', s.math('SUBTRACT', s.math('ABSOLUTE', s.math('ADD', Y, .7)), 7), 0); a = s.math('MULTIPLY', s.math('MULTIPLY', tiang, E(s.math('DIVIDE', jauh, 26))), E(s.math('DIVIDE', s.math('MAXIMUM', Z, 0), 7.5)))
        e = s.n("ShaderNodeEmission"); s.l(s.mixc(1, c, (1,.66,.36), 'MULTIPLY'), e.inputs[0]); s.l(s.math('MULTIPLY', s.math('MULTIPLY', a, s.night()), kuat), e.inputs[1])
        ad = s.n("ShaderNodeAddShader"); s.l(sh, ad.inputs[0]); s.l(e.outputs[0], ad.inputs[1]); return ad.outputs[0]
    def finish(s, sh, fog=True):
        out = s.n("ShaderNodeOutputMaterial")
        if fog:   # udara jernih: kebiruan tipis hanya di kejauhan (sinar kamera)
            lp = s.n("ShaderNodeLightPath"); d = s.math('DIVIDE', lp.outputs['Ray Length'], 2300.)
            f = s.math('SUBTRACT', 1, s.math('EXPONENT', s.math('MULTIPLY', s.math('POWER', d, 1.35), -1)))
            f = s.math('MULTIPLY', s.math('MULTIPLY', f, .50), lp.outputs['Is Camera Ray'])
            em = s.n("ShaderNodeEmission"); s.l(s.mixc(s.night(), (.80, .87, .96), (.60, .36, .32)), em.inputs[0])
            mx = s.n("ShaderNodeMixShader"); s.l(f, mx.inputs[0]); s.l(sh, mx.inputs[1]); s.l(em.outputs[0], mx.inputs[2]); sh = mx.outputs[0]
        s.l(sh, out.inputs[0]); return s.m

def mat(name, col=(.8,.8,.8), rough=.6, metal=0, tex=None, ts=1, vcol=False, objcol=False, etex=None, em=0, ecol=(1,.8,.55),
        ealways=0, rvar=0, kotor=0, bump=None, bs=.3, spec=.5, coat=0):
    s = M(name); b = s.n("ShaderNodeBsdfPrincipled"); c = None
    if tex: c = s.tex(tex, ts).outputs[0]; c = s.mixc(1, c, col, 'MULTIPLY')
    if vcol:
        a = s.n("ShaderNodeVertexColor", layer_name="Col").outputs[0]; c = s.mixc(1, c or col, a, 'MULTIPLY')
    if objcol: c = s.n("ShaderNodeObjectInfo").outputs[1]
    if kotor:   # bekas air hujan memanjang ke bawah + lumut di kaki
        g_=s.n("ShaderNodeNewGeometry").outputs[0]; k_=[]
        for sc_,lo,hi in (((1.3,1.3,.10),.46,.74),((.35,.35,.30),.40,.75)):
            mp=s.n("ShaderNodeMapping"); mp.inputs[3].default_value=sc_; s.l(g_,mp.inputs[0]); nz=s.n("ShaderNodeTexNoise"); nz.inputs['Scale'].default_value=1; nz.inputs['Detail'].default_value=4; s.l(mp.outputs[0],nz.inputs[0])
            r=s.n("ShaderNodeMapRange"); s.l(nz.outputs[0],r.inputs[0]); r.inputs[1].default_value=lo; r.inputs[2].default_value=hi; r.inputs[3].default_value=0; r.inputs[4].default_value=kotor; k_.append(r.outputs[0])
        c=s.mixc(s.math('MAXIMUM',*k_),c or col,s.mixc(1,c or col,(.42,.38,.31),'MULTIPLY'))
    if c: s.l(c, b.inputs['Base Color'])
    else: b.inputs['Base Color'].default_value = (*col, 1)
    b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    b.inputs['Specular IOR Level'].default_value = spec; b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .05
    if rvar:  # genangan/bekas hujan
        nz = s.n("ShaderNodeTexNoise"); nz.inputs['Scale'].default_value = .09; nz.inputs['Detail'].default_value = 3
        g = s.n("ShaderNodeNewGeometry"); s.l(g.outputs[0], nz.inputs[0])
        r = s.n("ShaderNodeMapRange"); s.l(nz.outputs[0], r.inputs[0])
        for i, v in ((1, .50), (2, .56), (3, rough), (4, rvar)): r.inputs[i].default_value = v
        s.l(r.outputs[0], b.inputs['Roughness'])
    if bump:
        t = s.tex(bump, ts, True); bp = s.n("ShaderNodeBump"); bp.inputs['Strength'].default_value = bs; bp.inputs['Distance'].default_value = .05
        s.l(t.outputs[0], bp.inputs['Height']); s.l(bp.outputs[0], b.inputs['Normal'])
    if em or ealways:
        if etex: s.l(s.tex(etex, ts).outputs[0], b.inputs['Emission Color'])
        else: b.inputs['Emission Color'].default_value = (*ecol, 1)
        s.l(s.lev(s.math('ADD', s.math('MULTIPLY', s.night(), em), ealways)), b.inputs['Emission Strength'])
    sh = b.outputs[0]
    if vcol or name in ('paving','yard','concrete','paint','black','yellow','soil','plinth','tambal','redm','wallo','deck','atapputih','halaman'): sh = s.lampu(sh, c or col, .45 if name=='halaman' else 1.1)
    return s.finish(sh)

def glass_mat(name, tint, opac, em=0):
    s = M(name); g = s.n("ShaderNodeBsdfGlossy"); g.inputs[0].default_value = (.95, .97, 1, 1); g.inputs[1].default_value = .03
    tr = s.n("ShaderNodeBsdfTransparent"); tr.inputs[0].default_value = (*tint, 1)
    fr = s.n("ShaderNodeLayerWeight"); fr.inputs[0].default_value = .35
    f = s.math('ADD', s.math('MULTIPLY', fr.outputs[0], .8), opac)
    lp = s.n("ShaderNodeLightPath"); f = s.math('MULTIPLY', f, s.math('SUBTRACT', 1, lp.outputs['Is Shadow Ray']))
    m = s.n("ShaderNodeMixShader"); s.l(f, m.inputs[0]); s.l(tr.outputs[0], m.inputs[1]); s.l(g.outputs[0], m.inputs[2])
    return s.finish(m.outputs[0], fog=False)

MT = dict(
 wall=mat("wall", (1,1,1), .75, vcol=True, kotor=.62), house=mat("house", (1,1,1), .8, tex="house", ts=1/24, vcol=True, etex="house_e", em=5, kotor=.6),
 roof=mat("roof", (1,1,1), .75, tex="roof", ts=.5, vcol=True, bump="roof", bs=.5),
 tower1=mat("tower1", (1,1,1), .6, tex="tower1", ts=1/56, vcol=True, etex="tower1_e", em=2.4),
 tower2=mat("tower2", (1,1,1), .35, tex="tower2", ts=1/56, vcol=True, etex="tower2_e", em=2.4),
 asphalt=None, paint=mat("paint", (.82,.82,.80), .6),
 black=mat("black", (.03,.03,.032), .5), yellow=mat("yellow", (.85,.52,.05), .7),
 paving=mat("paving", (.62,.56,.52), .8, tex="paving", ts=.42), yard=mat("yard", (.58,.55,.52), .30, tex="paving", ts=.42, rvar=.03, spec=1, bump="paving", bs=.12),
 halaman=mat("halaman", (.56,.585,.62), .14, spec=.8), nat=mat("nat", (.30,.31,.33), .5), deck=mat("deck", (.44,.36,.30), .7), atapputih=mat("atapputih", (.86,.87,.88), .42), garis=mat("garis", (.20,.21,.23), .6), concrete=mat("concrete", (1.0,.97,.92), .8, tex="asphalt", ts=1/12, kotor=.75),
 ground=mat("ground", (.36,.37,.26), .95), grass=mat("grass", (.30,.56,.10), .95, tex="asphalt", ts=.2), sand=mat("sand", (.95,.88,.75), .95, tex="sand", ts=.05),
 white=mat("white", (.88,.89,.90), .28), red=mat("red", (.72,.025,.055), .32, em=.55, ecol=(.8,.03,.06)),
 plinth=mat("plinth", (.075,.078,.082), .35), dark=mat("dark", (.05,.055,.06), .4), mesh=mat("mesh", (.09,.095,.10), .5),
 gblock=mat("gblock", (1,1,1), .14, tex="glassblock", ts=.27, bump="glassblock_h", bs=.35, etex="glassblock_e", em=6.6, ealways=.9),
 dayak=None, winglass=mat("winglass", (.05,.065,.08), .08, em=.22, spec=.8), winlit=mat("winlit", (.25,.18,.10), .2, em=3.1, ealways=.75),
 glass=glass_mat("glass", (.74,.84,.86), .10), interior=mat("interior", (.80,.79,.77), .5, em=.30, ealways=.03, ecol=(1,.88,.72)), plafon=mat("plafon", (.115,.115,.12), .55),
 floor=mat("floor", (.60,.57,.53), .05, spec=.8), lamp=mat("lamp", (1,1,1), .5, em=16, ealways=5, ecol=(1,.9,.75)),
 signs=mat("signs", (1,1,1), .5, tex="signs", etex="signs", em=.9), bark=mat("bark", (.16,.10,.065), .9),
 leaf=mat("leaf", (1,1,1), .6, vcol=True), carpaint=mat("carpaint", rough=.28, objcol=True, coat=1), carglass=mat("carglass", (.015,.02,.025), .04, spec=.9),
 tyre=mat("tyre", (.02,.02,.02), .8), rim=mat("rim", (.6,.6,.62), .3, metal=.9), tail=mat("tail", (.5,.01,.01), .3, em=5, ealways=3, ecol=(1,.04,.02)),
 head=mat("head", (.9,.9,.9), .15, em=9, ealways=6, ecol=(1,.92,.78)), cloth=mat("cloth", rough=.8, objcol=True), skin=mat("skin", (.42,.24,.15), .6),
 pants=mat("pants", (.04,.05,.09), .8), tank=mat("tank", (.85,.45,.06), .5), tankr=mat("tankr", (.50,.06,.05), .5), green=mat("green", (.04,.34,.24), .5), soil=mat("soil", (.16,.20,.07), .95),
 redm=mat("redm", (.45,.06,.05), .5), wallo=mat("wallo", (.86,.40,.035), .55), lace0=mat("lace0", (.42,.44,.46), .6), pool=mat("pool", (.03,.42,.62), .25), gpark=mat("gpark", (1,1,1), .5, tex="gpark", etex="gpark", em=.5))
def rumput_mat():   # rumput median: helai & bercak warna, tidak polos
    s=M('soil'); b=s.n("ShaderNodeBsdfPrincipled"); g=s.n("ShaderNodeNewGeometry").outputs[0]
    def nz(sk,det): n=s.n("ShaderNodeTexNoise"); n.inputs['Scale'].default_value=sk; n.inputs['Detail'].default_value=det; s.l(g,n.inputs['Vector']); r=s.n("ShaderNodeMapRange"); s.l(n.outputs[0],r.inputs[0]); r.inputs[1].default_value=.34; r.inputs[2].default_value=.66; return r.outputs[0]
    h=nz(26,4); c=s.mixc(h,(.030,.075,.012),(.17,.30,.055)); c=s.mixc(s.math('MULTIPLY',nz(1.1,3),.45),c,(.20,.19,.07)); s.l(c,b.inputs['Base Color']); b.inputs['Roughness'].default_value=.9
    bp=s.n("ShaderNodeBump"); bp.inputs['Strength'].default_value=.9; bp.inputs['Distance'].default_value=.06; s.l(h,bp.inputs['Height']); s.l(bp.outputs[0],b.inputs['Normal']); return s.finish(s.lampu(b.outputs[0],c,1.1))
MT['soil']=rumput_mat()
def tanah_mat():   # tanah kota & bukit: rumput, semak, dan tanah terbuka bercampur
    s=M('ground'); b=s.n("ShaderNodeBsdfPrincipled"); g=s.n("ShaderNodeNewGeometry").outputs[0]
    def nz(sk,det,a,z): n=s.n("ShaderNodeTexNoise"); n.inputs['Scale'].default_value=sk; n.inputs['Detail'].default_value=det; s.l(g,n.inputs['Vector']); r=s.n("ShaderNodeMapRange"); s.l(n.outputs[0],r.inputs[0]); r.inputs[1].default_value=a; r.inputs[2].default_value=z; return r.outputs[0]
    c=s.mixc(nz(.9,7,.32,.68),(.035,.075,.014),(.15,.24,.055)); c=s.mixc(s.math('MULTIPLY',nz(.045,6,.50,.66),.85),c,(.36,.29,.19)); c=s.mixc(s.math('MULTIPLY',nz(.22,6,.52,.62),.75),c,(.030,.065,.015))
    c=s.mixc(s.math('MULTIPLY',nz(5.5,5,.40,.60),.65),s.mixc(1,c,(.38,.42,.32),'MULTIPLY'),s.mixc(1,c,(1.35,1.3,1.15),'MULTIPLY'))      # helai & semak kecil
    s.l(c,b.inputs['Base Color']); b.inputs['Roughness'].default_value=.95; return s.finish(s.lampu(b.outputs[0],c,1.1))
MT['ground']=tanah_mat()
MT['kayu0']=mat('kayu0',(.22,.12,.06),.6); MT['ac']=mat('ac',(.72,.72,.70),.5); MT['logam0']=mat('logam0',(.45,.45,.46),.5)
def logo_mat():
    s = M("logo"); t = s.tex("logo"); b = s.n("ShaderNodeBsdfPrincipled"); s.l(t.outputs[0], b.inputs['Base Color']); s.l(t.outputs[0], b.inputs['Emission Color'])
    s.l(s.lev(s.math('ADD', s.math('MULTIPLY', s.night(), 3.2), .12)), b.inputs['Emission Strength'])
    tr = s.n("ShaderNodeBsdfTransparent"); m = s.n("ShaderNodeMixShader"); s.l(t.outputs[1], m.inputs[0]); s.l(tr.outputs[0], m.inputs[1]); s.l(b.outputs[0], m.inputs[2]); return s.finish(m.outputs[0], False)
MT['logo'] = logo_mat()
def pendar_mat(name, col, siang, malam):   # sorot lampu lembut (UV 0..1, terang di v=1, melebar ke bawah); ditambahkan ke permukaan di belakangnya
    s = M(name); uv = s.n("ShaderNodeSeparateXYZ"); s.l(s.n("ShaderNodeUVMap").outputs[0], uv.inputs[0]); u = s.math('ABSOLUTE', s.math('SUBTRACT', s.math('MULTIPLY', uv.outputs[0], 2), 1)); d = s.math('SUBTRACT', 1, uv.outputs[1])
    lebar = s.math('ADD', .42, s.math('MULTIPLY', s.math('POWER', d, .7), .58)); q = s.math('DIVIDE', u, lebar); a = s.math('MAXIMUM', s.math('SUBTRACT', 1, s.math('MULTIPLY', q, q)), 0); a = s.math('MULTIPLY', s.math('POWER', a, 1.8), s.math('POWER', s.math('MAXIMUM', uv.outputs[1], 0), 1.6))
    a = s.math('MULTIPLY', a, s.math('ADD', siang, s.math('MULTIPLY', s.night(), malam-siang))); e = s.n("ShaderNodeEmission"); e.inputs[0].default_value = (*col, 1); s.l(s.lev(a), e.inputs[1])
    ad = s.n("ShaderNodeAddShader"); s.l(s.n("ShaderNodeBsdfTransparent").outputs[0], ad.inputs[0]); s.l(e.outputs[0], ad.inputs[1]); return s.finish(ad.outputs[0], False)
MT['sorot'] = pendar_mat('sorot', (1,.66,.34), 1.5, 1.3); MT['sorotluar'] = pendar_mat('sorotluar', (1,.66,.34), .75, 1.5)
MT['sorotdinding'] = pendar_mat('sorotdinding', (1,.66,.34), 1.1, 1.3)
MT['led'] = mat('led', (1,.9,.75), .5, em=6, ealways=10, ecol=(1,.72,.40))
def dayak_mat():   # panel putih berlubang motif
    s = M("dayak"); t = s.tex("dayak", nc=True); b = s.n("ShaderNodeBsdfPrincipled"); b.inputs['Base Color'].default_value = (.92,.92,.90,1); b.inputs['Roughness'].default_value = .45
    b.inputs['Emission Color'].default_value = (1,.86,.66,1); s.l(s.lev(s.math('MULTIPLY', s.night(), .9)), b.inputs['Emission Strength'])
    tr = s.n("ShaderNodeBsdfTransparent"); m = s.n("ShaderNodeMixShader"); s.l(t.outputs[0], m.inputs[0]); s.l(tr.outputs[0], m.inputs[1]); s.l(b.outputs[0], m.inputs[2]); return s.finish(m.outputs[0], False)
MT['dayak'] = dayak_mat()
def waktu(s):   # detik berjalan, untuk ombak
    o = s.n("ShaderNodeValue").outputs[0]; o.driver_add('default_value').driver.expression = f'(frame-1)/{FPS}'; return o
def sea_mat():   # ombak berjalan ke pantai: warna, pantulan, dan buih ikut bergerak
    s = M("sea"); b = s.n("ShaderNodeBsdfPrincipled"); T = waktu(s); g = s.n("ShaderNodeNewGeometry").outputs[0]
    def omb(scale, det, vx, vy, st, w):   # noise 4D yang hanyut
        cb = s.n("ShaderNodeCombineXYZ"); s.l(s.math('MULTIPLY',T,-vx),cb.inputs[0]); s.l(s.math('MULTIPLY',T,-vy),cb.inputs[1])
        ad = s.n("ShaderNodeVectorMath",operation='ADD'); s.l(g,ad.inputs[0]); s.l(cb.outputs[0],ad.inputs[1]); mp = s.n("ShaderNodeMapping"); mp.inputs[3].default_value=(st,1,1); s.l(ad.outputs[0],mp.inputs[0])
        n = s.n("ShaderNodeTexNoise",noise_dimensions='4D'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=det; s.l(mp.outputs[0],n.inputs['Vector']); s.l(s.math('MULTIPLY',T,w),n.inputs['W']); return n.outputs[0]
    def rmp(x,a,c): r = s.n("ShaderNodeMapRange",interpolation_type='SMOOTHSTEP'); s.l(x,r.inputs[0]); r.inputs[1].default_value=a; r.inputs[2].default_value=c; return r.outputs[0]
    A = omb(.13,3,1.0,3.2,.42,.22); B = omb(.42,4,-.6,2.2,.55,.5); H_ = s.math('ADD',s.math('MULTIPLY',A,.62),s.math('MULTIPLY',B,.38)); D_ = omb(.018,2,.3,.4,1,.02)
    c = s.mixc(rmp(D_,.35,.65),(.006,.085,.19),(.012,.17,.25)); c = s.mixc(rmp(H_,.44,.62),c,(.05,.36,.42)); bu = s.math('MULTIPLY',rmp(H_,.605,.66),rmp(omb(1.6,3,0,1.5,.8,.8),.42,.60)); c = s.mixc(s.math('MULTIPLY',bu,.85),c,(.86,.93,.95)); s.l(c,b.inputs['Base Color'])
    s.l(s.math('ADD',.10,s.math('MULTIPLY',bu,.5)),b.inputs['Roughness'])
    bp = s.n("ShaderNodeBump"); bp.inputs['Strength'].default_value=.75; bp.inputs['Distance'].default_value=2.2; s.l(H_,bp.inputs['Height']); s.l(bp.outputs[0],b.inputs['Normal']); return s.finish(b.outputs[0])
def buih_mat(nama, pantai):   # buih: UV y = meter dari turap (pantai) / 0..1 di belakang perahu (jejak)
    s = M(nama); T = waktu(s); uv = s.n("ShaderNodeSeparateXYZ"); s.l(s.n("ShaderNodeUVMap").outputs[0],uv.inputs[0]); X,Y = uv.outputs[0],uv.outputs[1]; g = s.n("ShaderNodeNewGeometry").outputs[0]
    n = s.n("ShaderNodeTexNoise",noise_dimensions='4D'); n.inputs['Scale'].default_value=.9 if pantai else 1.3; n.inputs['Detail'].default_value=4; s.l(g,n.inputs['Vector']); s.l(s.math('MULTIPLY',T,.7),n.inputs['W'])
    def rmp(x,a,c): r = s.n("ShaderNodeMapRange",interpolation_type='SMOOTHSTEP'); s.l(x,r.inputs[0]); r.inputs[1].default_value=a; r.inputs[2].default_value=c; return r.outputs[0]
    if pantai:
        l = s.n("ShaderNodeTexNoise"); l.inputs['Scale'].default_value=.07; s.l(g,l.inputs['Vector'])
        q = s.math('ADD',s.math('ADD',s.math('MULTIPLY',Y,.95),s.math('MULTIPLY',T,1.7)),s.math('MULTIPLY',l.outputs[0],14)); w_ = rmp(s.math('SINE',q),.35,.98)
        f = s.math('MULTIPLY',s.math('MULTIPLY',w_,rmp(n.outputs[0],.36,.56)),s.math('SUBTRACT',1,rmp(Y,5,17))); tepi = s.math('MULTIPLY',s.math('SUBTRACT',1,rmp(Y,.5,2.4)),rmp(n.outputs[0],.30,.5)); f = s.math('MAXIMUM',f,tepi)
    else: f = s.math('MULTIPLY',s.math('MULTIPLY',rmp(n.outputs[0],.36,.55),s.math('SUBTRACT',1,rmp(Y,.15,1))),X)
    d = s.n("ShaderNodeBsdfDiffuse"); d.inputs[0].default_value=(.88,.94,.95,1); tr = s.n("ShaderNodeBsdfTransparent"); m = s.n("ShaderNodeMixShader"); s.l(s.math('MULTIPLY',f,.9),m.inputs[0]); s.l(tr.outputs[0],m.inputs[1]); s.l(d.outputs[0],m.inputs[2]); return s.finish(m.outputs[0],False)
MT['buih'] = buih_mat('buih',True); MT['jejak'] = buih_mat('jejak',False)
MT['sea'] = sea_mat()
def aspal_mat():   # aspal mulus habis hujan: gelap, lembap mengilap, genangan memantulkan gedung & langit
    s=M('asphalt'); b=s.n("ShaderNodeBsdfPrincipled"); g=s.n("ShaderNodeNewGeometry").outputs[0]
    def nz(scale,det,lo,hi,a=0,c=1):
        mp=s.n("ShaderNodeMapping"); mp.inputs[3].default_value=scale; s.l(g,mp.inputs[0]); n=s.n("ShaderNodeTexNoise"); n.inputs['Scale'].default_value=1; n.inputs['Detail'].default_value=det; s.l(mp.outputs[0],n.inputs[0])
        r=s.n("ShaderNodeMapRange",interpolation_type='SMOOTHSTEP'); s.l(n.outputs[0],r.inputs[0])
        for i,v in enumerate((lo,hi,a,c)): r.inputs[i+1].default_value=v
        return r.outputs[0]
    grain=nz((14,14,14),2,.3,.7); trk=nz((.03,.55,1),1,.35,.65); pud=nz((.095,.25,1),3.5,.493,.548); lembap=nz((.06,.13,1),2,.36,.56)
    c=s.mixc(trk,(.050,.051,.055),(.068,.068,.071)); c=s.mixc(s.math('MULTIPLY',grain,.18),c,(.11,.108,.106)); c=s.mixc(s.math('MULTIPLY',lembap,.4),c,(.030,.031,.035)); c=s.mixc(pud,c,(.012,.014,.018)); s.l(c,b.inputs['Base Color'])
    s.l(s.math('ADD',s.math('MULTIPLY',s.math('SUBTRACT',1,pud),s.math('SUBTRACT',.42,s.math('MULTIPLY',lembap,.20))),.015),b.inputs['Roughness']); s.l(s.math('ADD',.55,s.math('MULTIPLY',pud,.45)),b.inputs['Specular IOR Level'])
    bp=s.n("ShaderNodeBump"); s.l(s.math('MULTIPLY',s.math('SUBTRACT',1,pud),.10),bp.inputs['Strength']); bp.inputs['Distance'].default_value=.02; s.l(grain,bp.inputs['Height']); s.l(bp.outputs[0],b.inputs['Normal'])
    gl=s.n("ShaderNodeBsdfGlossy"); gl.inputs[0].default_value=(.92,.95,1,1); gl.inputs[1].default_value=.045; lw=s.n("ShaderNodeLayerWeight"); lw.inputs[0].default_value=.5; f=s.math('MULTIPLY',pud,s.math('ADD',.24,s.math('MULTIPLY',lw.outputs[0],.62))); mx=s.n("ShaderNodeMixShader"); s.l(f,mx.inputs[0]); s.l(s.lampu(b.outputs[0],c,3.2),mx.inputs[1]); s.l(gl.outputs[0],mx.inputs[2])   # cermin genangan
    return s.finish(mx.outputs[0])
MT['asphalt'] = aspal_mat()

# ================= pembangun mesh =================
class Batch:
    def __init__(s): s.d = {}
    def add(s, m, V, F, UV=None, col=(1,1,1)):
        d = s.d.setdefault(m, ([], [], [], [])); o = len(d[0]); d[0].extend(V)
        for i, f in enumerate(F):
            d[1].append([o+k for k in f]); d[2].extend(UV[i] if UV else [(0,0)]*len(f)); d[3].extend([(*col,1)]*len(f))
    def quad(s, m, a, b, c, d, uv=None, col=(1,1,1)):
        if uv is None:
            w = (Vector(b)-Vector(a)).length; h = (Vector(d)-Vector(a)).length; uv = [(0,0),(w,0),(w,h),(0,h)]
        s.add(m, [a,b,c,d], [(0,1,2,3)], [uv], col)
    def box(s, m, x0, x1, y0, y1, z0, z1, col=(1,1,1), top=None, bottom=True):
        P = [(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]
        s.quad(m,P[0],P[1],P[5],P[4],None,col); s.quad(m,P[1],P[2],P[6],P[5],None,col); s.quad(m,P[2],P[3],P[7],P[6],None,col); s.quad(m,P[3],P[0],P[4],P[7],None,col)
        s.quad(top or m,P[4],P[5],P[6],P[7],None,col)
        if bottom: s.quad(m,P[3],P[2],P[1],P[0],None,col)
    def obox(s, m, cx, cy, w, d, z0, z1, a=0, col=(1,1,1), top=None):
        c, q = math.cos(a), math.sin(a); f = lambda x, y, z: (cx+x*c-y*q, cy+x*q+y*c, z); X, Y = w/2, d/2
        p = [f(-X,-Y,z0),f(X,-Y,z0),f(X,Y,z0),f(-X,Y,z0)]; t = [f(-X,-Y,z1),f(X,-Y,z1),f(X,Y,z1),f(-X,Y,z1)]
        for i in range(4): s.quad(m, p[i], p[(i+1)%4], t[(i+1)%4], t[i], None, col)
        s.quad(top or m, *t, None, (1,1,1) if top else col)
    def hip(s, cx, cy, w, d, z, h, a, col, ov=.7):
        c, q = math.cos(a), math.sin(a); f = lambda x, y, z: (cx+x*c-y*q, cy+x*q+y*c, z); X, Y = w/2+ov, d/2+ov; r = max(X-Y, 0)
        A,B,C,D = f(-X,-Y,z),f(X,-Y,z),f(X,Y,z),f(-X,Y,z); E,G = f(-r,0,z+h),f(r,0,z+h); sl = math.hypot(Y,h)
        s.add("roof",[A,B,C,D,E,G],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],[[(0,0),(2*X,0),(X+r,sl),(X-r,sl)]]*2+[[(0,0),(2*Y,0),(Y,sl)]]*2,col)
    def cyl(s, m, cx, cy, r0, r1, z0, z1, n=10, col=(1,1,1), cap=True):
        V = [(cx+r0*math.cos(i*2*math.pi/n), cy+r0*math.sin(i*2*math.pi/n), z0) for i in range(n)]+[(cx+r1*math.cos(i*2*math.pi/n), cy+r1*math.sin(i*2*math.pi/n), z1) for i in range(n)]
        F = [(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
        if cap: F.append(tuple(range(n, 2*n)))
        s.add(m, V, F, None, col)
    def build(s, name, link=True, smooth=()):
        ms = list(s.d); V=[]; F=[]; U=[]; C=[]; I=[]; 
        for k, m in enumerate(ms):
            d = s.d[m]; o = len(V); V += d[0]; F += [[o+i for i in f] for f in d[1]]; U += d[2]; C += d[3]; I += [k]*len(d[1])
        me = bpy.data.meshes.new(name); me.from_pydata(V, [], F)
        me.uv_layers.new(name="UVMap").data.foreach_set("uv", np.array(U, 'f').ravel())
        me.color_attributes.new("Col", 'FLOAT_COLOR', 'CORNER').data.foreach_set("color", np.array(C, 'f').ravel())
        for m in ms: me.materials.append(MT[m])
        me.polygons.foreach_set("material_index", I)
        if smooth: me.polygons.foreach_set("use_smooth", [ms[i] in smooth for i in I])
        me.update()
        ob = bpy.data.objects.new(name, me)
        if link: COL.objects.link(ob)
        return ob
def inst(src, loc, rot=0, scale=1, color=None):
    o = bpy.data.objects.new(src.name+"_i", src.data); o.location = loc; o.rotation_euler = (0,0,rot); o.scale = (scale,)*3 if isinstance(scale,(int,float)) else scale
    if color: o.color = (*color, 1)
    COL.objects.link(o); return o

# ================= aset =================
def car(kind):
    b = Batch(); L, Wd, H = dict(suv=(4.05,1.72,1.64), mpv=(4.3,1.68,1.66), hatch=(3.7,1.66,1.5), pickup=(4.3,1.67,1.86))[kind]; h = L/2
    zs = {'suv':1.0,'mpv':.97,'hatch':.92,'pickup':1.0}[kind]; gc = .24 if kind=='suv' else .18
    def loft(m, st):
        V=[]; n=len(st[0][1])
        for x, ring in st: V += [(x, y, z) for y, z in ring]
        F=[(i*n+j, i*n+(j+1)%n, (i+1)*n+(j+1)%n, (i+1)*n+j) for i in range(len(st)-1) for j in range(n)]+[tuple(range(n)), tuple(range(len(V)-1, len(V)-n-1, -1))]
        b.add(m, V, F)
    def ring(w, z0, z1, r=.13): return [(-w*.95,z0),(-w,z0+.12),(-w,z1-r),(-w*.93,z1),(w*.93,z1),(w,z1-r),(w,z0+.12),(w*.95,z0)]
    w = Wd/2; nose = .82 if kind=='pickup' else zs-.09
    if kind == 'pickup':
        loft('carpaint', [(-h,ring(w,.45,1.12,.05)),(.35,ring(w,.45,1.12,.05))])
        b.box('dark', -h+.06,.30,-w+.06,w-.06,1.0,1.122)
        loft('carpaint', [(.45,ring(w,gc,1.05)),(1.5,ring(w,gc,1.03)),(h-.12,ring(w*.98,gc,.98)),(h,ring(w*.9,.32,.86))]); x = [.45,.5,1.35,1.98]
    else:
        loft('carpaint', [(-h,ring(w*.86,.42,zs-.14)),(-h+.1,ring(w*.96,.3,zs)),(-h+.5,ring(w,gc,zs+.02)),(.6,ring(w,gc,zs)),(1.0,ring(w,gc,zs-.01)),(h-.4,ring(w*.98,gc,nose)),(h-.1,ring(w*.92,.28,nose-.10)),(h,ring(w*.8,.36,nose-.25))])
        x = [-h+.12,-h+.5,.35,1.08] if kind!='mpv' else [-h+.1,-h+.42,.55,1.25]
    # kabin: kaca + atap
    zc = H-.09
    g = lambda wb, wt, zt: [(-wb,zs-.02),(-wt,zt),(wt,zt),(wb,zs-.02)]
    loft('carglass', [(x[0],[(-w*.88,zs-.02),(-w*.86,zs),(w*.86,zs),(w*.88,zs-.02)]),(x[1],g(w*.93,w*.76,zc)),(x[2],g(w*.93,w*.76,zc)),(x[3],[(-w*.9,zs-.02),(-w*.88,zs),(w*.88,zs),(w*.9,zs-.02)])])
    loft('carpaint', [(x[1]-.10,[(-w*.74,zc-.05),(-w*.70,zc),(w*.70,zc),(w*.74,zc-.05)]),(x[1]+.12,[(-w*.79,zc-.05),(-w*.70,H),(w*.70,H),(w*.79,zc-.05)]),(x[2]-.1,[(-w*.79,zc-.05),(-w*.70,H),(w*.70,H),(w*.79,zc-.05)]),(x[2]+.08,[(-w*.74,zc-.06),(-w*.68,zc),(w*.68,zc),(w*.74,zc-.06)])])
    for sy in (-1,1):   # pilar
        for px in ([x[1]+.35, (x[1]+x[2])/2, x[2]-.02] if kind!='pickup' else [x[1]+.1]):
            a=(px-.05,sy*w*.945,zs-.02); c=(px-.05,sy*w*.785,zc-.03); b.add('carpaint' if px<x[1]+.4 else 'black',[a,(px+.07,a[1],a[2]),(px+.05,c[1],c[2]),c],[(0,1,2,3)])
    b.box('black', -h+.3,h-.3,-w*1.005,w*1.005,gc-.02,gc+.11)
    for wx in (-h+.78, h-.80):      # roda
        for sy in (-1,1):
            for m, r, y0, y1 in (('black',.40,w*.7,w*1.012),('tyre',.335,w*.7,w*1.03),('rim',.215,w*.7,w*1.04)):
                n=18; V=[(wx+r*math.cos(i*2*math.pi/n),sy*yy,.335+r*math.sin(i*2*math.pi/n)) for yy in (y0,y1) for i in range(n)]
                b.add(m,V,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n,2*n))])
    zf = nose-.20
    for sy in (-1,1):
        b.box('head', h-.17,h-.035,*sorted((sy*w*.52,sy*w*.87)),zf-.02,zf+.10); b.box('tail', -h-.015,-h+.12,*sorted((sy*w*.60,sy*w*.89)),zs-.36,zs-.12)
        b.box('black', x[3]-.30,x[3]-.12,*sorted((sy*w*.98,sy*w*1.12)),zs,zs+.15)
    b.box('black', h-.1,h+.012,-w*.5,w*.5,.40,zf+.05); b.box('rim', h,h+.02,-.12,.12,zf-.06,zf+.03)
    b.box('white', h,h+.02,-.24,.24,.34,.45); b.box('white', -h-.02,-h,-.24,.24,.55,.67)
    return b.build("car_"+kind, False)
PAINT = [(.86,.87,.88)]*5+[(.55,.56,.58)]*3+[(.03,.03,.035)]*3+[(.55,.02,.03)]*2+[(.03,.09,.25),(.85,.50,.02),(.18,.19,.21),(.30,.10,.03)]
def put_car(x, y, a, z=0, kind=None, col=None):
    return inst(CARS[kind or rnd.choice(['suv','mpv','mpv','hatch','pickup'])], (x,y,z), a, 1, col or rnd.choice(PAINT))

def person_b(b, x=0, y=0, z=0, sit=False):
    if not sit:
        for s in (-.09,.09): b.cyl('pants', x, y+s, .075, .09, z, z+.85, 7)
    b.cyl('cloth', x, y, .15, .20, z+(.8 if not sit else .72), z+1.42, 9); b.cyl('cloth', x, y, .20, .07, z+1.42, z+1.5, 9)
    b.cyl('skin', x, y, .09, .11, z+1.5, z+1.62, 8); b.cyl('black', x, y, .12, .05, z+1.62, z+1.74, 8)
    for s in (-.24,.24): b.box('cloth', x-.05,x+.05,y+s-.045,y+s+.045,z+.9,z+1.42)
b = Batch(); person_b(b); PERSON = b.build("person", False)
b = Batch(); person_b(b, -.1, 0, .05, True); b.cyl('cloth',-.1,0,.15,.13,1.55,1.86,10)
b.box('carpaint',-.75,-.1,-.13,.13,.5,.78); b.box('black',-.62,.12,-.12,.12,.78,.86); b.box('carpaint',.38,.55,-.17,.17,.35,1.0); b.box('dark',-.1,.45,-.1,.1,.3,.42)
b.box('black',.38,.46,-.34,.34,1.0,1.05); b.box('head',.55,.58,-.08,.08,.8,.92); b.box('tail',-.8,-.74,-.09,.09,.62,.73)
for s in (-.15,.15): b.box('pants',-.05,.32,s-.07,s+.07,.42,.82)
for wx in (-.6,.62):
    n=14; b.add('tyre',[(wx+.28*math.cos(i*2*math.pi/n),y,.28+.28*math.sin(i*2*math.pi/n)) for y in (-.05,.05) for i in range(n)],[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n)),tuple(range(n,2*n))])
MOTOR = b.build("motor", False)
exec(compile(open(HERE+"/hidup_aset.py").read(),"hidup_aset.py","exec"))

def tree(seed, h, r, cols, n=9500):
    g = np.random.default_rng(seed); b = Batch(); b.cyl('bark',0,0,.22,.13,0,h*.62,7)
    cl = [(g.normal(0,r*.42),g.normal(0,r*.42),h*.72+g.normal(0,h*.09),r*g.uniform(.42,.68)) for _ in range(9)]
    for c in cl:
        for _ in range(3): pass
        b.add('bark',[(-.05,0,h*.45),(.05,0,h*.45),(c[0],c[1],c[2])],[(0,1,2)])
    for i in range(n):
        c = cl[i%9]; d = g.normal(size=3); d /= np.linalg.norm(d); d[2] = abs(d[2])*.9 if g.random()<.75 else d[2]*.5; p = np.array(c[:3])+d*c[3]*g.uniform(.75,1.05)*np.array([1,1,.72])
        nn = d+g.normal(0,.45,3); nn/=np.linalg.norm(nn); t = np.cross(nn,[.3,.2,1]); t/=np.linalg.norm(t); q=np.cross(nn,t); s=g.uniform(.060,.125)*r/1.9
        col = np.array(cols[g.integers(len(cols))])*g.uniform(.7,1.25)*(.62+.38*(d[2]*.5+.5))
        b.add('leaf',[tuple(p-t*s),tuple(p-q*s*.42),tuple(p+t*s),tuple(p+q*s*.42)],[(0,1,2,3)],None,tuple(col))
    return b.build(f"tree{seed}", False)
GR = [(.07,.19,.03),(.10,.25,.04),(.15,.29,.05)]
TREES = [tree(1,7,2.6,GR),tree(2,6,2.2,GR),tree(3,8.5,3.1,GR,11500),tree(4,6,2.3,[(.80,.52,.04),(.85,.62,.08),(.6,.5,.05)])]
def palm(seed):
    g = random.Random(seed); b = Batch(); h = 8+g.random()*3; lean = g.uniform(.4,1.3)
    for i in range(6): z0,z1=h*i/6,h*(i+1)/6; b.cyl('bark',lean*(i/6)**2,0,.17,.15,z0,z1,7,cap=False)
    for k in range(17):
        a = k*2.4; L = g.uniform(2.6,3.5); up = g.uniform(-.1,.95); P=[]
        for i in range(8): s=i/7; P.append((lean+math.cos(a)*L*s*(1-.15*s), math.sin(a)*L*s*(1-.15*s), h+up*L*s*.9-1.9*s*s*L*.55))
        for i in range(7):
            w=.42*math.sin(math.pi*(i/7*.85+.12)); w2=.42*math.sin(math.pi*((i+1)/7*.85+.12)); nx,ny=-math.sin(a),math.cos(a)
            for sg in (-1,1):
                A,B_=P[i],P[i+1]; b.add('leaf',[A,B_,(B_[0]+sg*nx*w2,B_[1]+sg*ny*w2,B_[2]-w2*.55),(A[0]+sg*nx*w,A[1]+sg*ny*w,A[2]-w*.55)],[(0,1,2,3)],None,(.09+.05*g.random(),.23,.04))
    return b.build(f"palm{seed}", False)
PALMS = [palm(i) for i in range(3)]
RINCI=os.environ.get('RINCI','1')=='1'      # 1 = versi rinci (relief, bahan, orang & pohon realistis); 0 = versi lama
def rinci(f): exec(compile(open(HERE+'/rinci/'+f).read(),f,'exec'),globals())

if RINCI: rinci('bahan.py')
# ================= medan (peta asli) =================
CITY = json.load(open(HERE+"/city.json")); BL = CITY['b']; SH = np.array(CITY['shore'], float)
def shore(x): return float(np.interp(x, SH[:,0], SH[:,1]))
def hgt(x, y):   # perbukitan Balikpapan di belakang
    t = min(max((y-150)/420, 0), 1); t = t*t*(3-2*t)
    return t*(26+17*math.sin(x*.011+1)+13*math.sin(y*.015+x*.006)+8*math.sin(x*.027-y*.01))
W = Batch()
xs = np.concatenate([np.linspace(-1100,-300,33)[:-1],np.arange(-300,300,5.),np.linspace(300,1100,33)]); nx=len(xs); fy=np.concatenate([np.linspace(0,1,6)[:-1],np.linspace(1,2,44)]); ny=len(fy)
V=[]
for t_ in fy:
    for x in xs: y=shore(x)+(100-shore(x))*t_ if t_<=1 else 100+(t_-1)*1250; V.append((x,y,hgt(x,y)-.12))
W.add('ground',V,[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)])
W.quad('sea',(-4000,-4000,-1.6),(4000,-4000,-1.6),(4000,60,-1.6),(-4000,60,-1.6))
for i in range(nx-1):    # turap tepi laut + buih ombak
    p_,q_=xs[i],xs[i+1]; u_,v_=shore(p_),shore(q_); W.quad('buih',(p_,u_-18,-1.55),(q_,v_-18,-1.55),(q_,v_,-1.55),(p_,u_,-1.55),[(0,18),(1,18),(1,0),(0,0)])
    a,c=(xs[i],shore(xs[i])),(xs[i+1],shore(xs[i+1])); W.quad('concrete',(*a,-2),(*c,-2),(*c,.75),(*a,.75)); W.quad('concrete',(*a,.75),(*c,.75),(c[0],c[1]+.5,.75),(a[0],a[1]+.5,.75)); W.quad('concrete',(c[0],c[1]+.5,-.2),(a[0],a[1]+.5,-.2),(a[0],a[1]+.5,.75),(c[0],c[1]+.5,.75))
# Jl. Jenderal Sudirman: dua jalur dipisah median bertanaman
MY0,MY1,N1,S1 = -1.7,.3,7.0,-8.6
W.quad('asphalt',(-620,S1,0),(620,S1,0),(620,N1,0),(-620,N1,0))
for x in range(-450,450,6):
    for y in (3.6,-5.1): W.quad('paint',(x,y-.07,.012),(x+3,y-.07,.012),(x+3,y+.07,.012),(x,y+.07,.012))
for y in (N1-.35,MY1+.35,MY0-.35,S1+.35): W.quad('paint',(-620,y-.06,.012),(620,y-.06,.012),(620,y+.06,.012),(-620,y+.06,.012))
OPEN=[(-7,12),(-126,-119),(104,112)]   # pintu masuk & bukaan median
CROSS=(34,-41,100)
def closed(x,med): return not any(a<x<c for a,c in (OPEN[1:] if med else OPEN)) and not (med and any(c-.6<x<c+4 for c in CROSS))
for i in range(-420,420):
    x=i*1.2; m='white' if i%2 else 'black'
    if closed(x,False): W.box(m,x,x+1.2,N1,N1+.3,0,.24,bottom=False)
    W.box(m,x,x+1.2,S1-.3,S1,0,.24,bottom=False)
    if closed(x,True): W.box(m,x,x+1.2,MY0,MY0+.25,0,.32,bottom=False); W.box(m,x,x+1.2,MY1-.25,MY1,0,.32,bottom=False); W.quad('soil',(x,MY0+.25,.26),(x+1.2,MY0+.25,.26),(x+1.2,MY1-.25,.26),(x,MY1-.25,.26))
W.box('paving',-620,620,N1+.3,10.5,0,.18,bottom=False); W.box('paving',-620,620,-14.2,S1-.3,0,.18,bottom=False)
for yy in (8.8,-10.4): W.quad('yellow',(-620,yy-.17,.187),(620,yy-.17,.187),(620,yy+.17,.187),(-620,yy+.17,.187))
for cx in CROSS:
    for k in range(10): y=S1+.5+k*1.5; W.quad('paint',(cx,y,.014),(cx+3.4,y,.014),(cx+3.4,y+.75,.014),(cx,y+.75,.014))
_urutzebra=0
for r in CITY['r']:      # jalan-jalan kecil
    P=r['p']; w=r['w']/2
    for a,c in zip(P,P[1:]):
        L_=math.dist(a,c)
        if L_<.05: continue
        _urutzebra+=1; dz=(_urutzebra%60)*.0012; n=(-(c[1]-a[1])/L_*w,(c[0]-a[0])/L_*w); za,zc=hgt(*a)+.02+dz,hgt(*c)+.02+dz
        if a[1]>150: za+=.45; zc+=.45
        W.quad('asphalt',(a[0]-n[0],a[1]-n[1],za),(c[0]-n[0],c[1]-n[1],zc),(c[0]+n[0],c[1]+n[1],zc),(a[0]+n[0],a[1]+n[1],za))
        if abs(a[0])<420 and a[1]<420:
            for q_,z_ in ((a,za-.0005),(c,zc-.0009)): W.add('asphalt',[(q_[0]+w*math.cos(k*math.pi/9),q_[1]+w*math.sin(k*math.pi/9),z_-.004) for k in range(18)],[tuple(range(18))],[[(q_[0]+w*math.cos(k*math.pi/9),q_[1]+w*math.sin(k*math.pi/9)) for k in range(18)]])
W.build('medan')
D_=Batch(); MT['tambal']=mat('tambal',(.27,.265,.26),.8,tex='asphalt',ts=.35)
for i in range(70):
    x,y=rnd.uniform(-200,200),rnd.choice((rnd.uniform(MY1+.8,N1-.8),rnd.uniform(S1+.8,MY0-.8))); D_.obox('tambal',x,y,rnd.uniform(1.0,3.4),rnd.uniform(.6,1.3),.001,.007,rnd.uniform(-.05,.05))
for x in range(-190,200,38): D_.cyl('plinth',x,4.6,.42,.42,.0,.015,20); D_.cyl('plinth',x+17,-6.1,.42,.42,.0,.015,20)
# tambalan tidak dibangun: jalan dibuat mulus (perulangan di atas dibiarkan supaya urutan acak benda lain tetap)
# ================= DEALER =================
G = Batch()
G.quad('halaman',(-40,10.4,.19),(38,10.4,.19),(38,66,.19),(-40,66,.19)); G.quad('halaman',(-7,7,.20),(12,7,.20),(12,10.5,.20),(-7,10.5,.20))   # ubin putih bersih seperti rooftop
for x in range(-38,38,4): G.quad('nat',(x-.016,10.5,.193),(x+.016,10.5,.193),(x+.016,23,.193),(x-.016,23,.193))      # nat ubin halus
for y in (14.4,18.4,22.4): G.quad('nat',(-40,y-.016,.193),(38,y-.016,.193),(38,y+.016,.193),(-40,y+.016,.193))
# sayap utama
X0,X1,Y0,Y1 = -20,15,23,63
FZ=16.6 if RINCI else 14.4      # tepi bawah fasia putih (foto asli: tebalnya +-2,6 m, kaca lantai atas tinggi)
G.box('plinth',X0,X1,Y0,Y1,0,.9); G.quad('floor',(X0,Y0,.92),(X1,Y0,.92),(X1,Y0+14,.92),(X0,Y0+14,.92))
G.box('interior',X0,X1,Y0+14,Y1,.9,FZ+.2)                       # dinding dalam
G.box('interior',X0,X1,Y0+.1,Y0+14,6.3,8.5); G.quad('interior',(X0,Y0,FZ+.15),(X0,Y0+14,FZ+.15),(X1,Y0+14,FZ+.15),(X1,Y0,FZ+.15))
G.box('white',X0,X0+.5,Y0,Y1,.9,FZ+.2)
G.box('white',X0-.35,X1+.2,Y0-.9,Y0+.2,5.85,6.2); G.box('red',X0-.25,X1+.1,Y0-.75,Y0+.2,6.2,8.35); G.box('white',X0-.4,X1+.2,Y0-1.05,Y0+.2,8.35,8.75)
for z0,z1 in ((.9,5.85),(8.75,FZ)):
    DOOR=((-11.2,-4.9),(3.9,11.2)) if z0<5 else ()
    seg=[X0+.4]+[v for d in DOOR for v in d]+[X1]
    for a_,c_ in zip(seg[::2],seg[1::2]): G.quad('glass',(a_,Y0,z0),(c_,Y0,z0),(c_,Y0,z1),(a_,Y0,z1))
    for a_,c_ in DOOR:
        G.box('white',a_,c_,Y0-.05,Y0+.3,4.75,4.95); G.quad('glass',(a_,Y0,4.95),(c_,Y0,4.95),(c_,Y0,z1),(a_,Y0,z1))
        for xx in (a_,c_): G.box('white',xx-.07,xx+.07,Y0-.05,Y0+.3,z0,z1)
    n=24
    for i in range(n+1):
        x=X0+.4+(X1-X0-.4)*i/n; dr=any(a_<x<c_ for a_,c_ in DOOR); G.box('white' if i%6==0 and not dr else 'rim',x-.035,x+.035,Y0-.02,Y0+.28,4.95 if dr else z0,z1)
    for i in range(7):
        for j in range(3): x=X0+3+i*4.6; y=Y0+2.5+j*4; zt=z1-.03 if z0>5 else 6.28; G.quad('lamp',(x-.28,y-.28,zt),(x-.28,y+.28,zt),(x+.28,y+.28,zt),(x+.28,y-.28,zt))
G.box('white',X0-.5,X1+.4,Y0-1.5,Y1+.4,FZ,18.2,top='atapputih')   # fasia putih tebal
for a in ((X0-.5,X1+.4,Y0-1.5,Y0-1.1),(X0-.5,X1+.4,Y1,Y1+.4),(X0-.5,X0-.1,Y0-1.1,Y1),(X1,X1+.4,Y0+8,Y1)): G.box('white',*a,18.2,19.25)
for y in (30,38,46,54): G.quad('garis',(X0+1,y+3.1,18.215),(X1-1,y+3.1,18.215),(X1-1,y+3.2,18.215),(X0+1,y+3.2,18.215))
for i in range(12):
    for y in (28.0,36.0,44.0,52.0): x=X0+1.2+i*2.85; G.quad('garis',(x-.05,y-2.5,18.216),(x+.05,y-2.5,18.216),(x+.05,y+2.6,18.216),(x-.05,y+2.6,18.216))
for z_ in (6.292,FZ+.142): G.quad('plafon',(X0+.5,Y0+.35,z_),(X0+.5,Y0+13.9,z_),(X1,Y0+13.9,z_),(X1,Y0+.35,z_))
FY=Y0-1.504                                                       # sambungan panel aluminium pada fasia putih
for i in range(1,12): x=X0-.5+i*(X1-X0+.9)/12; G.quad('garis',(x-.018,FY,FZ+.02),(x+.018,FY,FZ+.02),(x+.018,FY,19.24),(x-.018,FY,19.24))
for z_ in () if RINCI else (16.0,17.62): G.quad('garis',(X0-.5,FY,z_-.016),(X1+.4,FY,z_-.016),(X1+.4,FY,z_+.016),(X0-.5,FY,z_+.016))
# papan nama
RINCI or G.quad('logo',(-19.2,Y0-.78,6.32),(-9.6,Y0-.78,6.32),(-9.6,Y0-.78,8.24),(-19.2,Y0-.78,8.24),[(.012,.0),(1,.0),(1,1),(.012,1)])
G.quad('logo',(-6.2,Y0-1.53,15.1),(6.2,Y0-1.53,15.1),(6.2,Y0-1.53,17.55),(-6.2,Y0-1.53,17.55),[(.012,.0),(1,.0),(1,1),(.012,1)]) if False else None
# kanopi
KT,KX0,KX1=(6.72,12.55,13.5) if RINCI else (7.35,12.3,13.7)      # tebal kanopi & lebar tiang diukur dari foto asli
G.box('white',1.5,14.6,11.5,Y0,6.1,KT); G.box('white',KX0,KX1,12.2,12.2+KX1-KX0,.2,6.1); G.quad('mesh',(1.8,11.8,6.09),(1.8,Y0,6.09),(14.3,Y0,6.09),(14.3,11.8,6.09))
for i in range(5):
    for j in range(4): x,y=3+i*2.5,13+j*2.6; G.quad('lamp',(x-.16,y-.16,6.08),(x-.16,y+.16,6.08),(x+.16,y+.16,6.08),(x+.16,y-.16,6.08))
for i in range(4): G.box('floor',-1,13,Y0-1.6+i*.4,Y0+.1,.19,.36+i*.18)
# kotak glass block (sudut membulat)
def rbox(m,x0,x1,y0,y1,z0,z1,r,flip=False):
    P=[]
    for cx,cy,a0 in ((x1-r,y0+r,-90),(x1-r,y1-r,0),(x0+r,y1-r,90),(x0+r,y0+r,180)):
        for k in range(9): a=math.radians(a0+k*11.25); P.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    s=0; n=len(P)
    for i in range(n):
        p,q=P[i],P[(i+1)%n]; d=math.dist(p,q); G.quad(m,(*p,z0),(*q,z0),(*q,z1),(*p,z1),[(s,z0),(s+d,z0),(s+d,z1),(s,z1)]); s+=d
    G.add('concrete',[(*p,z1) for p in P],[tuple(range(n))])
# Ukuran menara dihitung dari foto asli yang diluruskan: muka 46 kotak kaca, jendela merah 19,5 x 16 kotak, 11,5 kotak dari kiri (1 kotak = UK m)
UK=.27; BX0,BX1,BY0,BY1 = (15,15+46*UK,13,33) if RINCI else (15,32,13,33); FR=.38 if RINCI else .55
G.box('plinth',BX0+.3,BX1-.3,BY0+.3,BY1,0,3.0); G.box('white',BX0-.3,BX1+.5,BY0-.5,BY1+.2,3.0,3.4)
RINCI or rbox('gblock',BX0,BX1,BY0,BY1,3.4,21.4,1.3); G.box('white',BX0+1,BX1-1,BY0+1,BY1-1,21.4,21.7,top='atapputih')
wx0,wx1,wz1=(BX0+11.5*UK+FR,BX0+31*UK-FR,3.4+16*UK-FR) if RINCI else (17.6,24.4,11.2)
for a in ((wx0-FR,wx0,3.4,wz1),(wx1,wx1+FR,3.4,wz1),(wx0-FR,wx1+FR,wz1,wz1+FR)): G.box('red',a[0],a[1],BY0-.55+(.15 if RINCI else 0),BY0+.1,a[2],a[3])
RINCI or G.box('interior',wx0,wx1,BY0-.08,BY0-.03,3.4,wz1); G.quad('glass',(wx0,BY0-.25,3.4),(wx1,BY0-.25,3.4),(wx1,BY0-.25,wz1),(wx0,BY0-.25,wz1))
RINCI or G.quad('winglass',(wx0,BY0-.09,3.4),(wx1,BY0-.09,3.4),(wx1,BY0-.09,wz1),(wx0,BY0-.09,wz1))
for x in (wx0+(wx1-wx0)/3,wx0+(wx1-wx0)*2/3): G.box('white',x-.07,x+.07,BY0-.36,BY0-.1,3.4,wz1)
for i in range(0 if RINCI else 3): G.quad('lamp',(18.5+i*2.27,BY0-.10,9.7),(19.0+i*2.27,BY0-.10,9.7),(19.0+i*2.27,BY0-.10,9.95),(18.5+i*2.27,BY0-.10,9.95))
# blok Dayak: rangka putih, kawat gelap, panel ukir (sisi jalan & sisi halaman)
DX0,DX1,DY0,DY1 = -33,-20.6,11.5,24
G.box('concrete' if os.environ.get('LANTAI')=='lama' else 'halaman',DX0,DX1,DY0+.5,DY1+38,.19,.5); G.box('dark',DX0+.8,DX1-.9,DY0+.9,DY1+38,3.6,16.8,top='concrete'); G.box('white',DX0,DX1,DY0,DY1+38,3.0,3.7); G.box('white',DX0,DX1,DY0,DY1+38,16.6,17.4,top='atapputih')
for z in (7.9,12.3): G.box('white',DX0+.4,DX1-.4,DY0+.4,DY1+38,z,z+.25)
for x,y in ((DX0,DY0),(DX1-.6,DY0),(DX1-.6,DY1-1.4),(DX0,DY1+37),(DX0,DY1)): G.box('white',x-.04,x+.64,y-.04,y+.64,.2,17.45)
for i in range(5):    # garis rangka hitam
    y=DY0+.6+i*2.6; G.box('black',DX1-.32,DX1-.24,y,y+.08,3.7,16.6); x=DX0+.6+i*2.75; G.box('black',x,x+.08,DY0+.24,DY0+.32,3.7,16.6)
DYP=[]
def dy(p0,p1,z0=3.9,z1=16.4): DYP.append((p0,p1,z0,z1)); RINCI or G.quad('dayak',(*p0,z0),(*p1,z0),(*p1,z1),(*p0,z1),[(0,0),(1,0),(1,1),(0,1)])
for y in (12.6,16.4,20.2): dy((DX1+.06,y),(DX1+.06,y+2.7)) if y<20 else dy((DX1+.06,19.6),(DX1+.06,22.3)) 
for x in (-32.0,-28.1,-24.2): dy((x,DY0-.08),(x+2.8,DY0-.08))
G.box('white',-33,-7.5,10.3,10.55,.19,.8); G.box('white',12.6,33,10.3,10.55,.19,.8)
for x in () if RINCI else (-31,-27,-23,-19,-15,-11,15,19,23,27,31):
    for k in range(5): a=k*1.3; G.add('leaf',[(x+.9*math.cos(a)-.3,11+.35*math.sin(a),.2),(x+.9*math.cos(a)+.3,11+.35*math.sin(a),.2),(x+1.1*math.cos(a),11+.5*math.sin(a),1.0)],[(0,1,2)],None,(.08,.22,.04))
# garis LED & lampu sorot fasad
G.box('led',X0-.5,X1+.4,Y0-1.53,Y0-1.47,FZ,FZ+.07); G.box('led',1.5,14.6,11.46,11.5,6.12,6.18); G.box('led',1.46,1.5,11.5,Y0,6.12,6.18)
for a in () if RINCI else ((wx0-.62,wx0-.56,3.4,wz1+.6),(wx1+.56,wx1+.62,3.4,wz1+.6),(wx0-.62,wx1+.62,wz1+.56,wz1+.62)): G.box('led',a[0],a[1],BY0-.57,BY0-.5,a[2],a[3])
for i in range(4): x=-31.6+i*3.0; G.quad('sorotluar',(x+1.6,DY0-.14,14.8),(x-1.2,DY0-.14,14.8),(x-1.2,DY0-.14,3.8),(x+1.6,DY0-.14,3.8),[(0,0),(1,0),(1,1),(0,1)])
for i in range(4): y=13.9+i*2.9; G.quad('sorotluar',(DX1+.12,y+1.5,14.8),(DX1+.12,y-1.5,14.8),(DX1+.12,y-1.5,3.8),(DX1+.12,y+1.5,3.8),[(0,0),(1,0),(1,1),(0,1)])
for i in range(8): x=X0+2.4+i*4.5; G.quad('sorotluar',(x-2.2,Y0-1.54,FZ+.1),(x+2.2,Y0-1.54,FZ+.1),(x+2.2,Y0-1.54,19.2),(x-2.2,Y0-1.54,19.2),[(0,1),(1,1),(1,0),(0,0)])
# garis cahaya di lantai halaman menuju pintu + sorot dinding luar
for x in (-11.4,-6.6): G.box('led',x-.035,x+.035,10.6,Y0-1.7,.19,.207)
G.box('led',X0+.5,X1-.2,Y0-1.62,Y0-1.56,.19,.215); G.box('led',1.5,14.6,11.3,11.36,.19,.207)
for i in range(5 if RINCI else 7): x=BX0+1.6+i*2.35; G.quad('sorotdinding',(x-1.15,BY0+.27,0.1),(x+1.15,BY0+.27,0.1),(x+1.15,BY0+.27,3.0),(x-1.15,BY0+.27,3.0),[(0,0),(1,0),(1,1),(0,1)])
G.quad('sorotdinding',(KX0-.1,12.17,.2),(KX1+.1,12.17,.2),(KX1+.1,12.17,6.0),(KX0-.1,12.17,6.0),[(0,0),(1,0),(1,1),(0,1)])
G.build("dealer")
for x,y,a,k,c in ((-13,19,-.9,'suv',(.85,.50,.02)),(-5.4,19.4,-.9,'suv',(.55,.02,.03)),(-17.6,19.6,-.9,'hatch',(.86,.42,.02))): put_car(x,y,a,.2,k,c)
for i in range(5): put_car(X0+5+i*6,Y0+4.5,-1.2,8.6,['mpv','suv'][i%2],PAINT[(i*5)%len(PAINT)])
for y in (28,36,44,52):    # stok unit di roof top
    for i in range(11):
        put_car(X0+2.6+i*2.85,y,math.pi/2*(-1),18.22)

# ================= tetangga asli =================
# Letak & ukuran tapak: peta. Gedung Klandasan, ruko balkon biru + gedung abu-abu, Holland Bakery, De Cafe: meniru foto.
SG = {n:i for i,n in enumerate(json.load(open(TEX+"signs.json")))}; NSG=len(SG)
R_ = Batch(); PAL=[(.86,.82,.72),(.88,.87,.83),(.76,.80,.78),(.84,.72,.60),(.78,.80,.84),(.86,.80,.62),(.70,.70,.68),(.80,.66,.58)]
ORGC,CRM=(.86,.40,.035),(.90,.80,.58)
def sign(x0,x1,y,z0,z1,name,sg=1,b=R_):
    i=SG[name]; v1=1-i/NSG; v0=v1-1/NSG; a,c=(x0,x1) if sg>0 else (x1,x0); e=-.06*sg
    b.box('dark',x0-.06,x1+.06,*sorted((y,y+.25*sg)),z0-.06,z1+.06); b.quad('signs',(a,y+e,z0),(c,y+e,z0),(c,y+e,z1),(a,y+e,z1),[(0,v0),(1,v0),(1,v1),(0,v1)])
def ruko(x0,w,front,sg,d,fl,c,name=None,balc=None,tanks=True,g=4.2,signh=1.1):
    """satu petak ruko; sg=1 sisi utara (menghadap jalan ke selatan), -1 sisi selatan"""
    h=3.4; H=.2+g+(fl-1)*h; y0,y1=(front,front+d) if sg>0 else (front-d,front); f=lambda o: front-sg*o
    by=lambda m,a,b_,o0,o1,z0,z1,col=(1,1,1): R_.box(m,a,b_,*sorted((f(o0),f(o1))),z0,z1,col)
    R_.box('wall',x0,x0+w,y0,y1,.18,H,col=c,top='concrete')
    for a in ((x0,x0+.2,y0,y1),(x0+w-.2,x0+w,y0,y1),(x0,x0+w,y0,y0+.2),(x0,x0+w,y1-.2,y1)): R_.box('wall',*a,H,H+.95,c)
    lit=rnd.random()<.5; by('winlit' if lit else 'winglass',x0+.4,x0+w-.4,0,.05,.35,3.0)
    n=max(2,round(w/2)); 
    for k in range(n+1): xx=x0+.4+(w-.8)*k/n; by('white',xx-.05,xx+.05,0,.12,.3,3.1)
    if name: sign(x0+.3,x0+w-.3,f(.45),3.25,3.25+signh,name,sg)
    q=[(x0+.1,f(.05),3.15),(x0+w-.1,f(.05),3.15),(x0+w-.1,f(1.7),2.7),(x0+.1,f(1.7),2.7)]; R_.quad('wall',*q,None,rnd.choice([(.55,.06,.06),(.08,.2,.42),(.55,.5,.42),(.3,.32,.34)]))
    for l in range(1,fl):
        z=.2+g+(l-1)*h
        for k in range(n):
            cx=x0+w*(k+.5)/n; ww=w/n*.34; by('white',cx-ww-.09,cx+ww+.09,0,.10,z+.75,z+2.65); by('winlit' if rnd.random()<.2 else 'winglass',cx-ww,cx+ww,0,.13,z+.85,z+2.55); by('white',cx-.035,cx+.035,0,.16,z+.85,z+2.55)
        if balc:
            by('wall',x0,x0+w,0,1.35,z-.18,z+.05,balc); by('wall',x0,x0+w,1.2,1.35,z+.95,z+1.1,balc)
            for k in range(int(w/.42)+1): xx=x0+k*.42; by('wall',xx,xx+.16,1.2,1.35,z,z+.95,balc)
        else: by('wall',x0,x0+w,0,.22,z-.2,z+.05,tuple(k*.85 for k in c))
    for l in range(1,fl):
        if rnd.random()<.6: cx=x0+w*rnd.uniform(.3,.7); by('ac',cx-.42,cx+.42,.1,.45,.35+g+(l-1)*h,.95+g+(l-1)*h); by('dark',cx-.3,cx+.12,.45,.47,.42+g+(l-1)*h,.88+g+(l-1)*h)
    for l in range(fl):      # sisi belakang
        if rnd.random()<.7: cx=x0+w*rnd.uniform(.25,.75); by('ac',cx-.42,cx+.42,-d-.45,-d-.05,.4+l*3.4,1.0+l*3.4); by('dark',cx-.3,cx+.12,-d-.47,-d-.45,.47+l*3.4,.93+l*3.4)
        for k in range(max(1,round(w/4))):
            cx=x0+w*(k+.5)/max(1,round(w/4)); z=1.2+l*3.4
            by('white',cx-.75,cx+.75,-d-.07,-d+.1,z-.1,z+1.5); by('winglass',cx-.65,cx+.65,-d-.11,-d+.1,z,z+1.4)
    if tanks: R_.cyl('tank' if rnd.random()<.6 else 'tankr',x0+w*.3,(y0+y1)/2,.6,.6,H+.1,H+1.6,10); R_.box('white',x0+w*.6,x0+w*.6+.9,(y0+y1)/2,(y0+y1)/2+.8,H,H+.7)
    return H
def row(b,sg,bays,**k):
    x0,y0,x1,y1=b; w=(x1-x0)/len(bays); fr=y0 if sg>0 else y1
    for i,(fl,c,nm,*z) in enumerate(bays): ruko(x0+i*w,w-.02,fr,sg,y1-y0,fl,c,nm,*(z or []),**k)
USED=set()
def at(cx,cy):
    i=min(range(len(BL)),key=lambda i: math.dist(BL[i]['c'],(cx,cy))); USED.add(i); return BL[i]['b']
GRY,BLU=(.50,.49,.47),(.03,.18,.62)
# --- seberang dealer (sisi selatan) ---
row(at(20,-29),-1,[(2,PAL[1],None),(2,PAL[4],'LISA SALON'),(2,(.80,.78,.74),None),(2,PAL[0],None),(2,(.75,.10,.09),'SENTRAL YAMAHA')],tanks=False)
b=at(51,-25); ruko(b[0],b[2]-b[0],b[3],-1,b[3]-b[1],4,BLU and (.80,.80,.78),None,BLU)
b=at(61,-30); H=ruko(b[0],b[2]-b[0],b[3],-1,b[3]-b[1],4,GRY,None,(.80,.79,.76)); R_.box('wall',b[0],b[2],b[1],b[1]+9,H,H+7.5,(.62,.61,.59),top='concrete'); R_.box('wall',b[0]+1,b[2]-3,b[1]+9,b[1]+13,H,H+3.4,(.70,.69,.67),top='concrete')
for cx,cy,fl,c in ((70,-22,2,PAL[1]),(77,-22,3,PAL[3]),(94,-20,2,PAL[5]),(105,-18,1,PAL[2])):
    b=at(cx,cy); ruko(b[0],b[2]-b[0],b[3],-1,b[3]-b[1],fl,c)
row(at(-39,-30),-1,[(2,PAL[0],None),(3,PAL[2],None),(2,PAL[3],None),(2,PAL[1],None),(3,PAL[4],None),(2,PAL[5],None),(2,PAL[7],None),(3,PAL[1],None)])
row(at(-149,-35),-1,[(2,PAL[1],'PASAR BLAURAN'),(2,PAL[1],None),(2,PAL[1],None),(2,PAL[5],None),(2,PAL[5],None)]); row(at(-194,-33),-1,[(2,PAL[(i*3)%8],None) for i in range(7)])
# blok #701: ruko, gedung hijau toska, De Cafe abu-abu (urutan dari foto lantai 8)
row(at(133,-39),-1,[(2,PAL[0],'SINARMAS MULTIFINANCE'),(2,(.80,.78,.72),None),(3,(.70,.56,.42),None),(3,(.40,.80,.66),None),(3,(.33,.35,.36),'DE CAFE'),(3,(.33,.35,.36),None),(2,PAL[1],'SAMSUNG SERVICE')])
# Holland Bakery: muka ungu, sisi krem, menara kincir
x0,y0,x1,y1=at(170,-38); H=14.5; R_.box('wall',x0,x1,y0,y1,.18,H,(.90,.84,.70),top='concrete'); R_.box('wall',x0-.1,x1+.1,y1,y1+.25,.2,H+.9,(.20,.07,.17))
for l in range(4):
    for k in range(6): cx=x0+4.5+k*2.1; R_.box('white',cx-.62,cx+.62,y1+.2,y1+.36,1.2+l*3.5,3.4+l*3.5); R_.box('winlit' if l==0 else 'winglass',cx-.5,cx+.5,y1+.2,y1+.4,1.3+l*3.5,3.3+l*3.5)
    for k in range(4): cy=y1-4-k*2.4; R_.box('white',x0-.12,x0,cy-.6,cy+.6,1.2+l*3.5,3.4+l*3.5); R_.box('winglass',x0-.16,x0,cy-.48,cy+.48,1.3+l*3.5,3.3+l*3.5)
R_.box('wall',x0-.4,x0+3.4,y1-3.2,y1+.6,.2,20,(.93,.88,.76)); R_.box('white',x0-.8,x0+3.8,y1-3.6,y1+1,20,20.6); R_.cyl('green',x0+1.5,y1-1.3,1.7,1.0,20.6,24.5,8); R_.cyl('green',x0+1.5,y1-1.3,1.15,.1,24.5,25.8,8); sign(x0-.2,x0+3.2,y1+.7,14.6,15.9,'HOLLAND BAKERY',-1)
for k in range(4): a=.5+k*math.pi/2; c,s=math.cos(a),math.sin(a); o=(x0+1.5,y1+.75,24.2); q=lambda u,v:(o[0]+c*u-s*v,o[1],o[2]+s*u+c*v); R_.quad('wall',q(.2,-.05),q(3.3,-.05),q(3.3,.6),q(.2,.6),None,(.85,.85,.85))
for l,t_ in ((13.6,0),): R_.add('roof',[(x0+3.5,y1+.3,H),(x0+9,y1+.3,H),(x0+9,y1-4,H+3.2),(x0+3.5,y1-4,H+3.2)],[(0,1,2,3)],[[(0,0),(5,0),(5,5),(0,5)]],(.70,.16,.08))
for i,cx in enumerate((191,205,216,226,234,245)): b=at(cx,-36); ruko(b[0],b[2]-b[0]-.05,b[3],-1,b[3]-b[1],(3,2,3,2,2,3)[i],PAL[(i*3+1)%8])
# --- sisi utara, kiri dealer ---
x0,y0,x1,y1=at(-48.5,32); row((x0,y0,x1,y1),1,[(2,(.88,.89,.90),'KIMIA FARMA'),(2,(.88,.89,.90),None),(2,(.88,.89,.90),None),(2,(.88,.89,.90),None)],signh=1.6)
x0,y0,x1,y1=at(-91.5,34.5); BG=(.84,.79,.70); R_.box('wall',x0,x1,y0,y1,.18,9.2,BG,top='concrete')   # City Hotel 7 lantai (fasad: perkiraan)
tx0,tx1,ty0,ty1=x0+4,x1-4,y0+5,y1-8; R_.box('wall',tx0,tx1,ty0,ty1,9,25.4,BG,top='concrete'); R_.box('wall',tx0-.3,tx1+.3,ty0-.3,ty1+.3,25.4,26.3,(.45,.30,.22),top='concrete'); R_.box('wall',tx0+15,tx0+23,ty0+8,ty0+18,26.3,30,BG,top='concrete')
for l in range(5):
    z=9.6+l*3.25
    for k in range(13):
        cx=tx0+1.9+k*(tx1-tx0-3.8)/12; m='winlit' if rnd.random()<.3 else 'winglass'
        for yy,s_ in ((ty0,-1),(ty1,1)): R_.box('white',cx-.85,cx+.85,*sorted((yy,yy+.1*s_)),z,z+2); R_.box(m,cx-.75,cx+.75,*sorted((yy,yy+.14*s_)),z+.1,z+1.9)
    for k in range(9):
        cy=ty0+2+k*(ty1-ty0-4)/8; m='winlit' if rnd.random()<.3 else 'winglass'
        for xx,s_ in ((tx0,-1),(tx1,1)): R_.box('white',*sorted((xx,xx+.1*s_)),cy-.85,cy+.85,z,z+2); R_.box(m,*sorted((xx,xx+.14*s_)),cy-.75,cy+.75,z+.1,z+1.9)
    R_.box('wall',tx0-.12,tx1+.12,ty0-.12,ty1+.12,z-.5,z-.25,(.45,.30,.22))
R_.box('winglass',x0+3,x1-3,y0-.06,y0,.6,4.2); R_.box('winglass',x0+3,x1-3,y0-.06,y0,5.3,8.2); R_.box('wall',x0+18,x0+34,y0-6,y0,4.5,5.2,(.45,.30,.22)); 
for xx in (x0+18.5,x0+33): R_.box('wall',xx,xx+.6,y0-5.8,y0-5.2,.2,4.5,BG)
for k in range(18): xx=x0+3+k*2.72; R_.box('white',xx-.06,xx+.06,y0-.14,y0,.5,8.2)
sign(tx1-16,tx1-1,ty0-.35,25.5,28,'CITY HOTEL',1)
row(at(-139.5,35),1,[(3,(.86,.84,.78),None),(3,(.86,.84,.78),'SUSANA SUPERMARKET'),(3,(.86,.84,.78),None),(3,(.86,.84,.78),None)],signh=1.6)
b=at(-178,20); row(b,1,[(3,(.90,.90,.88),'PEGADAIAN'),(3,(.90,.90,.88),None),(3,(.90,.90,.88),None),(3,(.90,.90,.88),None)]) if b[3]-b[1]<40 else None
b=at(-230,47); x0,y0,x1,y1=b; R_.box('wall',x0,x1,y0,y1,.2,26,(.80,.83,.86),top='concrete'); R_.box('wall',x0-.2,x1+.2,y0-.2,y1+.2,26,27,(.05,.16,.42),top='concrete')
for l in range(7): R_.box('winglass',x0+1,x1-1,y0-.1,y1+.1,1.6+l*3.55,3.5+l*3.55); R_.box('winglass',x0-.1,x1+.1,y0+1,y1-1,1.6+l*3.55,3.5+l*3.55)
sign(x0+2,x1-2,y0-.3,23.5,26,'BANK BRI',1)
R_.build("ruko")

# --- Gedung Parkir Klandasan, 8 lantai (dari foto) ---
P_ = Batch(); gx0,gy0,gx1,gy1=at(61.7,42); gy0=25.2; TH=3.35; Z=lambda l: 5.0+(l-1)*TH
P_.box('dark',gx0+3,gx1-3,gy0+14,gy1-3,.2,Z(7)-.2)
for l in range(1,8):
    z=Z(l); P_.box('concrete',gx0+.3,gx1-.3,gy0+.3,gy1-.3,z-.3,z)
    if l<7:
        for a in ((gx0+9,gx1-15,gy0,gy0+.25),(gx0,gx1,gy1-.25,gy1),(gx0,gx0+.25,gy0+6,gy1),(gx1-.25,gx1,gy0+12,gy1)): P_.box('wall',*a,z-.5,z+1.0,CRM)
        P_.box('wall',gx0+9,gx1-15,gy0-.35,gy0,z-.62,z-.25,ORGC); P_.box('redm',gx0+9,gx1-15,gy0-.08,gy0-.02,z+1.35,z+1.42)
for x in np.arange(gx0+9,gx1-14,6.6):
    P_.box('wall',x,x+.7,gy0-.1,gy0+.6,.2,Z(7),CRM); P_.box('wall',x-.1,x+.8,gy0-.25,gy0+.5,.2,5,ORGC)
    for y in np.arange(gy0+8,gy1,8): P_.box('concrete',x,x+.6,y,y+.6,.2,Z(7))
for x in np.arange(gx0+1,gx1,6.6): P_.box('wall',x,x+.7,gy1-.6,gy1+.1,.2,Z(7),CRM)
for x in (gx0,gx1-.7):
    for y in np.arange(gy0+6,gy1,6.5): P_.box('wall',x,x+.7,y,y+.7,.2,Z(7),CRM)
P_.box('wall',gx0,gx0+9,gy0-.6,gy0+6,.2,Z(7)+1.4,ORGC,top='concrete')      # sayap panel kuning kiri
for k in range(1,10): P_.box('dark',gx0-.02,gx0+9.02,gy0-.63,gy0-.6,.2+k*2.8,.25+k*2.8)
for k in range(1,5): P_.box('dark',gx0+k*1.8,gx0+k*1.8+.05,gy0-.63,gy0-.6,.2,Z(7)+1.4)
P_.box('wall',gx0+9,gx1-13,gy0+3,gy1-1,Z(7),Z(7)+4.6,(.92,.88,.80),top='concrete'); P_.box('winglass',gx0+10,gx1-14,gy0+2.94,gy0+3,Z(7)+1,Z(7)+3.6); P_.box('wall',gx0+8,gx1-12,gy0+1.6,gy1-.6,Z(7)+4.6,Z(7)+5.5,ORGC,top='concrete')
P_.box('wall',gx0+8.6,gx1-15,gy0-.3,gy0+.1,Z(7)-.5,Z(7)+1.1,ORGC)
# panel putih berukir + pojok oranye + menara silinder kaca
P_.box('wall',gx1-15,gx1,gy0+.2,gy0+14,.2,Z(7)+3.6,ORGC,top='concrete'); P_.box('lace0',gx1-14.8,gx1-8.6,gy0-.15,gy0+.2,6,Z(7)+3.2); P_.quad('dayak',(gx1-14.6,gy0-.2,6.2),(gx1-8.8,gy0-.2,6.2),(gx1-8.8,gy0-.2,Z(7)+3),(gx1-14.6,gy0-.2,Z(7)+3),[(0,0),(1.4,0),(1.4,1.6),(0,1.6)])
tcx,tcy=gx1-4.6,gy0+2.2; P_.cyl('wallo',tcx,tcy,5,5,.2,Z(7)+6.6,40)
for l in range(0,8): z=1.0 if l==0 else Z(l)+.95; P_.cyl('winglass',tcx,tcy,5.06,5.06,z,z+(3.0 if l==0 else 1.75),40,cap=False)
for l in range(6): z=Z(l+1)+.8; P_.box('winglass',gx1-.05,gx1+.06,gy0+7.5,gy0+13,z,z+1.7)
P_.box('wall',gx0+13,gx1-16,gy0-5,gy0,4.6,5.2,ORGC,top='concrete')
for x in np.arange(gx0+13.4,gx1-16,6.6): P_.box('wall',x,x+.8,gy0-4.8,gy0-4,.2,4.6,ORGC)
sx=gx0+11.5; P_.box('wall',sx-.7,sx+13.7,gy0-5.6,gy0-.4,4.3,10.6,ORGC,top='concrete'); P_.quad('gpark',(sx,gy0-5.66,4.9),(sx+13,gy0-5.66,4.9),(sx+13,gy0-5.66,10.1),(sx,gy0-5.66,10.1),[(0,0),(1,0),(1,1),(0,1)])
for x in (sx-.5,sx+12.6): P_.box('wall',x,x+1,gy0-5.4,gy0-4.4,.2,4.4,ORGC)
P_.quad('yard',(gx0,10.4,.2),(gx1+8,10.4,.2),(gx1+8,gy0+3,.2),(gx0,gy0+3,.2)); P_.box('pool',gx0+3,gx1-4,12.2,12.6,.2,.95)
for x in np.arange(gx0+5,gx1-6,5.2): P_.box('plinth',x,x+2.6,13.2,15,.2,.8)
for x in np.arange(gx0+8,gx1-6,10.4): P_.cyl('white',x,11.6,.62,.62,.2,1.2,14)
P_.build("parkir")
for l in range(2,7):
    for i in range(12):
        if rnd.random()<.6: put_car(gx0+11+i*2.8,gy0+3.2,math.pi/2*rnd.choice((1,-1)),Z(l)+.02)
BUSH=TREES
for x in np.arange(gx0+6.3,gx1-6,5.2): inst(TREES[1],(x,14.1,-.9),rnd.random()*6,.34)

# ================= kota menurut tapak asli =================
C_ = Batch(); RC=[(.62,.13,.06),(.70,.18,.08),(.52,.10,.05),(.55,.24,.14),(.24,.30,.26),(.34,.35,.37),(.42,.40,.38)]
for i,q in enumerate(BL):
    x,y=q['c']; w,d,a=q['w'],q['d'],q['a']
    if i in USED or (-34<x<32.4 and 10<y<68) or (abs(x)>380+max(y,0)*.6): continue
    z=hgt(x,y)-.2; big=q['area']>260; fl=q['fl'] or (rnd.choice((2,2,3)) if big else rnd.choice((1,1,2,2,2,3) if y>0 else (1,2,2,3))); h=.6+fl*3.1; c=rnd.choice(PAL)
    q_area=q['area']; P=q['p']; ar=sum(P[k][0]*P[(k+1)%len(P)][1]-P[(k+1)%len(P)][0]*P[k][1] for k in range(len(P))); P=P if ar>0 else P[::-1]
    dekat=abs(x)<125 and -175<y<125
    if dekat:
        for k in range(len(P)):
            A,B_=P[k],P[(k+1)%len(P)]; Lw=math.dist(A,B_); C_.quad('wall',(*A,z-3),(*B_,z-3),(*B_,z+h),(*A,z+h),None,c)
            if Lw<2.4: continue
            ux,uy=(B_[0]-A[0])/Lw,(B_[1]-A[1])/Lw; nx_,ny_=uy,-ux; aw=math.atan2(uy,ux); nw=max(1,int(Lw/3.1))
            def kb(m,u,o,wd,dp,za,zb,cc=(1,1,1)): C_.obox(m,A[0]+ux*u+nx_*o,A[1]+uy*u+ny_*o,wd,dp,za,zb,aw,cc)
            for l in range(fl):
                zz=z+.6+l*3.1
                if l: kb('wall',Lw/2,.03,Lw,.12,zz-.10,zz+.08,tuple(v*.8 for v in c))
                for j_ in range(nw):
                    u=Lw*(j_+.5)/nw; rq=rnd.random()
                    if l==0 and rq<.28: kb('kayu0',u,.03,1.0,.08,zz-.4,zz+1.9); kb('white',u,.02,1.16,.06,zz-.4,zz+2.0)
                    elif rq<.90:
                        ww=rnd.choice((.95,1.25,1.6)); kb('white',u,.02,ww+.2,.10,zz+.72,zz+2.08); kb('winlit' if rnd.random()<.16 else 'winglass',u,.03,ww,.12,zz+.82,zz+1.98); kb('white',u,.04,.05,.13,zz+.82,zz+1.98)
                        if rnd.random()<.30: kb('wall',u,.38,ww+.5,.75,zz+2.16,zz+2.22,rnd.choice(((.50,.08,.06),(.10,.26,.42),(.42,.42,.40),(.12,.34,.22))))
                    if rnd.random()<.20: kb('ac',u+.0,.22,.82,.34,zz+.05,zz+.60); kb('dark',u-.12,.40,.42,.02,zz+.10,zz+.55)
            if rnd.random()<.5: kb('logam0',Lw-.25,.08,.09,.09,z,z+h)
        if not (min(w,d)<17 and w*d<q_area*1.25) or rnd.random()<.5:
            for _ in range(rnd.randint(1,4)): C_.obox(rnd.choice(('ac','white','concrete')),x+rnd.uniform(-.25,.25)*w,y+rnd.uniform(-.25,.25)*d,rnd.uniform(.8,2.4),rnd.uniform(.8,2.0),z+h,z+h+rnd.uniform(.7,2.1),a)
            if rnd.random()<.35:      # jemuran
                for j_ in range(6): C_.obox('wall',x-2+j_*.75,y+.1*math.sin(j_),.55,.03,z+h+.7,z+h+1.6,0,rnd.choice(((.7,.1,.1),(.1,.2,.5),(.9,.9,.88),(.8,.6,.1),(.2,.5,.4))))
    for k in range(0 if dekat else len(P)): A,B_=P[k],P[(k+1)%len(P)]; C_.quad('house',(*A,z-3),(*B_,z-3),(*B_,z+h),(*A,z+h),None,c)
    C_.add('concrete',[(*p_,z+h) for p_ in P],[tuple(range(len(P)))])
    if min(w,d)<17 and rnd.random()<.8 and w*d<q['area']*1.25: C_.hip(x,y,max(w,d),min(w,d),z+h,min(w,d)*rnd.uniform(.16,.25),a+(0 if w>=d else math.pi/2),rnd.choice(RC),.35)
    elif rnd.random()<.6: C_.cyl('tank' if rnd.random()<.6 else 'tankr',x+1,y,.6,.6,z+h,z+h+1.5,9)
# Taman Bekapai (timur Gedung Parkir)
C_.quad('grass',(113,10.6,.12),(206,10.6,.12),(206,60,.12),(113,60,.12))
for a in ((113,206,33,36.5),(157,161,10.6,60)): C_.quad('paving',(a[0],a[2],.2),(a[1],a[2],.2),(a[1],a[3],.2),(a[0],a[3],.2))
C_.cyl('paving',159,34.7,13,13,.1,.24,36); C_.cyl('white',159,34.7,8,8,.2,.9,36); C_.cyl('pool',159,34.7,7.4,7.4,.3,.95,36); C_.cyl('white',159,34.7,1.6,.5,.9,3.2,16)
for i in range(-40,41):   # tiang lampu di median
    x=i*19+6
    if not closed(x,True) or -26<x<48: continue
    C_.cyl('black',x,-.7,.09,.06,.2,8.2,7); C_.box('black',x-.04,x+.04,-2.6,1.2,8.1,8.2)
    for yy in (-2.7,1.2): C_.box('lamp',x-.14,x+.14,yy-.4,yy+.4,7.98,8.09)
for x,y in ((-150,-480),(160,-620),(420,-400)): C_.box('red' if x<0 else 'plinth',x-40,x+40,y-7,y+7,-2,6); C_.box('white',x-36,x-22,y-6,y+6,6,17)
def perahu(x,y,a,v,col):   # perahu nelayan: lambung lancip, kabin, jejak buih; v m/detik
    b=Batch(); L=[(-4.2,.95),(-1.5,1.25),(1.5,1.2),(3.4,.7),(4.9,.04)]; V=[p for X,w_ in L for p in ((X,-w_*.7,-.35),(X,-w_,.62+max(0,X-1)*.13),(X,w_,.62+max(0,X-1)*.13),(X,w_*.7,-.35))]
    for k in range(4): o=k*4; b.add('wall',V,[(o,o+4,o+5,o+1),(o+3,o+2,o+6,o+7)],None,col); b.add('deck',V,[(o+1,o+5,o+6,o+2)])
    b.add('wall',V,[(0,1,2,3)],None,col); b.box('wall',-2.9,-.6,-.75,.75,.6,2.0,(.92,.93,.92),top='concrete'); b.box('dark',-.62,-.57,-.55,.55,1.2,1.75); b.box('red',-3.1,-.3,-.95,.95,2.0,2.1); b.box('white',1.2,1.28,-.04,.04,.6,3.6)
    for q in (-1,1): b.quad('white',(-4.2,q*.97,.5),(1.5,q*1.24,.5),(1.5,q*1.24,.66),(-4.2,q*.97,.66))
    o=b.build('perahu',True); o.location=(x,y,-1.62); o.rotation_euler=(0,0,a)
    if v:
        for f in (1,NF): t_=(f-1)/FPS; o.location=(x+math.cos(a)*v*t_,y+math.sin(a)*v*t_,-1.62); o.keyframe_insert('location',frame=f)
        for c_ in fcurves(o.animation_data.action):
            for k in c_.keyframe_points: k.interpolation='LINEAR'
        j_=Batch(); n_=8
        for q in (-1,1):
            for k in range(n_):
                u0,u1=k/n_,(k+1)/n_; P_=lambda u,e: (3.6-26*u,q*(.7+u*5.2+e*(.5+2.2*u)),.10)
                j_.add('jejak',[P_(u0,-1),P_(u0,0),P_(u1,0),P_(u1,-1)],[(0,1,2,3)],[[(.15,u0),(1,u0),(1,u1),(.15,u1)]]); j_.add('jejak',[P_(u0,0),P_(u0,.5),P_(u1,.5),P_(u1,0)],[(0,1,2,3)],[[(1,u0),(0,u0),(0,u1),(1,u1)]])
        j_.add('jejak',[(-4,-.9,.09),(-4,.9,.09),(-20,1.7,.09),(-20,-1.7,.09)],[(0,1,2,3)],[[(.9,0),(.9,0),(.5,1),(.5,1)]])
        w_=j_.build('jejakair',True); w_.parent=o
    cyc(o,'rotation_euler',0,lambda u:.06*math.sin(2*math.pi*u),2.7+(x%7)*.1,(x%5)/5)
for q in ((98,-196,2.9,4.2,(.10,.30,.62)),(20,-152,.12,3.4,(.72,.10,.08)),(62,-141,3.05,0,(.10,.45,.42)),(48,-139,2.8,0,(.85,.62,.12)),(30,-205,3.0,2.6,(.85,.86,.84)),(-60,-190,.2,3,(.08,.28,.55)),(150,-240,2.6,2,(.7,.12,.1))): perahu(*q)
C_.build("kota")
# ---------- pantai: jalur pejalan kaki, kelapa, payung, kursi, orang ----------
FP=random.Random(21); Q_=Batch()
for i in range(nx-1):
    p_,q_=xs[i],xs[i+1]
    if -260<p_<300: u_,v_=shore(p_),shore(q_); Q_.quad('sand',(p_,u_+.5,.03),(q_,v_+.5,.03),(q_,v_+15,.03),(p_,u_+15,.03),[(p_,0),(q_,0),(q_,15),(p_,15)]); Q_.quad('paving',(p_,u_+15,.05),(q_,v_+15,.05),(q_,v_+18.5,.05),(p_,u_+18.5,.05),[(p_,0),(q_,0),(q_,3.5),(p_,3.5)])
PY=((.78,.04,.06),(.93,.92,.88),(.05,.30,.55),(.92,.55,.05),(.05,.45,.40))
def kosong(x,y,d=3): return not any(math.hypot(x-a[0],y-a[1])<d for a in ISI)
ISI=[]
for _ in range(900):
    x=FP.uniform(-150,175); y=shore(x)+FP.uniform(3.0,12.5)
    if not kosong(x,y,5.2): continue
    ISI.append((x,y)); a=FP.random()*6; c1=FP.choice(PY); c2=(.93,.92,.88) if c1!=PY[1] else PY[0]
    if FP.random()<.42: inst(PALMS[len(ISI)%3],(x,y,0),a,FP.uniform(.95,1.25)); continue
    for k in range(10):
        u0,u1=k*math.pi/5+a,(k+1)*math.pi/5+a; Q_.add('wall',[(x,y,2.75),(x+1.55*math.cos(u0),y+1.55*math.sin(u0),2.12),(x+1.55*math.cos(u1),y+1.55*math.sin(u1),2.12)],[(0,1,2)],None,c1 if k%2 else c2)
    Q_.cyl('white',x,y,.035,.035,0,2.7,6)
    for sg in (-1,1): kx,ky=x+sg*.95*math.cos(a),y+sg*.95*math.sin(a); Q_.obox('wall',kx,ky,.62,1.7,.28,.38,a,(.90,.86,.78)); Q_.obox('wall',kx-.75*math.sin(a),ky+.75*math.cos(a),.62,.12,.38,.85,a,(.90,.86,.78))
    if FP.random()<.8: inst(PERSON,(x+FP.uniform(-2.6,2.6),y+FP.uniform(-2.4,2.4),0),FP.random()*6,1,FP.choice(PY))
for _ in range(70): x=FP.uniform(-150,175); inst(PERSON,(x,shore(x)+FP.uniform(15.4,18.2),.05),FP.random()*6,1,FP.choice(PY))
Q_.build("pantai")
for x,y in CITY['trees']:
    if abs(x)<380+max(y,0)*.6: inst(rnd.choice(TREES[:3]),(x,y,hgt(x,y)-.3),rnd.random()*6,rnd.uniform(.7,1.35))
exec(compile(open(HERE+"/hijau.py").read(),"hijau.py","exec"))      # pohon tambahan di lahan kosong & bukit
for i in range(46): x,y=rnd.uniform(115,204),rnd.uniform(13,58); math.dist((x,y),(159,34.7))>15 and inst(rnd.choice(TREES[:3]),(x,y,0),rnd.random()*6,rnd.uniform(.9,1.5))
for x in np.arange(-330,330,3.1):   # median: perdu di depan dealer, pohon besar di luar itu
    if not closed(x,True): continue
    inst(rnd.choice(TREES[:3]),(x,-.7,-.75),rnd.random()*6,rnd.uniform(.18,.27))
for x in np.arange(-330,330,13):
    if closed(x,True) and not -36<x<60 and rnd.random()<.85: inst(rnd.choice(TREES[:3]),(x+rnd.uniform(-2,2),-.7,.1),rnd.random()*6,rnd.uniform(.95,1.3))
for x in np.arange(-330,330,15):
    if (x<-42 or x>98) and rnd.random()<.7: inst(rnd.choice(TREES[:3]),(x,9.7,.1),rnd.random()*6,rnd.uniform(.6,.85))
    if (x<-45 or x>100) and rnd.random()<.5: inst(rnd.choice(TREES[:3]),(x+5,-9.8,.1),rnd.random()*6,rnd.uniform(.5,.7))
for x in (128,139,150,166): inst(PALMS[x%3],(x,-13,.1),x,.9)
for i in range(24): inst(PARKIR,(39.5+i*.95,16.5,.2),1.57,1,rnd.choice(PAINT))
for i in range(60):
    x=rnd.uniform(-110,110)
    if closed(x,True): inst(PARKIR,(x,-9.6,.18),1.57+rnd.uniform(-.1,.1),1,rnd.choice(PAINT))

exec(compile(open(HERE+"/hidup.py").read(),"hidup.py","exec"))
# lalu lintas bergerak, lajur kiri: ke timur (+x) di sisi utara, ke barat di sisi selatan
MOV=[]
def lane(y, dirn, v, gap, motor=False):
    span=700; x=-span/2+rnd.uniform(0,gap)
    while x<span/2:
        if motor: o=inst(MOTOR,(0,0,0),0 if dirn>0 else math.pi,1,rnd.choice(PAINT+[(.02,.35,.08)]*7))
        else: o=put_car(0,0,0 if dirn>0 else math.pi,lampu=True); spin(o,[(1,0),(NF,v*NF/FPS)])
        vv=v*(rnd.uniform(.94,1.06) if motor else 1); T=NF/FPS
        for f,t in ((1,0),(NF,T)): o.location=(x+dirn*(vv*t-vv*T/2),y+(rnd.uniform(-.1,.1) if motor and f==1 else 0),0); o.keyframe_insert('location',frame=f)
        MOV.append(o); x+=gap*rnd.uniform(.6,1.5)
lane(5.3,1,8,24); lane(2.0,1,10.5,30); lane(-6.8,-1,7.5,26); lane(-3.5,-1,10,28); lane(3.65,1,11,17,True); lane(-5.15,-1,11.5,19,True); lane(6.3,1,9,30,True)

if RINCI: rinci('muka.py')
# ================= cahaya & langit =================
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; t = w.node_tree; t.nodes.clear()
tc=t.nodes.new("ShaderNodeTexCoord"); mp=t.nodes.new("ShaderNodeMapping"); mp.inputs[2].default_value=(0,0,0); t.links.new(tc.outputs[0],mp.inputs[0])
e=[]
for n in ("sky_day","sky_dusk"): i=t.nodes.new("ShaderNodeTexEnvironment"); i.image=img(n); t.links.new(mp.outputs[0],i.inputs[0]); e.append(i)
g=t.nodes.new("ShaderNodeGroup"); g.node_tree=NG; mx=t.nodes.new("ShaderNodeMix"); mx.data_type='RGBA'; t.links.new(g.outputs[0],mx.inputs[0]); t.links.new(e[0].outputs[0],mx.inputs[6]); t.links.new(e[1].outputs[0],mx.inputs[7])
bg=t.nodes.new("ShaderNodeBackground"); lp=t.nodes.new("ShaderNodeLightPath"); m1=t.nodes.new("ShaderNodeMath"); m1.operation='SUBTRACT'; m1.inputs[0].default_value=1; t.links.new(g.outputs[0],m1.inputs[1]); m2=t.nodes.new("ShaderNodeMath"); m2.operation='MULTIPLY_ADD'; m2.inputs[2].default_value=1; m3=t.nodes.new("ShaderNodeMath"); m3.operation='MULTIPLY'; m3.inputs[1].default_value=.40; t.links.new(lp.outputs['Is Camera Ray'],m3.inputs[0]); t.links.new(m3.outputs[0],m2.inputs[0]); t.links.new(m1.outputs[0],m2.inputs[1]); t.links.new(m2.outputs[0],bg.inputs[1]); t.links.new(mx.outputs[2],bg.inputs[0]); o=t.nodes.new("ShaderNodeOutputWorld"); t.links.new(bg.outputs[0],o.inputs[0])
sl = bpy.data.lights.new("sun",'SUN'); sl.angle=.02; sun=bpy.data.objects.new("sun",sl); sun.rotation_euler=SUN.to_track_quat('Z','Y').to_euler(); COL.objects.link(sun)
cd = bpy.data.cameras.new("cam"); cd.clip_end=6000; cd.sensor_width=36; cam=bpy.data.objects.new("cam",cd); COL.objects.link(cam); sc.camera=cam; cam.rotation_mode='QUATERNION'
NL=[]   # lampu malam dealer
for loc,tg,sz,pw in (((7,17,5.9),(7,17,0),(9,7),900),((-6,9,9),(-6,23,7),(20,2),1800),((24,3,3),(24,13,12),(12,2),1500),((-10,18,2),(-20.6,18,11),(6,1),700)):
    d=bpy.data.lights.new("a",'AREA'); d.shape='RECTANGLE'; d.size,d.size_y=sz; d.color=(1,.80,.56); q=bpy.data.objects.new("a",d); q.location=loc; q.rotation_euler=(Vector(tg)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); q.visible_camera=False; q.visible_glossy=False; COL.objects.link(q); NL.append((d,pw))
sc.frame_start,sc.frame_end=1,NF; pq=None
for f in range(1,NF+1):
    p,tg,roll,lens=cam_at((f-1)/FPS); q=(Vector(tg)-Vector(p)).to_track_quat('-Z','Y')@Matrix.Rotation(roll,3,'Z').to_quaternion()
    if pq and pq.dot(q)<0: q=-q
    pq=q.copy(); cam.location=p; cam.rotation_quaternion=q; cd.lens=lens
    cam.keyframe_insert('location',frame=f); cam.keyframe_insert('rotation_quaternion',frame=f); cd.keyframe_insert('lens',frame=f)
    if f%6==1 or f==NF:
        k=night_at((f-1)/FPS); NIGHT.default_value=k; NIGHT.keyframe_insert('default_value',frame=f)
        for q_ in LV: LV[q_][1].default_value=level(q_,(f-1)/FPS); LV[q_][1].keyframe_insert('default_value',frame=f)
        for d,pw in DLM: d.energy=pw*level('ruang',(f-1)/FPS); d.keyframe_insert('energy',frame=f)
        for d,pw in NL: d.energy=pw*1.7*(.55+.45*k**1.5)*level('fasad',(f-1)/FPS); d.keyframe_insert('energy',frame=f)
        sl.energy=float(os.environ.get('SE','12.3'))*(1-k)**1.15+.02; sl.color=(1,.75-.32*k,.50-.33*k); sl.keyframe_insert('energy',frame=f); sl.keyframe_insert('color',frame=f)

if RINCI: rinci('cahaya.py'); rinci('poles.py')
# ================= render =================
sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'
argv=sys.argv[1:]; mode=argv[0]
pct=float(argv[3 if mode=='still' else 4]) if mode not in('anim60','siaga') and len(argv)>(3 if mode=='still' else 4) else 50
spp=int(argv[4 if mode=='still' else 5]) if mode not in('anim60','siaga') and len(argv)>(4 if mode=='still' else 5) else 16
sc.render.resolution_x,sc.render.resolution_y,sc.render.resolution_percentage=round(1080*pct/100),round(1920*pct/100),100
cy.samples=spp; cy.use_adaptive_sampling=False; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.denoising_prefilter=os.environ.get('PF','ACCURATE'); cy.denoising_quality=os.environ.get('DQ','HIGH')
cy.max_bounces=3; cy.diffuse_bounces=1; cy.glossy_bounces=2; cy.transmission_bounces=2; cy.transparent_max_bounces=6; cy.caustics_reflective=False; cy.caustics_refractive=False
cy.sample_clamp_indirect=4; cy.use_light_tree=False; cy.use_fast_gi=os.environ.get('GI','1')=='1'; cy.fast_gi_method='REPLACE'; cy.ao_bounces_render=1; w.cycles.sampling_method='MANUAL'; w.cycles.sample_map_resolution=256
for m in bpy.data.materials: m.cycles.emission_sampling='NONE'
cy.debug_use_spatial_splits=True; sc.render.threads_mode='FIXED'; sc.render.threads=int(os.environ.get('THR','4')); sc.render.use_persistent_data=True; sc.render.use_motion_blur=os.environ.get('MB','0')=='1'; sc.render.motion_blur_shutter=float(os.environ.get('SHUT','.14'))
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Punchy'; sc.view_settings.exposure=float(os.environ.get('EX','.08'))
sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=96
# orang yang terlalu dekat drone (menutupi gambar) disembunyikan; daftar dari drone/cek_dekat.py
for n_ in open(HERE+'/sembunyi.txt').read().split():
    o=bpy.data.objects.get(n_)
    if not o: continue
    while o.parent: o=o.parent
    for q in (o,*o.children_recursive): q.hide_render=True
if RINCI: rinci('setelan.py')
import time
if mode=='still': frames=[round(float(x)*FPS)+1 for x in argv[1].split(',')]; out=argv[2]
elif mode=='anim60':   # anim60 <dir> <pct> <spp> <total proses> <proses ke-> : 60 fps, bagian 15-23 dtk paling akhir
    out=argv[1]; pct=float(argv[2]); cy.samples=int(argv[3]); sc.render.resolution_x,sc.render.resolution_y=round(1080*pct/100),round(1920*pct/100)
    akhir=lambda n: 15<=(n-1)/60<23
    frames=sorted(range(1,2*NF+1),key=lambda n:(akhir(n),n%2==0,n))[int(argv[5])::int(argv[4])]
elif mode in('anchors','siaga'): frames=[]
else: st=int(argv[6]) if len(argv)>6 else 1; of=int(argv[7]) if len(argv)>7 else 0; frames=range(int(argv[1])+of,int(argv[2])+1,st); out=argv[3]
if mode=='blend': bpy.ops.wm.save_as_mainfile(filepath=argv[1])
if os.environ.get('DAFTAR'): frames=[int(x) for x in open(os.environ['DAFTAR']).read().split()]   # hanya frame tertentu
if os.environ.get('KOTAK'):   # x0,x1,y0,y1 (0-1, y dari bawah): render potongan kecil saja
    sc.render.use_border=sc.render.use_crop_to_border=True; sc.render.border_min_x,sc.render.border_max_x,sc.render.border_min_y,sc.render.border_max_y=map(float,os.environ['KOTAK'].split(','))
for f in frames:
    fn=f"{out}/{f:05d}.jpg"
    if mode in('anim','anim60') and os.path.exists(fn) and os.path.getsize(fn)>1000: continue
    t0=time.time(); sc.frame_set((f+1)//2 if mode=='anim60' else f,subframe=.5 if mode=='anim60' and f%2==0 else 0.); RINCI and gerak_orang((sc.frame_current_final-1)/FPS); sc.render.filepath=fn+".tmp.jpg"; bpy.ops.render.render(write_still=True); os.replace(fn+".tmp.jpg",fn); print("FRAME",f,round(time.time()-t0,1),flush=True)
def foto_(daftar,out,pct=60,spp=8,kotak=None):      # dipakai mode siaga: foto di detik-detik tertentu
    sc.render.resolution_x,sc.render.resolution_y=round(1080*pct/100),round(1920*pct/100); cy.samples=spp; sc.render.use_border=sc.render.use_crop_to_border=bool(kotak)
    if kotak: sc.render.border_min_x,sc.render.border_max_x,sc.render.border_min_y,sc.render.border_max_y=kotak
    for t_ in daftar: t0=time.time(); sc.frame_set(round(t_*FPS)+1); RINCI and gerak_orang(t_); sc.render.filepath=f"{out}/{t_:05.2f}.jpg"; bpy.ops.render.render(write_still=True); print("FOTO",t_,round(time.time()-t0,1),flush=True)
if mode=='siaga':      # siaga <folder>: adegan dimuat sekali, lalu menjalankan <folder>/perintah.py tiap kali muncul
    import traceback; print('SIAP',flush=True)
    while True:
        p_=argv[1]+'/perintah.py'
        if os.path.exists(p_):
            x_=open(p_).read(); os.remove(p_)
            try: exec(compile(x_,'perintah','exec'),globals())
            except Exception: traceback.print_exc()
            print('SELESAI',flush=True)
        time.sleep(.3)
