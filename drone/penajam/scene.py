"""Drone POV Astra Daihatsu Penajam (Petung). Memakai material, mobil, orang & langit dari drone/scene.py.
python drone/penajam/scene.py still <nama,nama> <folder> [skala%] [spp]
Sumbu: x = sejajar jalan (kanan bila menghadap dealer), y = menjauhi jalan ke arah dealer. Ukuran ditaksir dari Street View."""
import os, sys
D0=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); __file__=D0+'/scene.py'
_src=open(D0+'/scene.py').read(); exec(compile(_src[:_src.index('# ================= medan (peta asli)')],D0+'/scene.py','exec'))
import time
R=random.Random(5); G5=np.random.default_rng(5)
# ================= material bersih =================
def beton_mat():
    s=M('beton'); b=s.n("ShaderNodeBsdfPrincipled"); g=s.n("ShaderNodeNewGeometry").outputs[0]
    def nz(sc,det,vec=g): n=s.n("ShaderNodeTexNoise"); n.inputs['Scale'].default_value=sc; n.inputs['Detail'].default_value=det; s.l(vec,n.inputs['Vector']); return n.outputs[0]
    vm=s.n("ShaderNodeVectorMath",operation='MULTIPLY'); vm.inputs[1].default_value=(9,170,9); s.l(g,vm.inputs[0]); sapu=nz(1,3,vm.outputs[0]); a,h=nz(.55,6),nz(38,4)
    sn=s.n("ShaderNodeVectorMath",operation='SNAP'); sn.inputs[1].default_value=(3.725,2.35,50); s.l(g,sn.inputs[0]); wn=s.n("ShaderNodeTexWhiteNoise"); s.l(sn.outputs[0],wn.inputs['Vector'])
    f=s.math('ADD',s.math('ADD',s.math('MULTIPLY',a,.80),s.math('MULTIPLY',h,.35)),s.math('ADD',s.math('MULTIPLY',wn.outputs[0],.16),s.math('MULTIPLY',sapu,.22))); r=s.n("ShaderNodeMapRange"); s.l(f,r.inputs[0]); r.inputs[1].default_value=.52; r.inputs[2].default_value=1.02
    s.l(s.mixc(r.outputs[0],(.475,.470,.455),(.655,.650,.632)),b.inputs['Base Color']); q=s.n("ShaderNodeMapRange"); s.l(a,q.inputs[0]); q.inputs[3].default_value=.42; q.inputs[4].default_value=.68; s.l(q.outputs[0],b.inputs['Roughness'])
    bp=s.n("ShaderNodeBump"); bp.inputs['Strength'].default_value=.30; bp.inputs['Distance'].default_value=.006; s.l(s.math('ADD',sapu,s.math('MULTIPLY',h,.6)),bp.inputs['Height']); s.l(bp.outputs[0],b.inputs['Normal']); return s.finish(b.outputs[0])
def halus_mat(name,col,col2,sk=.6,rough=.5,bs=.0,bsk=60,spec=.5,coat=0,kuat=1.):   # warna bersih dengan variasi sangat halus + tekstur mikro
    s=M(name); b=s.n("ShaderNodeBsdfPrincipled"); g=s.n("ShaderNodeNewGeometry").outputs[0]
    n=s.n("ShaderNodeTexNoise"); n.inputs['Scale'].default_value=sk; n.inputs['Detail'].default_value=4; s.l(g,n.inputs['Vector']); r=s.n("ShaderNodeMapRange"); s.l(n.outputs[0],r.inputs[0]); r.inputs[1].default_value=.35; r.inputs[2].default_value=.65; s.l(s.mixc(r.outputs[0],col,col2),b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=spec; b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.06
    if bs: k=s.n("ShaderNodeTexNoise"); k.inputs['Scale'].default_value=bsk; k.inputs['Detail'].default_value=3; s.l(g,k.inputs['Vector']); bp=s.n("ShaderNodeBump"); bp.inputs['Strength'].default_value=bs; bp.inputs['Distance'].default_value=.01; s.l(k.outputs[0],bp.inputs['Height']); s.l(bp.outputs[0],b.inputs['Normal'])
    return s.finish(b.outputs[0])
def aspal2():      # aspal baru: hitam, bersih tanpa debu, butiran halus, memantulkan langit & lampu
    s=M('aspal2'); b=s.n("ShaderNodeBsdfPrincipled"); g=s.n("ShaderNodeNewGeometry").outputs[0]
    def nz(sc_,det,a,z): mp=s.n("ShaderNodeMapping"); mp.inputs[3].default_value=sc_; s.l(g,mp.inputs[0]); n=s.n("ShaderNodeTexNoise"); n.inputs['Scale'].default_value=1; n.inputs['Detail'].default_value=det; s.l(mp.outputs[0],n.inputs[0]); r=s.n("ShaderNodeMapRange"); s.l(n.outputs[0],r.inputs[0]); r.inputs[1].default_value=a; r.inputs[2].default_value=z; return r.outputs[0]
    gr=s.math('ADD',s.math('MULTIPLY',nz((55,55,55),3,.3,.7),.55),s.math('MULTIPLY',nz((170,170,170),2,.35,.65),.45)); s.l(s.mixc(gr,(.0045,.0048,.0055),(.017,.0175,.019)),b.inputs['Base Color'])
    r=s.n("ShaderNodeMapRange"); s.l(gr,r.inputs[0]); r.inputs[3].default_value=.24; r.inputs[4].default_value=.40; s.l(r.outputs[0],b.inputs['Roughness']); b.inputs['Specular IOR Level'].default_value=.62; b.inputs['Coat Weight'].default_value=.35; b.inputs['Coat Roughness'].default_value=.16
    bp=s.n("ShaderNodeBump"); bp.inputs['Strength'].default_value=.22; bp.inputs['Distance'].default_value=.006; s.l(gr,bp.inputs['Height']); s.l(bp.outputs[0],b.inputs['Normal']); return s.finish(b.outputs[0])
def kain(name,col,tex=None,doff=False,nyala=0.):   # kain tenda: sedikit tembus cahaya
    s=M(name); c=s.tex(tex).outputs[0] if tex else col; b=s.n("ShaderNodeBsdfPrincipled"); t=s.n("ShaderNodeBsdfTranslucent")
    if tex: s.l(c,b.inputs['Base Color']); s.l(c,t.inputs[0])
    else: b.inputs['Base Color'].default_value=(*col,1); t.inputs[0].default_value=(*[min(1,v*1.25) for v in col],1)
    b.inputs['Roughness'].default_value=.9 if doff else .45; b.inputs['Specular IOR Level'].default_value=.06 if doff else .5
    if nyala: b.inputs['Emission Strength'].default_value=nyala; (s.l(c,b.inputs['Emission Color']) if tex else setattr(b.inputs['Emission Color'],'default_value',(*col,1)))
    m=s.n("ShaderNodeMixShader"); m.inputs[0].default_value=.12 if doff else .30; s.l(b.outputs[0],m.inputs[1]); s.l(t.outputs[0],m.inputs[2]); return s.finish(m.outputs[0])
def daun_mat():
    s=M('leaf'); a=s.n("ShaderNodeVertexColor",layer_name="Col").outputs[0]; oi=s.n("ShaderNodeObjectInfo"); hs=s.n("ShaderNodeHueSaturation"); s.l(a,hs.inputs['Color']); s.l(s.math('ADD',s.math('MULTIPLY',oi.outputs['Random'],.055),.468),hs.inputs['Hue']); s.l(s.math('ADD',s.math('MULTIPLY',s.math('FRACT',s.math('MULTIPLY',oi.outputs['Random'],7.3)),.6),.75),hs.inputs['Value']); hs.inputs['Saturation'].default_value=.88; a=hs.outputs[0]; b=s.n("ShaderNodeBsdfPrincipled"); s.l(a,b.inputs['Base Color']); b.inputs['Roughness'].default_value=.42; t=s.n("ShaderNodeBsdfTranslucent"); s.l(s.mixc(1,a,(1.5,1.5,.55),'MULTIPLY'),t.inputs[0]); m=s.n("ShaderNodeMixShader"); m.inputs[0].default_value=.38; s.l(b.outputs[0],m.inputs[1]); s.l(t.outputs[0],m.inputs[2]); return s.finish(m.outputs[0])
MT.update(alum=mat('alum',(.72,.73,.75),.28,metal=.8), kayutua=mat('kayutua',(.075,.045,.03),.5), pintuc=mat('pintuc',(.13,.065,.04),.35,coat=.4), marun=mat('marun',(.26,.03,.035),.45), sengp=mat('sengp',(.80,.82,.83),.3,metal=.2), cat=halus_mat('cat',(.865,.875,.885),(.805,.815,.84),.45,.46,.20,150), gorden=mat('gorden',(.30,.33,.36),.10,spec=1,coat=1), gorden2=mat('gorden2',(.20,.225,.25),.10,spec=1,coat=1), beton=beton_mat(), aspal2=aspal2(), lis=mat('lis',(.62,.022,.04),.3,coat=.6), abu=halus_mat('abu',(.20,.21,.225),(.17,.18,.195),.5,.4),
 putihcat=mat('putihcat',(.85,.85,.83),.55), kuningcat=mat('kuningcat',(.90,.42,.02),.55), besi=mat('besi',(.022,.024,.028),.32,metal=.3,spec=.7), biru=mat('biru',(.10,.27,.50),.38), krem=halus_mat('krem',(.86,.76,.55),(.80,.70,.50),.5,.6), oranye=halus_mat('oranye',(.80,.36,.14),(.74,.32,.12),.5,.6), pasir=halus_mat('pasir',(.50,.42,.31),(.42,.35,.25),.7,.9,.3,30),
 tendam=kain('tendam',(.70,.006,.016),None,True,.10), tendap=kain('tendap',(.90,.90,.90),None,True), tendas=kain('tendas',(.50,.004,.012),None,True,.05), tendat=kain('tendat',None,'pnj_tenda',True,.14), jaring=kain('jaring',(.03,.30,.20)), umbul=kain('umbul',None,'pnj_umbul',True,.10),
 papan=mat('papan',(1,1,1),.75,tex='pnj_papan',etex='pnj_papan',ealways=.10,spec=.15), kotak=mat('kotak',(1,1,1),.22,tex='pnj_kotak',etex='pnj_kotak',ealways=.15,coat=.6), nama=mat('nama',(1,1,1),.25,tex='pnj_nama',coat=.5), sp1=mat('sp1',(1,1,1),.5,tex='pnj_sp1'), sp2=mat('sp2',(1,1,1),.5,tex='pnj_sp2'), sp3=mat('sp3',(1,1,1),.5,tex='pnj_sp3'), van=mat('van',(1,1,1),.25,tex='pnj_van',coat=1),
 seng=mat('seng',(.42,.60,.66),.35,metal=.4), kaca2=mat('kaca2',(.070,.095,.125),.03,spec=1,coat=1), lantaid=mat('lantaid',(.62,.60,.56),.06,spec=.8), dindingd=mat('dindingd',(.82,.80,.76),.6), lampud=mat('lampud',(1,1,1),.5,ealways=4.5,ecol=(1,.94,.84)))
_lm=daun_mat(); MT['leaf']=_lm
for o_ in (*TREES,*PALMS):
    for k_,m_ in enumerate(o_.data.materials):
        if m_ and m_.name.startswith('leaf'): o_.data.materials[k_]=_lm
UVF=[(0,0),(1,0),(1,1),(0,1)]
def muka(b,m,x0,x1,y,z0,z1,uv=UVF): b.quad(m,(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1),uv)     # panel menghadap jalan (-y)

PENUH=os.environ.get("JALUR")=="penuh"
# ================= tanah & jalan =================
DX=210.; SPX,JSX=150.+DX,188.+DX               # simpang Silkar: SPX = titik Street View di depan Sonic Chicken, JSX = tengah Jl. Silkar (jarak ke dealer dipadatkan dari +-600 m)
def tz(x): u=min(1,max(0,(x-206-DX)/125)); return 9.*u*u*(3-2*u) if PENUH else 0.      # jalan dari arah Petung menurun ke simpang
T=Batch(); GL=0.0; H0=.55      # halaman dealer sedikit lebih tinggi dari jalan
T.quad('soil',(-700,-700,-.06),(700,-700,-.06),(700,700,-.06),(-700,700,-.06))
XU=205.+DX if PENUH else 500.; T.quad('aspal2',(-500,-5.4,.02),(XU,-5.4,.02),(XU,3.6,.02),(-500,3.6,.02))
for ya,yb,yg in ((3.6,3.85,3.30),(-5.65,-5.4,-5.10)):
    for a_,b_ in (((-500,JSX-11),(JSX+11,XU)) if PENUH and ya<0 else ((-500,XU),)): T.box('beton',a_,b_,ya,yb,-.05,.045)
    for i in range(-130,142): x=i*3.0; (x<XU-2 and not(PENUH and ya<0 and abs(x+1-JSX)<9)) and T.quad('putihcat',(x,yg-.05,.026),(x+1.9,yg-.05,.026),(x+1.9,yg+.05,.026),(x,yg+.05,.026))
for i in range(-60,64): x=i*6.5; x<XU-4 and T.quad('kuningcat',(x,-.965,.027),(x+3.2,-.965,.027),(x+3.2,-.835,.027),(x,-.835,.027))
# halaman dealer: beton terang bersih + nat, jalan masuk landai di kanan
XL,XR,YP,YF=-12.4,16.6,6.3,16.0
T.box('beton',XL,XR+1.2,YP,YF+17,-.3,H0)
T.add('beton',[(4.0,3.85,.045),(13.4,3.85,.045),(13.4,YP,H0),(4.0,YP,H0)],[(0,1,2,3)])
for x in np.arange(XL+3,XR+1,3.1): T.box('abu',x-.008,x+.008,YP,YF,H0,H0+.002)
for y in (YP+3.2,YP+6.4): T.box('abu',XL,XR+1.2,y-.008,y+.008,H0,H0+.002)
for x in (7.1,10.3): T.box('abu',x-.008,x+.008,3.86,YP,-.2,.045) if False else T.quad('abu',(x-.012,3.85,.05),(x+.012,3.85,.05),(x+.012,YP,H0+.004),(x-.012,YP,H0+.004))
for k in range(5): x=-6.6+k*2.75; T.quad('putihcat',(x-.05,8.1,H0+.004),(x+.05,8.1,H0+.004),(x+.05,12.9,H0+.004),(x-.05,12.9,H0+.004))
# parkir paving ruko sebelah kiri + jalur seberang
T.box('paving',-28,-14.0,4.6,22.2,-.2,.16); pass
T.build('tanah')

# ================= gedung dealer =================
G=Batch(); F1=H0+3.75; HT=9.9; YB=YF+15
G.box('cat',XL+.4,XR-.6,YF-.0,YB,F1-.05,HT,top='beton')                   # lantai 2 (menonjol ke depan)
for a in ((XL+.4,XR-.6,YF,YF+.22),(XL+.4,XR-.6,YB-.22,YB),(XL+.4,XL+.62,YF+.22,YB-.22),(XR-.82,XR-.6,YF+.22,YB-.22)): G.box('cat',*a,HT,HT+.12)
G.box('cat',XL+.32,XR-.52,YF-.09,YB+.08,HT+.12,HT+.26); [G.box('beton',XL+.4,XR-.6,YF-.006,YF,z_-.008,z_+.008) for z_ in (6.0+1.35,8.65)]; [G.box('beton',x_-.008,x_+.008,YF-.006,YF,F1+.12,HT) for x_ in (-8.0,-4.0,0.6,5.6,9.0,12.4)]
G.box('cat',XL+.3,XR-.5,YF-.10,YF+.1,F1-.16,F1+.12); pass
YG=YF+1.35                                                                 # muka lantai 1 mundur, terlindung lantai 2
def jendela(x0,x1,z0,z1,n,y=YF,kisi=False):   # kusen abu tua, daun jendela, ambang & topi beton
    G.box('abu',x0-.09,x1+.09,y-.07,y+.05,z0-.09,z1+.09); G.box('kaca2',x0,x1,y-.085,y+.02,z0,z1); w_=x1-x0; q0=.20+.07*math.sin(x0*7.3); q1=.18+.08*math.sin(x0*3.1+1)      # gorden di balik kaca, bukaannya beda-beda
    for a_,b_ in ((x0+.02,x0+w_*q0),(x1-w_*q1,x1-.02)):
        k_=max(3,int((b_-a_)/.055)); [G.quad('gorden' if i%2 else 'gorden2',(a_+(b_-a_)*i/k_,y-.0868,z0+.02),(a_+(b_-a_)*(i+1)/k_,y-.0868,z0+.02),(a_+(b_-a_)*(i+1)/k_,y-.0868,z1-.02),(a_+(b_-a_)*i/k_,y-.0868,z1-.02)) for i in range(k_)]
    for k in range(n+1): x=x0+(x1-x0)*k/n; G.box('besi',x-.035,x+.035,y-.12,y,z0,z1)
    G.box('besi',x0,x1,y-.115,y,z0+(z1-z0)*.72,z0+(z1-z0)*.72+.05); G.box('cat',x0-.28,x1+.28,y-.55,y+.02,z1+.22,z1+.31); G.box('cat',x0-.2,x1+.2,y-.20,y,z0-.20,z0-.09)
jendela(-11.6,-10.7,5.35,6.95,2); jendela(-3.75,-2.1,5.35,6.95,4)
for x in (6.7,9.35,11.95,14.35): jendela(x,x+1.15,5.35,6.95,3)
# papan besar
G.box('abu',-9.75,-4.35,YF-.22,YF-.02,4.98,7.32); muka(G,'papan',-9.68,-4.42,YF-.235,5.05,7.25); G.box('cat',-10.0,-4.1,YF-.62,YF,7.44,7.56)
for x in (-8.8,-7.05,-5.3): cap(G,'besi',(x,YF-.5,7.50),(x,YF-.95,7.62),.02,.02,6); cap(G,'besi',(x,YF-.95,7.66),(x,YF-1.08,7.52),.07,.10,10)
def ac(x,z,y=YF): 
    G.box('putihcat',x-.42,x+.42,y-.42,y-.08,z,z+.60); cakram(G,'abu',x-.10,y-.425,z+.30,.23,.012,24)
    for k in range(7): G.box('besi',x-.32,x+.12,y-.45,y-.44,z+.10+k*.066,z+.112+k*.066)
    for sx in (-.3,.3): G.box('besi',x+sx-.02,x+sx+.02,y-.4,y,z-.05,z)
[ac(x_,HT+.05,y_) for x_,y_ in ((-9,25),(-7.4,25))]; [(G.box('besi',x_-.6,x_+.6,26.4,27.6,HT,HT+.5),G.cyl('oranye',x_,27,.55,.55,HT+.5,HT+1.6,16),G.cyl('oranye',x_,27,.55,.12,HT+1.6,HT+1.85,16)) for x_ in (6.9,8.5)]; ac(-10.25,4.45); ac(-3.88,4.62); ac(2.3,5.0); cap(G,'besi',(2.6,YF-.05,5.6),(2.6,YF-.05,6.9),.025,.025,6); [cap(G,'cat',(x,YF-.06,F1),(x,YF-.06,HT-.3),.05,.05,8) for x in (-1.6,.9)]
# lantai 1: showroom kaca di kiri, kantor + bengkel di kanan
# lorong tembus ke belakang di tengah (lantai 2 tetap menyambung di atasnya)
LA,LB=1.4,5.4
G.box('cat',XL+.404,XL+.75,YG-1.3,YB-.004,H0,F1-.05); G.box('cat',XR-.95,XR-.604,YG-1.3,YB-.004,H0,F1-.05); G.box('dindingd',-1.75,-1.5,YG,YB,H0,F1)
for x0_,x1_ in ((XL+.4,LA-.03),(LB+.03,XR-.6)): G.box('cat',x0_+.02,x1_-.02,YB-.3,YB-.02,H0,F1)
for x0_,x1_ in ((LA-.35,LA),(LB,LB+.35)): G.box('cat',x0_,x1_,YF+.02,YB-.04,H0,F1)
for y_ in (YF+5,YF+10,YB-.4): G.box('cat',LA-.02,LB+.02,y_,y_+.4,F1-.4,F1)
for x in (-1.85,12.0): G.box('cat',x-.2,x+.2,YF-.0,YF+.42,H0,F1)
for x0_,x1_ in ((XL+.4,LA-.03),(LB+.03,XR-.6)): G.box('cat',x0_,x1_,YG-.08,YG+.12,F1-.92,F1)
for x0,n in ((-11.1,7),(-6.2,8),(-1.2,4),(6.2,10),(12.5,6)):                  # deret lubang angin
    for k in range(n): x=x0+k*.52; G.box('besi',x,x+.24,YG-.10,YG-.05,F1-.60,F1-.26); G.box('cat',x-.05,x+.29,YG-.13,YG-.07,F1-.25,F1-.20)
ZK=F1-.92
# dua bukaan kaca penuh (tanpa rolling door): bingkai merah, kusen aluminium, pintu kaca dua daun
PT=(-7.15,-6.65)      # pilar putih di antara dua bukaan
G.box('cat',PT[0],PT[1],YG-.16,YG+.25,H0,F1-.02)
for x0,x1,pintu in ((XL+.75,PT[0],False),(PT[1],-1.75,True)):
    G.box('lis',x0,x1,YG-.14,YG-.02,ZK-.34,ZK); G.box('lis',x0,x0+.26,YG-.14,YG-.02,H0,ZK-.34); G.box('lis',x1-.26,x1,YG-.14,YG-.02,H0,ZK-.34)
    a,c=x0+.26,x1-.26; zt=ZK-.34; n=4; X=[a+(c-a)*k/n for k in range(n+1)]
    for g0,g1,gz in (((a,X[1],H0+.08),(X[3],c,H0+.08),(X[1],X[3],H0+2.12)) if pintu else ((a,c,H0+.08),)): G.quad('glass',(g0,YG,gz),(g1,YG,gz),(g1,YG,zt),(g0,YG,zt))
    for x in X: G.box('alum',x-.03,x+.03,YG-.06,YG+.03,H0+(2.12 if pintu and x==X[2] else 0),zt)
    for z in (H0+.06,H0+2.12,zt-.03): G.box('alum',a,c,YG-.055,YG+.025,z-.035,z+.035)
    if pintu:
        DAUN=[]                       # dua daun pintu kaca berengsel, bisa dibuka ke luar
        for s_,xe in ((1,X[1]),(-1,X[3])):
            P_=Batch(); w_=X[2]-X[1]-.01; q_=lambda a_,b_: (min(s_*a_,s_*b_),max(s_*a_,s_*b_))
            P_.quad('glass',(q_(.03,w_)[0],0,.18),(q_(.03,w_)[1],0,.18),(q_(.03,w_)[1],0,2.06),(q_(.03,w_)[0],0,2.06)); P_.box('alum',*q_(.03,w_),-.03,.03,.02,.20); P_.box('alum',*q_(.03,w_),-.03,.03,2.02,2.08); P_.box('alum',*q_(.03,.09),-.03,.03,.02,2.08); P_.box('alum',*q_(w_-.06,w_),-.03,.03,.02,2.08)
            for y_ in (-.09,.09): cap(P_,'logam',(s_*(w_-.11),y_,.75),(s_*(w_-.11),y_,1.55),.016,.016,8); [cap(P_,'logam',(s_*(w_-.11),0,z_),(s_*(w_-.11),y_,z_),.010,.010,6) for z_ in (.80,1.50)]
            for z_ in (.35,1.05,1.75): P_.cyl('logam',0,-.03,.014,.014,z_,z_+.09,8)
            o_=P_.build('daunpintu',True,('alum','logam')); o_.location=(xe,YG,H0+.0); DAUN.append((o_,-s_))
        def pintu_buka(t):          # membuka halus saat kamera mendekat
            u=min(1,max(0,(t-21.3)/2.6)) if os.environ.get('JALUR')=='penuh' else 0; u=u*u*(3-2*u)
            for o_,sg_ in DAUN: o_.rotation_euler[2]=sg_*1.62*u
        G.box('abu',X[1]+.1,X[3]-.1,YG-.70,YG-.15,H0+.10,H0+.112)
G.box('beton',XL+.75,-1.75,YG-.75,YG-.02,H0,H0+.10)
G.box('cat',-1.5,LA-.03,YG,YG+.2,H0,ZK); G.box('cat',LB+.03,XR-.6,YG,YG+.2,H0,ZK)
def teralis(x0,x1,z0,z1):
    G.box('abu',x0-.08,x1+.08,YG-.06,YG+.02,z0-.08,z1+.08); G.box('kaca2',x0,x1,YG-.07,YG,z0,z1)
    for k in range(int((x1-x0)/.16)+1): x=x0+k*.16; G.box('besi',x-.009,x+.009,YG-.13,YG-.112,z0,z1)
    for z in (z0,(z0+z1)/2,z1): G.box('besi',x0,x1,YG-.135,YG-.108,z-.015,z+.015)
teralis(-.9,.8,H0+.85,ZK-.15); teralis(13.0,14.9,H0+.7,ZK-.15); G.box('marun',12.85,15.05,YG-.05,YG+.01,H0+.55,ZK-.02)
for x0_,x1_ in ((6.45,7.35),(9.95,10.85)): G.box('kayutua',x0_-.1,x1_+.1,YG-.07,YG+.01,H0+.35,ZK-.1); G.box('kaca2',x0_,x1_,YG-.09,YG,H0+.45,ZK-.2); G.box('kayutua',(x0_+x1_)/2-.03,(x0_+x1_)/2+.03,YG-.11,YG,H0+.45,ZK-.2)
G.box('kayutua',7.85,9.45,YG-.08,YG+.01,H0+.05,ZK-.12)      # pintu cokelat dua daun berpanel
for x0_ in (7.95,8.70):
    for z_ in (H0+.18,H0+.88,H0+1.55): G.box('pintuc',x0_+.05,x0_+.60,YG-.115,YG-.07,z_,z_+.56)
for x_ in (8.58,8.72): G.box('logam',x_-.012,x_+.012,YG-.17,YG-.13,H0+1.0,H0+1.45)
for x0_ in (7.38,9.47):                                       # pintu lipat besi terbuka di kiri-kanan
    for k in range(8): G.box('besi',x0_+k*.062,x0_+k*.062+.022,YG-.17,YG-.13,H0+.08,ZK-.14)
    for z_ in (H0+.1,H0+1.25,ZK-.17): G.box('besi',x0_,x0_+.46,YG-.18,YG-.12,z_,z_+.04)
G.box('beton',7.2,10.1,YG-1.2,YG,H0,H0+.09)
for x0_,x1_ in ((XL+.4,LA-.03),(LB+.03,XR-.6)): G.box('beton',x0_,x1_,YG-.03,YG+.0,H0,H0+.20)
# kanopi seng putih di depan pintu kantor, tiang bersiku
G.box('sengp',5.75,12.1,YF-2.6,YF+1.0,H0+2.92,H0+2.98); [G.box('sengp',5.75+k*.254,5.80+k*.254,YF-2.6,YF+1.0,H0+2.98,H0+3.01) for k in range(26)]
for x in (5.9,11.95): cap(G,'putihcat',(x,YF-2.45,H0),(x,YF-2.45,H0+2.9),.045,.045,8); cap(G,'putihcat',(x,YF-2.45,H0+2.2),(x+(.7 if x<8 else -.7),YF-2.45,H0+2.9),.03,.03,6); cap(G,'putihcat',(x,YF-2.45,H0+2.88),(x,YF+.9,H0+2.88),.03,.03,6)
cap(G,'putihcat',(5.8,YF-2.45,H0+2.88),(12.05,YF-2.45,H0+2.88),.035,.035,6)
G.build('dealer',True,('abu',))
# isi showroom
LATER_DALAM=True

# ================= tenda, mobil servis, tiang logo, pagar =================
def spanduk(b,m,x0,x1,y,z0,z1,sd):     # kain vinil: keliman, lubang mata ayam, tali, tarikan & kerut
    g=np.random.default_rng(sum(map(ord,sd))); nx,nz=64,14; n=max(3,round((x1-x0)/.75)); f1,f2=g.uniform(0,6.28,2)
    def pt(i,j): u,v=i/nx,j/nz; q=abs(((u*n)%1)-.5)*2; k=(1-q)*(v**3+(1-v)**3); yy=y-.012*math.sin(u*9+f1+v*2)-.016*k*math.cos((u*n)*6.28)-.010*math.sin(u*23+f2-v*4)*(1-abs(2*v-1)); return (x0+(x1-x0)*u,yy,z0+(z1-z0)*v-.014*(1-q)*(2*v-1)-(.018*math.sin(math.pi*u) if v<.5 else .010*math.sin(math.pi*u)))
    V=[pt(i,j) for j in range(nz+1) for i in range(nx+1)]; F=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(nz) for i in range(nx)]; b.add(m,V,F,[[((k%(nx+1))/nx,(k//(nx+1))/nz) for k in f] for f in F])
    for v_ in (0,1):
        for k in range(n+1):
            x=x0+.035+(x1-x0-.07)*k/n; z=(z0+.035) if v_==0 else (z1-.035); cakram(b,'alum',x,y-.022,z,.017,.006,12); cakram(b,'hitamk2',x,y-.026,z,.008,.004,8); zt=H0+.42 if v_==0 else H0+1.32; cap(b,'putihcat',(x,y-.02,z),(x+g.uniform(-.03,.03),YP-.025,zt),.0045,.0045,5); cap(b,'putihcat',(x-.012,YP-.03,zt-.03),(x+.012,YP-.03,zt+.03),.006,.006,5)
MT.setdefault('hitamk2',mat('hitamk2',(.022,.022,.026),.6)); K=Batch(); tx0,tx1,ty0,ty1=-6.7,2.9,8.0,13.1; ZE,ZR=H0+2.55,H0+3.95; nk=28; ns=3
def lengkungtenda(u,v):   # u 0..1 menyeberang (y), v sepanjang x; melengkung + sedikit kendur di antara rangka
    y=ty0+(ty1-ty0)*u; z=ZE+(ZR-ZE)*math.sin(math.pi*u)**.75; seg=(v*ns)%1; z-=.10*math.sin(math.pi*seg)*math.sin(math.pi*u); return (tx0+(tx1-tx0)*v,y,z)
nv=39; V=[lengkungtenda(i/nk,j/nv) for j in range(nv+1) for i in range(nk+1)]
K.add('tendam',V,[(j*(nk+1)+i,j*(nk+1)+i+1,(j+1)*(nk+1)+i+1,(j+1)*(nk+1)+i) for j in range(nv) for i in range(nk)])      # merah polos sesuai foto
for j in (13,26):      # jahitan antar lembar
    for i in range(nk): p_,q_=V[j*(nk+1)+i],V[j*(nk+1)+i+1]; K.quad('tendas',(p_[0]-.03,p_[1],p_[2]+.006),(p_[0]+.03,p_[1],p_[2]+.006),(q_[0]+.03,q_[1],q_[2]+.006),(q_[0]-.03,q_[1],q_[2]+.006))
for x in (tx0,tx1):                                                        # ujung tenda: merah + pita putih
    P=[lengkungtenda(i/nk,0 if x==tx0 else 1) for i in range(nk+1)]
    for i in range(nk): a,b_=P[i],P[i+1]; f=lambda p,k:(x,ty0+.25+(p[1]-ty0)*(1-.5/(ty1-ty0)),ZE+(p[2]-ZE)*k); K.quad('tendap',f(a,.70),f(b_,.70),b_,a); K.quad('tendam',(x,a[1],ZE),(x,b_[1],ZE),f(b_,.70),f(a,.70))
for y in (ty0,ty1): K.quad('tendat',(tx0,y-.01*(1 if y==ty0 else -1),ZE-.55),(tx1,y-.01,ZE-.55),(tx1,y-.01,ZE),(tx0,y-.01,ZE),[(0,0),(2,0),(2,1),(0,1)])
for x,a_,b_ in ((tx0,ty1,ty0),(tx1,ty0,ty1)): K.quad('tendat',(x,a_,ZE-.55),(x,b_,ZE-.55),(x,b_,ZE),(x,a_,ZE),[(0,0),(1.06,0),(1.06,1),(0,1)])
for x in np.linspace(tx0,tx1,ns+1):
    for y in (ty0+.05,ty1-.05): K.box('putihcat',x-.035,x+.035,y-.035,y+.035,H0,ZE); K.box('abu',x-.11,x+.11,y-.11,y+.11,H0,H0+.03)
    P=[lengkungtenda(i/nk,(x-tx0)/(tx1-tx0)) for i in range(nk+1)]
    for a,b_ in zip(P,P[1:]): cap(K,'putihcat',(a[0],a[1],a[2]-.05),(b_[0],b_[1],b_[2]-.05),.025,.025,5)
for x in (tx0,tx1):                                                        # tirai kaki tenda diikat rapi
    for y in (ty0+.05,ty1-.05): k_=.34 if x==tx1 and y<10 else 1; cap(K,'tendam',(x,y,ZE-.6),(x,y,H0+1.25),.16*k_,.06*max(k_,.75),14); cap(K,'tendap',(x,y,H0+1.25),(x,y,H0+.1),.05*max(k_,.85),.13*k_,14)      # sudut yang dilewati kamera diikat lebih ramping
# atap jaring hijau untuk mobil servis
for x in (-12.1,-7.3):
    for y in (6.9,10.6): cap(K,'biru',(x,y,H0),(x,y,H0+2.55+(.3 if x>-9 else 0)),.035,.035,8)
n=14
for i in range(n):
    f=lambda u:(-12.3+5.2*u,H0+2.57+.32*u-.10*math.sin(math.pi*u)); (xa,za),(xb,zb)=f(i/n),f((i+1)/n); K.quad('jaring',(xa,6.7,za),(xb,6.7,zb),(xb,10.8,zb),(xa,10.8,za))
for y in (6.9,10.6): cap(K,'biru',(-12.1,y,H0+2.55),(-7.3,y,H0+2.85),.028,.028,6)
# tiang logo Daihatsu
sx,sy=3.35,6.75
cap(K,'abu',(sx,sy,0),(sx,sy,6.15),.075,.075,12); K.box('beton',sx-.35,sx+.35,sy-.35,sy+.35,-.1,.62)
K.box('putihcat',sx-1.05,sx+1.05,sy-.19,sy+.19,4.05,5.95); 
for sg in (1,-1): a,c=(sx-.97,sx+.97) if sg>0 else (sx+.97,sx-.97); y=sy-sg*.196; K.quad('kotak',(a,y,4.13),(c,y,4.13),(c,y,5.87),(a,y,5.87),UVF); K.quad('nama',(a,y,3.32),(c,y,3.32),(c,y,3.80),(a,y,3.80),UVF)
K.box('putihcat',sx-1.05,sx+1.05,sy-.19,sy+.19,3.25,3.87)
# pagar besi hitam di atas tembok rendah + spanduk
K.box('cat',XL,2.7,YP-.10,YP+.10,-.2,H0+.18); K.box('abu',XL-.02,2.72,YP-.14,YP+.14,H0+.18,H0+.25)
for x in np.arange(XL+.1,2.7,.135): K.box('besi',x-.011,x+.011,YP-.011,YP+.011,H0+.25,H0+1.42)
for z in (H0+.42,H0+1.32): K.box('besi',XL,2.7,YP-.02,YP+.02,z-.025,z+.025)
K.box('besi',XL,2.7,YP-.035,YP+.035,H0+1.42,H0+1.49)
for x in np.linspace(XL,2.7,6): K.box('besi',x-.05,x+.05,YP-.05,YP+.05,H0+.2,H0+1.62); K.box('besi',x-.065,x+.065,YP-.065,YP+.065,H0+1.62,H0+1.66)
for m_,x0,x1 in (('sp2',-10.6,-6.7),('sp1',-6.2,-1.3),('sp3',-.8,1.5)):
    spanduk(K,m_,x0,x1,YP-.17,H0+.12,H0+1.34,m_)
K.box('cat',XL-.02,XL+.18,YP,YF+1,-.2,H0+1.9); K.box('abu',XL-.05,XL+.21,YP,YF+1,H0+1.9,H0+1.97)       # tembok samping kiri
K.build('kelengkapan',True,('tendam','tendap','biru','abu','putihcat'))
FL=Batch()
for x,y,h in ((-11.9,5.75,6.6),(2.2,5.62,6.2)): cap(FL,'putihcat',(x,y,0),(x,y,h),.035,.02,7); bendera(x+.03,y,1.75,.92,4.5,'umbul',(0,0,1,1),-.35+.2*FIX.random(),.13,1.2+.3*FIX.random(),FIX.random(),8,12,.7)
FL.build('tiangumbul')
# mobil Daihatsu Mobile Service: kabin Gran Max + bodi van bersudut bulat
vx,vy,va=-9.7,8.75,math.pi; van=put_car(vx,vy,va,H0,'granmax',(.86,.87,.88)); B_=Batch(); w=.885
def cincinv(x,k=1.,zt=1.93): return [(x,-w*k,.52),(x,-w*k,1.0),(x,-w*.985*k,1.45),(x,-w*.93*k,zt-.13),(x,-w*.84*k,zt-.03),(x,-w*.6*k,zt+.02),(x,0,zt+.035),(x,w*.6*k,zt+.02),(x,w*.84*k,zt-.03),(x,w*.93*k,zt-.13),(x,w*.985*k,1.45),(x,w*k,1.0),(x,w*k,.52)]
st=[(.42,1.,1.90),(.3,1.02,1.93),(-1.9,1.02,1.93),(-2.02,.99,1.90),(-2.08,.93,1.84)]; Q=[cincinv(*q) for q in st]; nn=len(Q[0])
for a,b_ in zip(Q,Q[1:]):
    for i in range(nn-1):
        q=[a[i],b_[i],b_[i+1],a[i+1]]; samping=i in(0,1,2,9,10,11); uv=[((.42-p[0])/2.5 if p[1]>0 else 1-(-2.08-p[0])/-2.5*1,(p[2]-.52)/1.45) for p in q]
        uv=[((.42-p[0])/2.5,(p[2]-.52)/1.45) if p[1]<0 else (((.42-p[0])/2.5),(p[2]-.52)/1.45) for p in q]; B_.add('van' if samping else 'carputih',q,[(0,1,2,3)],[uv])
MT['carputih']=mat('carputih',(.86,.87,.88),.25,coat=1); B_.add('carputih',Q[0],[tuple(range(nn))]); B_.add('carputih',Q[-1],[tuple(range(nn))[::-1]])
B_.box('kaca2',-2.12,-2.05,-.58,.58,1.15,1.68); B_.box('abu',-2.14,-2.04,-.78,.78,.42,.56)
for sg in (-1,1): B_.box('tail',-2.10,-2.0,*sorted((sg*.66,sg*.78)),.75,1.10); cakram(B_,'tyre',-1.325,sg*.70,.315,.315,.11)
vb=B_.build('bodivan',True,('van','carputih')); vb.parent=van

# ================= mobil & orang di halaman =================
SRV=[]
for k,(n,c) in enumerate((('sigra',(.86,.87,.88)),('rocky',(.45,.46,.48)),('ayla',(.86,.42,.02)))): put_car(-5.2+k*2.95,10.45,-math.pi/2,H0+(.32 if k==0 else 0),n,c); k==0 and SRV.append(CARLIST[-1])
put_car(14.2,13.2,-math.pi/2-.05,H0,'rocky',(.86,.87,.88)); 
exec(compile(open(D0+'/penajam/motor.py').read(),'motor','exec')); motor('nmax',6.5,14.75,H0,-1.42); motor('scoopy',11.1,14.75,H0,-1.72,'b')
# 10 sales (5 pria, 5 wanita: 3 berjilbab, 2 tidak; 3 di antaranya di dalam showroom), 4 mekanik di tenda, 3 pengunjung
for a_ in (('p1',12.62,7.90,.80,'serah'),('tamu1',13.38,7.90,-.80,'terima'),('tamu2',14.05,8.45,-.70,'tepuk'),('w1',12.98,9.35,.02,'tepuk'),('p2',-10.15,14.7,1.45,'bicara'),('p3',-9.0,14.6,-1.65,'dengar'),('p4',6.15,8.7,.55,'sambut'),): hidup(a_[0],a_[1],a_[2],H0,a_[3],a_[4])
TW=3.6 if PENUH else 0; hidup('w2',6.6,11.2,H0,1.75,'diam',[(0,8.9,15.6),(2.2+TW,8.9,15.6),(4.4+TW,6.9,13.6),(6.7+TW,6.5,11.3),(99,6.5,11.3)])
for n_,x_,y_,a_,j_,dx_,dt_ in (('tamu3',4.75,14.1,3.0,'bicara',4.90,0),('w5',5.0,15.1,-.12,'dengar',4.55,.1)):      # detik 36-44 berjalan berdua lewat lorong ke parkiran belakang
    hidup(n_,x_,y_,H0,a_,j_,[(0,x_,y_),(36.2+dt_,x_,y_),(38.0+dt_,dx_,16.2+(.35 if dt_ else 0)),(51,dx_,30.2),(51.001,x_,y_),(99,x_,y_)] if PENUH else None)
if PENUH:                         # detik 41-52 di parkiran belakang: sales menunjukkan mobil ke pelanggan
    for n_,j_,p_,a_ in (('w4','bicara',((2.6,34.6),(.55,35.15)),1.15),('ngopi1','dengar',((3.5,34.3),(1.50,34.75)),-1.65)):
        r_=hidup(n_,*p_[1],H0,a_,j_,[(0,*p_[0]),(42.6,*p_[0]),(44.9,*p_[1]),(99,*p_[1])])
        if r_: r_['tampil']=(40.0,52.5)
# mobil diservis di tenda: diangkat dongkrak, satu roda dilepas
Kv=Batch(); MT.setdefault('besi',mat('besi',(.55,.56,.58),.3,1)); MT.setdefault('hitamk2',mat('hitamk2',(.022,.022,.026),.6)); MT['alatm']=mat('alatm',(.60,.012,.02),.28,coat=.6)
for sx_ in (-5.2-.62,-5.2+.62):
    for y_ in (9.25,11.75):
        zt=H0+.50; [cap(Kv,'alatm',(sx_+a*.13,y_+b*.13,H0+.01),(sx_,y_,zt-.10),.014,.014,6) for a in (-1,1) for b in (-1,1)]; Kv.cyl('besi',sx_,y_,.022,.022,H0+.25,zt,10); Kv.box('besi',sx_-.05,sx_+.05,y_-.035,y_+.035,zt-.02,zt+.012)
Kv.box('alatm',-5.33,-5.07,7.95,8.55,H0+.06,H0+.16); Kv.cyl('besi',-5.2,8.5,.05,.045,H0+.14,H0+.44,12); cap(Kv,'hitamk2',(-5.2,8.0,H0+.14),(-5.2,7.45,H0+.78),.016,.016,8); [Kv.cyl('hitamk2',-5.2+a*.14,b,.05,.05,H0,H0+.07,10) for a in (-1,1) for b in (8.0,8.5)]
# kotak perkakas merah terbuka, kunci-kunci, lampu kerja, kompresor
Kv.box('alatm',-3.75,-3.35,7.75,8.0,H0,H0+.20); Kv.box('hitamk2',-3.73,-3.37,7.77,7.98,H0+.20,H0+.205); Kv.box('alatm',-3.75,-3.35,8.0,8.02,H0+.20,H0+.38); [cap(Kv,'besi',(-3.70+k*.055,7.80,H0+.215),(-3.69+k*.05,7.95,H0+.215+.006*(k%3)),.007+.002*(k%2),.007,6) for k in range(6)]
[cap(Kv,'besi',(x_,y_,H0+.012),(x_+l_*math.cos(a_),y_+l_*math.sin(a_),H0+.012),.009,.009,6) for x_,y_,l_,a_ in ((-3.95,8.35,.22,.5),(-3.72,8.55,.17,1.9),(-6.5,8.2,.24,-.4))]
cap(Kv,'alatm',(-6.55,12.1,H0+.36),(-6.55,12.75,H0+.36),.17,.17,20); Kv.cyl('hitamk2',-6.55,12.3,.09,.07,H0+.52,H0+.74,14); [cap(Kv,'hitamk2',(-6.55-.10,y_,H0+.09),(-6.55+.10,y_,H0+.09),.09,.09,14) for y_ in (12.15,12.7)]
o_,ws_,c_=SRV[0]; kr=max(range(4),key=lambda k:c_['pos'][k][0]+c_['pos'][k][1]); w_=ws_[kr]; w_.parent=None; w_.location=(-4.35,7.62,H0+.115); w_.rotation_euler=(math.pi/2,0,.6); hb=c_['pos'][kr]; hy_=10.45-hb[0]; hx_=-5.2+hb[1]; Q_=c_['pos'][kr][2]+H0+.32
cap(Kv,'besi',(hx_-.16,hy_,Q_),(hx_-.06,hy_,Q_),.135,.135,24); cap(Kv,'besi',(hx_-.06,hy_,Q_),(hx_-.01,hy_,Q_),.055,.05,14); [cap(Kv,'besi',(hx_-.06,hy_+.048*math.cos(k*1.571),Q_+.048*math.sin(k*1.571)),(hx_-.005,hy_+.048*math.cos(k*1.571),Q_+.048*math.sin(k*1.571)),.007,.007,6) for k in range(4)]
Kv.build('bengkel',True,('besi','alatm','hitamk2'))
for a_ in (('m1',-3.72,9.0,-1.62),('m2',-6.55,9.25,1.45),('m3',-5.02,7.62,3.05),('m4',-6.35,7.35,2.45)): hidup(a_[0],a_[1],a_[2],H0,a_[3],'kerja' if a_[0]!='m4' else 'diam')

# ================= tetangga (menurut Street View) =================
exec(compile(open(D0+'/penajam/tetangga.py').read(),'tetangga','exec'))
# deretan ruko & rumah lebih jauh di dua sisi jalan
for i in range(30):
    for sg in (-1,1):
        x=(86+i*13+R.uniform(-2,2))*(1 if i%2 else -1); y=sg*R.uniform(14,20)
        N_=N; N=Batch() if PENUH and x>50 else N      # sisi simpang punya bangunan sendiri (simpang.py)
        if R.random()<.35: h=R.choice((3.8,7.2)); c=R.choice(((.88,.88,.86),(.80,.62,.40),(.65,.78,.80),(.85,.80,.66))); N.box('wall',x-5,x+5,y-5,y+5,0,h,c,top='beton'); [(N.quad(f'isi{(i+k)%5+1}',*((X_[0],y-sg*5.05,.1),(X_[1],y-sg*5.05,.1),(X_[1],y-sg*5.05,2.7),(X_[0],y-sg*5.05,2.7)),[(0,0),(.45,0),(.45,1),(0,1)]),N.box('biru',min(X_),max(X_),*sorted((y-sg*5.0,y-sg*5.2)),2.65,2.95)) for k in range(3) for X_ in ((x-4.6+k*3.1,x-1.9+k*3.1)[::sg],)]
        else: rumah(x,y,R.uniform(9,11),8,3.2,R.choice(((.88,.82,.60),(.72,.84,.78),(.86,.86,.84),(.84,.68,.48))),R.choice(((.58,.10,.05),(.55,.16,.08),(.32,.35,.38),(.20,.30,.42))),-sg)
        N=N_
KP=[]
if PENUH:      # kampung di belakang ruko seberang: gang cor + rumah + kebun, kelihatan saat drone terbang tinggi
    gg=random.Random(77); GK=Batch(); N_=N; N=Batch(); GK.box('beton',-60,JSX-3.5,-45.2,-42.4,-.05,.03); GK.box('abu',-60,JSX-3.5,-45.35,-45.2,-.05,.06); GK.box('abu',-60,JSX-3.5,-42.4,-42.25,-.05,.06)
    for x_ in (22,118,214,306): GK.box('beton',x_-1.3,x_+1.3,-42.4,-27,-.05,.028)
    for sg_,y_ in ((-1,-52.5),(1,-35.6),(-1,-69),(-1,-86)):
        x_=-56.
        while x_<376:
            w_=gg.uniform(8,11.5); x_+=w_/2
            if gg.random()<(.80 if y_>-60 else .55) and not any(abs(x_-q)<8 for q in (22,118,214,306) if sg_>0):
                yy=y_+gg.uniform(-1.2,1.2); KP.append((x_,yy)); rumah(x_,yy,w_,gg.uniform(6.5,8),3.2,gg.choice(((.88,.82,.60),(.62,.80,.72),(.86,.86,.84),(.84,.62,.42),(.56,.70,.82),(.82,.66,.66))),gg.choice(((.58,.10,.05),(.50,.16,.09),(.32,.35,.38),(.16,.32,.48),(.42,.22,.12),(.52,.55,.57))),sg_)
            elif gg.random()<.5: GK.box('paving',x_-3.5,x_+3.5,y_-3,y_+3,-.05,.02)
            x_+=w_/2+gg.uniform(2.5,7)
    N.build('kampungs',True); N=N_; GK.build('gangkp',True)
for _ in range(210):      # kampung di belakang
    x,y=R.uniform(-260,260),R.choice((-1,1))*R.uniform(46,200)
    if min([math.dist((x,y),q) for q in KP] or [99])<15 or (-32<x<38 and 30<y<58): continue
    KP.append((x,y)); N_=N; N=Batch() if PENUH and ((x>50 and abs(y)<52) or x>200+DX or (abs(x-JSX)<15 and y<0)) else N; rumah(x,y,R.uniform(8,11),R.uniform(7,8.5),3.2,R.choice(((.88,.82,.60),(.72,.84,.78),(.86,.86,.84),(.84,.68,.48))),R.choice(((.58,.10,.05),(.55,.16,.08),(.32,.35,.38),(.20,.30,.42))),-1 if y>0 else 1); N=N_
N.build('tetangga',True,('biru',))
# tiang listrik + kabel sisi seberang
E_=Batch()
def kabel(a,c,sag,r=.014):
    n=12; P=[Vector(a).lerp(Vector(c),k/n)-Vector((0,0,sag*4*(k/n)*(1-k/n))) for k in range(n+1)]
    for p,q in zip(P,P[1:]): E_.add('besi',[tuple(p+Vector((0,0,r))),tuple(q+Vector((0,0,r))),tuple(q+Vector((0,r,-r))),tuple(p+Vector((0,r,-r))),tuple(p+Vector((0,-r,-r))),tuple(q+Vector((0,-r,-r)))],[(0,1,2,3),(3,2,5,4),(4,5,1,0)])
XT=[-20.6+k*38 if k<1 else -20.6+k*34 for k in range(-7,8)]
for x in XT:
    cap(E_,'beton',(x,-7.6,0),(x,-7.6,10.4),.17,.11,10); E_.box('besi',x-.05,x+.05,-8.7,-6.5,9.6,9.72); [cap(E_,'putihcat',(x,-7.6+d,9.72),(x,-7.6+d,9.92),.05,.035,8) for d in (-1,0,1)]
    if abs(x-13.4)<1: continue
    cap(E_,'abu',(x,-7.6,8.0),(x,-5.0,8.5),.035,.035,6); E_.box('putihcat',x-.12,x+.12,-5.2,-4.5,8.44,8.52)
for a,c in zip(XT,XT[1:]):
    for d,z in ((-1,9.92),(0,9.92),(1,9.92),(.15,8.3),(.18,7.5)): kabel((a,-7.6+d,z),(c,-7.6+d,z),.45 if z>9 else .6)
cap(E_,'beton',(-22.4,-7.6,0),(-22.4,-7.6,9.6),.17,.11,10); E_.box('besi',-22.9,-20.1,-7.75,-7.45,5.2,5.35); E_.box('besi',-22.9,-20.1,-7.7,-7.5,8.6,8.7); E_.box('besi',-22.9,-20.1,-7.7,-7.5,7.4,7.5); E_.cyl('abu',-21.5,-7.6,.48,.48,5.35,6.5,16); [cap(E_,'putihcat',(-21.5+k_*.25,-7.6,6.5),(-21.5+k_*.25,-7.6,6.85),.05,.035,6) for k_ in (-1,0,1)]; E_.box('beton',-23.3,-22.8,-7.9,-7.3,.3,1.6)
cap(E_,'kayutua',(-4.7,-9.6,0),(-4.7,-9.6,8.2),.15,.12,10); cap(E_,'kayutua',(-3.8,-9.9,0),(-3.8,-9.9,7.8),.10,.08,8); [kabel((-4.7,-9.6,z_),(13.4,-7.4,z_+.3),.6) for z_ in (6.6,7.2,7.8)]; [kabel((-4.7,-9.6,z_),(-20.6,-7.6,z_+.3),.6) for z_ in (6.6,7.2,7.8)]
E_.build('listrik',True,('beton','abu'))

# ================= tanaman =================
HJ=[(.045,.17,.018),(.075,.25,.025),(.13,.33,.04),(.10,.27,.03)]
def juntai(seed,h,r,n,cols,ramping=.75):   # mangga/glodokan: ranting bercabang, daun panjang menjuntai berkelompok
    g=np.random.default_rng(seed); b=Batch(); cap(b,'bark',(0,0,0),(0,0,h*.5),.15,.10,8)
    for i in range(n):
        u=g.random(); z=h*(.26+.74*u); R_=r*(math.sin(math.pi*min(1,.12+u*.88))**.6)*(1-.45*u)+.15; a=g.random()*6.283; q=R_*g.random()**.35*(.8+.35*math.sin(a*3+seed)*math.sin(u*9)+.45*max(0,math.sin(a*5+seed*2+u*14))**2-.12); p=np.array([q*math.cos(a),q*math.sin(a),z])
        if i%14==0: cap(b,'bark',(0,0,max(h*.22,z-q*.8)),tuple(p),.035,.012,5)
        col=np.array(cols[g.integers(len(cols))])*g.uniform(.8,1.25)*(.55+.45*q/R_)
        for k in range(9):
            t_=g.random()*6.283; l=g.uniform(.24,.40); o1=np.array([math.cos(t_),math.sin(t_),.12])*l*.45; o2=o1+np.array([math.cos(t_)*.35,math.sin(t_)*.35,-1])*l*.62; s_=np.array([-math.sin(t_),math.cos(t_),0])*.034
            V=[tuple(p),tuple(p+o1-s_),tuple(p+o1+s_),tuple(p+o2)]; b.add('leaf',V,[(0,1,2),(1,3,2)],None,tuple(col*g.uniform(.85,1.2)))
    return b.build(f'juntai{seed}',False)
JH=[(.055,.20,.02),(.10,.28,.03),(.17,.36,.045),(.24,.40,.05)]
exec(compile(open(D0+'/penajam/pohon.py').read(),'pohon','exec'))
DEKAT=[RINDANG[0],MANGGA,NANGKA,RINDANG[1],RINDANG[2]]
for o_ in DEKAT:
    for k_,m_ in enumerate(o_.data.materials):
        if m_.name.startswith('leaf'): o_.data.materials[k_]=_lm
for (x,y,s_,k) in ((-14.6,8.6,1.0,0),(-15.6,11.6,.95,3),(-13.2,12.0,.90,4),(-9.0,-11.6,1.0,1),(19.3,14.5,.85,2),(20.2,12.2,.8,2),(24.5,9.6,.72,2),(-38.6,12.6,.62,2),(-36.6,14.6,.58,2),(-53,14,1.0,2),(-46,27,1.3,1),(-34,39,1.4,1),(-24,40,1.3,1),(26,34,1.2,1),(-23,-27,1.1,1),(3.5,-31,1.1,1),(-8,-30,1.2,1),(31,33,1.2,1)): inst(DEKAT[k],(x,y,0),R.random()*6,s_)
for x,y,s_,k in ((-16.8,39,1.0,'m'),(-12.6,45.6,.92,'k'),(-9.0,43.6,.95,'p'),(-6.6,47.2,1.08,'j'),(-3.0,44.9,.86,'n'),(.4,48.6,1.12,'m'),(2.3,43.4,1.0,'q'),(4.6,46.4,.95,'k'),(7.6,44.4,.78,'n'),(10.2,48.4,1.05,'j'),(12.4,43.6,.9,'p'),(14.4,45.8,1.0,'m'),(19.4,43.0,.95,'k'),(-13,53,1.2,'j'),(-5,54,1.2,'m'),(6,54,1.25,'k'),(15,53.5,1.2,'n'),(22,50,1.2,'j'),(-20,46,1.1,'n')): o_=inst(JENIS[k],(x,y,0),R.random()*6.28,s_*R.uniform(.95,1.06))
def glodok(seed):   # cemara lilin tinggi ramping
    g=np.random.default_rng(seed); b=Batch(); b.cyl('bark',0,0,.12,.05,0,8,6)
    for i in range(9000):
        u=g.random(); z=.5+10.5*u; q=.75*(1-u)**.5*g.uniform(.75,1.05)+.04; a=g.random()*6.283; p=np.array([q*math.cos(a),q*math.sin(a),z]); o1=np.array([math.cos(a)*.05,math.sin(a)*.05,.26]); s_=np.array([-math.sin(a),math.cos(a),0])*.05; c=np.array(JH[g.integers(2)])*g.uniform(.6,1.05); b.add('leaf',[tuple(p-s_),tuple(p+s_),tuple(p+o1)],[(0,1,2)],None,tuple(c))
    return b.build(f'glodok{seed}',False)
GD=glodok(5); [inst(GD,(x_,y_,0),k_,1) for k_,(x_,y_) in enumerate(((-68.5,12),(-70,13.5)))]
inst0=inst
def inst(o,p,a=0,s=1):            # pohon di wilayah simpang: ikut tinggi bukit, tidak tumbuh di jalan & bangunan
    if PENUH and p[0]>50 and ((p[0]<262+DX and abs(p[1])<(44 if p[1]>0 else 34)) or abs(p[1])<13 or (abs(p[0]-JSX)<9 and p[1]<0)): return None
    return inst0(o,(p[0],p[1],p[2]+tz(p[0])),a,s)
def bebas(x,y): return min([math.dist((x,y),q) for q in KP])>7.5 and not (-74<x<50 and -50<y<36) and not (-19<x<24 and 30<y<49) and abs(y)>7.5
n_=0
while n_<2300:
    x=R.gauss(0,170); y=R.choice((-1,1))*(R.uniform(7,30) if R.random()<.12 else R.uniform(26,300))
    if not bebas(x,y): continue
    n_+=1
    if R.random()<.22: inst(PALMS[n_%3],(x,y,0),R.random()*6,R.uniform(.9,1.35))
    elif math.hypot(x,y)<95: inst(R.choice((MANGGA,KETAPANG,JATI,NANGKA)),(x,y,-.2),R.random()*6,R.uniform(.7,1.25))
    else: inst(R.choice(TREES[:3]),(x,y,-.2),R.random()*6,R.uniform(.7,1.5))
for i in range(3000):      # sabuk hutan di cakrawala
    a=R.random()*2*math.pi; r_=R.uniform(230,680); x,y=r_*math.cos(a),r_*math.sin(a)
    if abs(y)>9: inst(R.choice(TREES[:3]),(x,y,-.5),R.random()*6,R.uniform(1.2,2.2))
inst=inst0
def rumpun(seed,n,h,r):   # rumpun rumput: helai melengkung
    g=np.random.default_rng(seed); b=Batch()
    for _ in range(n):
        a=g.random()*6.283; d=r*g.random()**.5; x,y=d*math.cos(a),d*math.sin(a); q=g.random()*6.283; l=h*g.uniform(.5,1.15); c,s=math.cos(q),math.sin(q); wd=.0065; m=g.uniform(.15,.7)*l; P=[(0,0),(.35*m,.6*l),(m,l)]; cc=np.array(((.07,.22,.02),(.12,.32,.03),(.18,.38,.05))[g.integers(3)])*g.uniform(.8,1.2)
        V=[(x+u*c-s*wd*k,y+u*s+c*wd*k,z) for (u,z),k0 in zip(P[:2],(1,.8)) for k in (-k0,k0)]+[(x+P[2][0]*c,y+P[2][0]*s,P[2][1])]; b.add('leaf',V,[(0,1,3,2),(2,3,4)],None,tuple(cc))
    return b.build(f'rumput{seed}',False)
RP=[rumpun(60+k,150,.15,.30) for k in range(4)]; nr=0
for _ in range(30000):
    x,y=R.uniform(-62,50),R.choice((R.uniform(3.95,6.05),R.uniform(3.95,6.05),R.uniform(-9.2,-5.75)))
    if (y>0 and (3.6<x<14.2 or (y>4.5 and (-28.2<x<-13.8)) or x>14.4)) or (y<-5.9 and True): continue
    inst(RP[nr%4],(x,y,-.06),R.random()*6,R.uniform(.75,1.2)); nr+=1
b=Batch(); 
def perdu(seed,cols):
    g=np.random.default_rng(seed); b=Batch()
    for i in range(3800):
        d=g.normal(size=3); d/=np.linalg.norm(d); d[2]=abs(d[2]); p=d*np.array([.42,.42,.55])*g.uniform(.8,1.04); nn=d+g.normal(0,.5,3); nn/=np.linalg.norm(nn); t=np.cross(nn,[.3,.2,1]); t/=np.linalg.norm(t); q=np.cross(nn,t); s=g.uniform(.022,.042); c=np.array(cols[g.integers(len(cols))])*g.uniform(.75,1.25)
        b.add('leaf',[tuple(p-t*s),tuple(p-q*s*.5),tuple(p+t*s),tuple(p+q*s*.5)],[(0,1,2,3)],None,tuple(c))
    return b.build(f'perdu{seed}',False)
PD=[perdu(1,HJ),perdu(2,HJ[:2]+[(.60,.03,.05)]),perdu(3,HJ+[(.75,.42,.02)])]
for i,x in enumerate(np.arange(-12.0,2.6,.92)): inst(PD[(0,1,0,2)[i%4]],(x,5.98,-.05),R.random()*6,R.uniform(.62,.78))
print('rumput',nr,'benda',len(bpy.data.objects))
# parkiran belakang, dicapai lewat lorong tengah
MT['beton2']=halus_mat('beton2',(.66,.66,.65),(.58,.58,.575),4,.6,.1,120)
for f_ in ('dalam','lorong','belakang','depan','atap','serah','kedai'): exec(compile(open(D0+f'/penajam/{f_}.py').read(),f_,'exec'))
# lalu lintas
put_car(-19.6,16.6,2.6,.16,'granmax',(.03,.03,.035)); put_car(-25.0,-17.5,1.4,.09,'ayla',(.90,.55,.02)); put_car(33,6.0,math.pi,.1,'granmax',(.80,.82,.84)); motor('vario',-3.6,-14.4,.1,1.50); motor('scoopy',-2.75,-14.4,.1,1.62); motor('nmax',-1.8,-14.35,.1,1.55,'b'); motor('stylo',-4.5,-14.4,.1,1.60)
GERAK=sys.argv[1]=='anim' or any(q[:1]=='d' and q[1:].replace('.','').replace('-','').isdigit() for q in sys.argv[2].split(','))      # foto dNN = persis isi video pada detik itu; video: kendaraan melaju; gambar diam: posisi tetap
LALIN=[]
def laju(o,x,y,a,v,z=.02):
    d=1 if abs(a)<1 else -1; LALIN.append((x,y,d*v))
    o.rotation_mode='XYZ'; a0_=o.rotation_euler[2]; tt_=sorted({-22.,0.,65.,*[2+d*(q-x)/v for q in np.linspace(206+DX,331+DX,14) if PENUH and -22<2+d*(q-x)/v<65]})
    for t_ in tt_: q=x+d*v*(t_-2.); o.location=(q,y,z+tz(q)); o.keyframe_insert('location',frame=1+t_*30); o.rotation_euler=(0,-d*math.atan((tz(q+1)-tz(q-1))/2),a0_); o.keyframe_insert('rotation_euler',frame=1+t_*30)
    for c_ in fcurves(o.animation_data.action):
        for k_ in c_.keyframe_points: k_.interpolation='LINEAR'
for x,y,a,n,c in ((-104,1.35,0,'ayla',(.75,.62,.03)),(24,1.35,0,'ayla',(.86,.87,.88)),(20,-3.15,math.pi,'granmax',(.86,.87,.88)),(-40,-3.15,math.pi,'sigra',(.50,.51,.53)),(84,-3.15,math.pi,'sigra',(.86,.87,.88)),(-122,1.35,0,'rocky',(.86,.87,.88)),(130,-3.15,math.pi,'ayla',(.62,.02,.03)),*(((-205,1.35,0,'granmax',(.03,.03,.035)),(-395,1.35,0,'sigra',(.42,.03,.03)),(-432,1.35,0,'ayla',(.45,.46,.48)),(-486,1.35,0,'rocky',(.86,.50,.02)),(215,-3.15,math.pi,'rocky',(.45,.46,.48)),(398,-3.15,math.pi,'ayla',(.86,.42,.02)),(441,-3.15,math.pi,'granmax',(.86,.87,.88)),(478,-3.15,math.pi,'sigra',(.03,.03,.035)),(172,-3.15,math.pi,'sigra',(.62,.02,.03)),(236,1.35,0,'rocky',(.86,.42,.02)),(262,1.35,0,'ayla',(.86,.87,.88)),(312,1.35,0,'sigra',(.45,.46,.48)),(356,1.35,0,'granmax',(.86,.87,.88)),(424,1.35,0,'rocky',(.62,.02,.03)),(482,1.35,0,'ayla',(.90,.55,.02)),(590,1.35,0,'sigra',(.86,.87,.88)),(256,-3.15,math.pi,'rocky',(.03,.03,.035))) if PENUH else ())):
    o=put_car(x,y,a,.02,n,c)
    if GERAK:
        laju(o,x,y,a,8.5); spin(o,[(-659,-187.),(1951,552.5)])
        for w_ in next(q for k,q,_c in CARLIST if k is o):
            for c_ in fcurves(w_.animation_data.action):
                for k_ in c_.keyframe_points: k_.interpolation='LINEAR'
for x,y,a,n,v,p_ in ((6.0,2.6,0,'vario','','naik1'),(15.5,-4.5,math.pi,'scoopy','b','naik2'),(-17,-4.4,math.pi,'nmax','','naik1'),(-150,2.5,0,'scoopy','','naik2'),(74,-4.4,math.pi,'stylo','','naik1'),*(((-462,2.6,0,'nmax','','naik1'),(-505,2.4,0,'vario','','naik2'),(470,-4.4,math.pi,'vario','b','naik2'),(520,-4.5,math.pi,'scoopy','','naik1'),(338,2.6,0,'vario','','naik2'),(455,2.5,0,'nmax','b','naik1'),(176,-4.5,math.pi,'vario','','naik2')) if PENUH else ())):
    for o in naik(n,v,p_,x,y,.02,a):
        if GERAK: laju(o,o.location.x,o.location.y,a,9.5,o.location.z)

if PENUH: exec(compile(open(D0+'/penajam/simpang.py').read(),'simpang','exec'))
MSK=Masuk('rocky',(.62,.02,.03),float(os.environ.get('TMASUK','.5' if PENUH else '-1.5')))

# ================= cahaya, langit, kamera =================
SUN=Vector((-.62,-.62,.60)).normalized(); i0=_src.index('w = bpy.data.worlds.new("w")'); exec(compile(_src[i0:_src.index('NL=[]   # lampu')],'langit','exec'))
_vm=t.nodes.new('ShaderNodeVectorMath'); _vm.operation='MAXIMUM'; _vm.inputs[1].default_value=(-2,-2,.006); t.links.new(tc.outputs[0],_vm.inputs[0]); t.links.new(_vm.outputs[0],mp.inputs[0])      # di bawah cakrawala pakai warna cakrawala, supaya tidak ada garis datar saat drone tinggi
_g=t.nodes.new('ShaderNodeMix'); _g.data_type='RGBA'; _g.blend_type='MULTIPLY'; _g.inputs[0].default_value=1; _g.inputs[7].default_value=(.80,.93,1.10,1); t.links.new(e[0].outputs[0],_g.inputs[6])
_sx=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(tc.outputs[0],_sx.inputs[0]); _mr=t.nodes.new('ShaderNodeMapRange'); t.links.new(_sx.outputs[2],_mr.inputs[0]); _mr.inputs[1].default_value=-.02; _mr.inputs[2].default_value=.42; _mr.inputs[3].default_value=.85; _mr.inputs[4].default_value=0; _h=t.nodes.new('ShaderNodeMix'); _h.data_type='RGBA'; _h.blend_type='MULTIPLY'; t.links.new(_mr.outputs[0],_h.inputs[0]); _h.inputs[7].default_value=(.40,.70,1.12,1); t.links.new(_g.outputs[2],_h.inputs[6]); t.links.new(_h.outputs[2],mx.inputs[6])
sl.energy=float(os.environ.get('SE','6.6')); sl.color=(1,.90,.76); sl.angle=.012
for nm_,p_,q_,sx_,sy_,en_ in (('isi',(8.8,.6,4.6),(9.2,9.0,1.4),9,2.6,520),('teras',(8.9,14.9,H0+2.82),(8.9,16.6,H0),5,1.6,75),('tenda',(-1.9,10.5,H0+2.75),(-1.9,10.6,0),7.5,3.2,170),('fasad',(-5.0,13.6,H0+3.2),(-5.2,17.4,H0+1.3),6,1.4,120)):      # pantulan lembut ke wajah & teras kantor
    d=bpy.data.lights.new(nm_,'AREA'); d.shape='RECTANGLE'; d.size,d.size_y=sx_,sy_; d.energy=en_; d.color=(1,.96,.90); q=bpy.data.objects.new(nm_,d); q.location=p_; q.rotation_euler=(Vector(q_)-Vector(p_)).to_track_quat('-Z','Y').to_euler(); q.visible_camera=False; q.visible_glossy=False; COL.objects.link(q)
for x in (-9.3,-4.7):
    d=bpy.data.lights.new('sp','AREA'); d.size=3; d.energy=95; d.color=(1,.96,.90); q=bpy.data.objects.new('sp',d); q.location=(x,YG+2.6,F1-.15); q.visible_camera=False; COL.objects.link(q)
d=bpy.data.lights.new('pb','AREA'); d.shape='RECTANGLE'; d.size,d.size_y=28,9; d.energy=float(os.environ.get('PBE','1900')); d.color=(1,.90,.76); q=bpy.data.objects.new('pb',d); q.location=(2.5,36,13); q.visible_camera=False; q.visible_glossy=False; COL.objects.link(q)      # pantulan cahaya untuk parkiran belakang
KAM=dict(dalam=((-7.75,YG+.42,2.2),(-8.75,YG+8,1.65),15), dalam2=((-5.95,YG+.42,2.2),(-4.75,YG+8,1.65),15), mobil=((-9.6,3.2,3.4),(-9.4,9.5,1.9),24), kaca=((-5.0,13.25,2.15),(-6.7,17.3,4.15),12), parkir=((3.4,20,14.5),(3.6,49,1.0),17), parkir2=((3.4,29,2.6),(4.6,52,1.3),17), foto=((9.4,-1.2,3.0),(8.6,16,5.2),13.5), lorong=((5.6,7.4,2.3),(4.0,24,3.0),18), kiri=((-11.2,-1.0,2.6),(-34,13,3.4),16), seberang=((-11.2,1.0,2.6),(-24,-21,3.6),16), seberang2=((-11.2,1.0,2.6),(3,-15,3.2),16), kanan=((-4,-1.6,3.2),(24,8,3.2),18), atas=((32,34,26),(-16,-8,0),20), halaman=((8.4,6.9,2.7),(-6.5,17.5,3.7),18), depan=((-1.0,-4.6,5.0),(-1.0,14,4.9),14.5), serong=((15.5,-7.5,6.4),(-3.5,13,3.6),20), udara=((-25,-27,19),(0,16,3.2),21), dekat=((8.6,3.0,2.6),(-3.0,11.5,2.7),20), datang=((-46,-1.5,9.5),(0,11,3.5),24))
for a in os.environ.get('KAMERA','').split(';'):
    if a: nm,v=a.split('='); v=[float(q) for q in v.split(',')]; KAM[nm]=(tuple(v[:3]),tuple(v[3:6]),v[6])
sc.render.engine='CYCLES'; cy=sc.cycles; cy.device='CPU'; ar=sys.argv[1:]; pct=float(ar[3]) if len(ar)>3 else 50; spp=int(ar[4]) if len(ar)>4 else 16
sc.render.resolution_x,sc.render.resolution_y,sc.render.resolution_percentage=round(1080*pct/100),round(1920*pct/100),100
cy.samples=spp; cy.use_adaptive_sampling=False; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.denoising_prefilter=os.environ.get('PF','ACCURATE'); cy.denoising_quality=os.environ.get('DQ','HIGH')
cy.max_bounces=5; cy.diffuse_bounces=2; cy.glossy_bounces=3; cy.transmission_bounces=4; cy.transparent_max_bounces=8; cy.caustics_reflective=False; cy.caustics_refractive=False; cy.sample_clamp_indirect=4; cy.use_light_tree=False
cy.use_fast_gi=os.environ.get('GI','0')=='1'; cy.fast_gi_method='REPLACE'; cy.ao_bounces_render=1; w.cycles.sampling_method='MANUAL'; w.cycles.sample_map_resolution=512
for m in bpy.data.materials: m.cycles.emission_sampling='NONE'
sc.render.threads_mode='FIXED'; sc.render.threads=int(os.environ.get('THR','4')); sc.render.use_persistent_data=True
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Punchy'; sc.view_settings.exposure=float(os.environ.get('EX','.34')); sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=96
sc.frame_set(20); TD=float(os.environ.get('TD','6.2')); orang_bergerak(TD); MSK.di(TD); pintu_buka(TD)
if sys.argv[1]=='anim':      # anim <-> <folder> <skala%> <spp> <langkah> <mulai> [fps]
    sys.path.insert(0,D0+'/penajam'); from kamera import cam10,AWAL_
    st,m0=int(ar[5]),int(ar[6]); fp=float(ar[7]) if len(ar)>7 else 30.; os.makedirs(ar[2],exist_ok=True)
    for k in range(m0,int(os.environ.get('SAMPAI',10*fp)),st):      # SAMPAI = frame terakhir
        o_=f"{os.path.abspath(ar[2])}/{k+1:05d}.jpg"
        if os.path.exists(o_) and os.path.getsize(o_)>0: continue
        t_=k/fp-AWAL_; F_=1+t_*30; sc.frame_set(math.floor(F_),subframe=F_-math.floor(F_)); orang_bergerak(t_); MSK.di(t_); pintu_buka(t_); p,tg,ro,lens=cam10(t_); cam.location=p; cam.rotation_quaternion=(Vector(tg)-Vector(p)).to_track_quat('-Z','Y')@Matrix.Rotation(ro,3,'Z').to_quaternion(); cd.lens=lens
        if os.environ.get('CEK'):     # jarak kamera ke benda terdekat di segala arah
            dg=bpy.context.evaluated_depsgraph_get(); best=(9,'')
            for i_ in range(60):
                z_=1-2*(i_+.5)/60; r_=(1-z_*z_)**.5; h_=sc.ray_cast(dg,Vector(p),Vector((r_*math.cos(i_*2.4),r_*math.sin(i_*2.4),z_)),distance=9)
                if h_[0]: best=min(best,((h_[1]-Vector(p)).length,h_[4].name))
            if k==m0:                # periksa juga: tangan sampai ke kunci, orang tidak berdiri di dalam mobil
                bpy.context.view_layer.update()
                for rg,j_,f_,q_,jl_ in ORANGG:
                    if j_ in('serah','terima'): print('TANGAN',rg.name,[round((rg.matrix_world@rg.pose.bones['wrist.'+b_].head-KUNCI).length,2) for b_ in 'LR'],flush=True)
                    for o_c,ws_,c_ in CARLIST:
                        l_=o_c.matrix_world.inverted()@rg.matrix_world.translation
                        if abs(l_.x)<2.15 and abs(l_.y)<.85: print('DEKAT',rg.name,o_c.name,[round(v,2) for v in l_],flush=True)
            v_=Vector(tg)-Vector(p); print('CEK',round(t_,2),[round(c,1) for c in p],round(math.degrees(math.atan2(v_.y,v_.x))),round(best[0],2),best[1],flush=True); continue
        t0=time.time(); sc.render.filepath=o_; bpy.ops.render.render(write_still=True); print('FRAME',k+1,round(time.time()-t0,1),flush=True)
    sys.exit()
if os.environ.get('TANYA'):      # benda apa di titik foto ini? TANYA="kamera,x,y;..." (x,y 0..1 dari kiri atas)
    dg=bpy.context.evaluated_depsgraph_get()
    for a in os.environ['TANYA'].split(';'):
        nm,u,v=a.split(','); p,tg,lens=KAM[nm]; q=(Vector(tg)-Vector(p)).to_track_quat('-Z','Y'); k_=cd.sensor_height if cd.sensor_fit=='VERTICAL' else cd.sensor_width if cd.sensor_fit=='HORIZONTAL' else 36.; h=k_ if cd.sensor_fit!='HORIZONTAL' else k_*1920/1080
        d=q@Vector(((float(u)-.5)*h*1080/1920,(.5-float(v))*h,-lens)); r=sc.ray_cast(dg,Vector(p),d.normalized()); ob=r[4]; print('BENDA',a,ob and ob.name,[round(c,2) for c in r[1]],ob and ob.type=='MESH' and len(ob.data.materials) and ob.data.materials[ob.evaluated_get(dg).data.polygons[r[3]].material_index].name,flush=True)
    sys.exit()
if ar[1].startswith('gsv'):      # foto pembanding dari titik & arah Street View (yaw Google -> arah dunia: 228 - yaw)
    sc.render.resolution_x,sc.render.resolution_y=round(1000*pct/100),round(700*pct/100); cd.sensor_fit='HORIZONTAL'
    for y_ in ar[1].split(',')[1:]: q=math.radians(228-float(y_)); KAM[y_]=((-11.2,0,2.5),(-11.2+10*math.cos(q),10*math.sin(q),2.5),cd.sensor_width/2/math.tan(math.radians(40)))
    ar[1]=ar[1][4:]
def foto_(daftar):
    for nm in daftar.split(','):
        if nm[0]=='d' and nm[1:].replace('.','').replace('-','').isdigit():      # d28.5 = foto dari jalur kamera video pada detik 28,5
            sys.path.insert(0,D0+'/penajam'); from kamera import cam10
            t_=float(nm[1:]); F_=1+t_*30; sc.frame_set(math.floor(F_),subframe=F_-math.floor(F_)); orang_bergerak(t_); MSK.di(t_); pintu_buka(t_); p,tg,ro,lens=cam10(t_); KAM[nm]=(tuple(p),tuple(tg),lens)
        elif PENUH and nm[0] in 'RL' and nm[1:].isdigit():      # foto samping ruas toko: saat kamera video lewat di situ, supaya warganya tampil
            sys.path.insert(0,D0+'/penajam'); from kamera import cam10
            t_=min(np.arange(-20,0,.1),key=lambda q:abs(cam10(q)[0][0]-KAM[nm][0][0])); F_=1+t_*30; sc.frame_set(math.floor(F_)); orang_bergerak(t_)
        p,tg,lens=KAM[nm]; cam.location=p; cam.rotation_quaternion=(Vector(tg)-Vector(p)).to_track_quat('-Z','Y'); cd.lens=lens; t0=time.time(); sc.render.filepath=f"{os.path.abspath(ar[2])}/{nm}.jpg"; bpy.ops.render.render(write_still=True); print('FRAME',nm,round(time.time()-t0,1),flush=True)

def pas_(t_,cam10):      # pasang semua gerak + kamera di detik cerita t_
    F_=1+t_*30; sc.frame_set(math.floor(F_),subframe=F_-math.floor(F_)); orang_bergerak(t_); MSK.di(t_); pintu_buka(t_); p,tg,ro,lens=cam10(t_); cam.location=p; cam.rotation_quaternion=(Vector(tg)-Vector(p)).to_track_quat('-Z','Y')@Matrix.Rotation(ro,3,'Z').to_quaternion(); cd.lens=lens; return p
def cek_(k_,jd):      # jarak kamera ke benda terdekat, setiap jd detik
    bur=[]
    for t_ in np.arange(-k_.AWAL_,k_.DUR_,jd):
        p=pas_(float(t_),k_.cam10); dg=bpy.context.evaluated_depsgraph_get(); best=(9,'')
        for i_ in range(60):
            z_=1-2*(i_+.5)/60; r_=(1-z_*z_)**.5; h_=sc.ray_cast(dg,Vector(p),Vector((r_*math.cos(i_*2.4),r_*math.sin(i_*2.4),z_)),distance=9)
            if h_[0]: best=min(best,((h_[1]-Vector(p)).length,h_[4].name))
        bur.append((round(best[0],2),round(float(t_),2),best[1]))
    print('CEK',len(bur),'titik; terdekat:',sorted(bur)[:12],flush=True)
def anim_(k_,fol,pct,spp,st,fp,dq):      # render urutan gambar; gambar yang sudah ada dilewati
    sc.render.resolution_x,sc.render.resolution_y=round(1080*pct/100),round(1920*pct/100); cy.samples=spp; cy.denoising_quality=dq; os.makedirs(fol,exist_ok=True)
    for k in range(0,round((k_.AWAL_+k_.DUR_)*fp),st):
        o_=f"{os.path.abspath(fol)}/{k+1:05d}.jpg"
        if os.path.exists(o_) and os.path.getsize(o_)>0: continue
        if os.path.exists(ar[2]+'/henti'): os.remove(ar[2]+'/henti'); break
        pas_(k/fp-k_.AWAL_,k_.cam10); t0=time.time(); sc.render.filepath=o_; bpy.ops.render.render(write_still=True); print('FRAME',k+1,round(time.time()-t0,1),flush=True)
if ar[1]=='siaga':      # adegan tetap dimuat; tulis daftar sudut ke <folder>/minta.txt, kamera.py dibaca ulang tiap permintaan
    import importlib; sys.path.insert(0,D0+'/penajam'); import kamera; f_=ar[2]+'/minta.txt'; print('SIAGA',flush=True)
    while True:
        if os.path.exists(f_):
            q_=open(f_).read().strip(); os.remove(f_)
            if q_=='selesai': break
            try:
                importlib.reload(kamera); c0=q_.split()
                if c0[0]=='py': exec(compile(open(c0[1]).read(),c0[1],'exec'),globals()); print('BERES',flush=True); continue      # tambalan kode tanpa memuat ulang
                if c0[0]=='cek': cek_(kamera,float(c0[1])); print('BERES',flush=True); continue
                if c0[0]=='anim': anim_(kamera,c0[1],float(c0[2]),int(c0[3]),int(c0[4]),float(c0[5]),c0[6]); print('BERES',flush=True); continue
                for a_ in [a_ for a_ in q_.split() if '=' in a_]: nm,v=a_.split('='); v=[float(c_) for c_ in v.split(',')]; KAM[nm]=(tuple(v[:3]),tuple(v[3:6]),v[6])
                foto_(','.join(a_ for a_ in q_.split() if '=' not in a_))
            except Exception as e_: print('GAGAL',e_,flush=True)
            print('BERES',flush=True)
        time.sleep(.5)
else: foto_(ar[1])
