# Isi showroom menurut foto dalam: keramik mengilap, latar merah DAIHATSU, meja sales, tangga, tiang, kipas, rak brosur
def keramik():
    s=M('keramik'); b=s.n("ShaderNodeBsdfPrincipled"); g=s.n("ShaderNodeNewGeometry").outputs[0]; n=s.n("ShaderNodeTexNoise"); n.inputs['Scale'].default_value=2.2; n.inputs['Detail'].default_value=5; s.l(g,n.inputs['Vector']); s.l(s.mixc(n.outputs[0],(.60,.585,.55),(.70,.685,.65)),b.inputs['Base Color']); b.inputs['Roughness'].default_value=.07; b.inputs['Specular IOR Level'].default_value=.7; return s.finish(b.outputs[0])
MT.update(keramik=keramik(), natk=mat('natk',(.20,.18,.15),.6), latar=mat('latar',(1,1,1),.28,tex='pnj_latar',etex='pnj_latar',ealways=.02,coat=.3), dputih=halus_mat('dputih',(.80,.80,.79),(.77,.77,.76),.6,.5), dplafon=mat('dplafon',(.60,.60,.60),.8), mejak=mat('mejak',(.50,.30,.15),.35,coat=.3), krm=mat('krm',(.75,.76,.78),.15,metal=1), balok=mat('balok',(.62,.80,.84),.15,ealways=.35,ecol=(.75,.92,1)))
D=Batch(); Z=H0+.05; dx0,dx1,dyb=XL+.75,-1.75,YG+8.6; HP=F1-H0
D.box('keramik',dx0,dx1,YG+.05,YB-.3,H0,Z)
for x in np.arange(dx0+.4,dx1,.4): D.box('natk',x-.0025,x+.0025,YG+.05,YB-.3,Z,Z+.0012)
for y in np.arange(YG+.45,YB-.3,.4): D.box('natk',dx0,dx1,y-.0025,y+.0025,Z,Z+.0012)
D.box('dputih',dx0,dx0+.04,YG+.3,YB-.3,Z,F1-.05); D.box('dputih',dx1-.04,dx1,YG+.3,YB-.3,Z,F1-.05); D.box('dputih',dx0,dx1,YB-.36,YB-.3,Z,F1-.05); D.box('dplafon',dx0,dx1,YG+.3,YB-.3,F1-.07,F1-.05)
for x in (dx0+.04,dx1-.06): D.box('abu',x,x+.02,YG+.3,dyb,Z,Z+.10)
# dua tiang + balok, garis putih di lantai di antara keduanya
for y in (YG+3.3,): D.box('dputih',-7.08,-6.72,y-.18,y+.18,Z,F1-.05); D.box('abu',-7.09,-6.71,y-.19,y+.19,Z,Z+.08); D.box('putihcat',-6.725,-6.715,y-.05,y+.05,Z+1.2,Z+1.32)
D.box('dputih',-7.05,-6.75,YG+.3,dyb,F1-.40,F1-.06); D.box('putihcat',-6.99,-6.81,YG+.4,dyb-.2,Z,Z+.004)
# sekat belakang + latar merah kiri & kanan
sx0=dx0+2.1
D.box('dputih',sx0,dx1,dyb,dyb+.14,Z,F1-.06)
for a,c in ((sx0+.12,-7.15),(-5.75,-2.55)): D.quad('latar',(a,dyb-.03,Z+.02),(c,dyb-.03,Z+.02),(c,dyb-.03,Z+2.62),(a,dyb-.03,Z+2.62),UVF); D.box('krm',a,c,dyb-.05,dyb,Z+2.62,Z+2.65)
# tangga putih di pojok kiri, pegangan besi hitam, pintu kecil
for k in range(14): D.box('putihcat',dx0+.06,dx0+1.35,dyb-1.2+k*.27,dyb-1.2+(k+1)*.27+.02,Z+k*.0,Z+(k+1)*.19); D.box('keramik',dx0+.05,dx0+1.37,dyb-1.23+k*.27,dyb-.93+k*.27,Z+(k+1)*.19,Z+(k+1)*.19+.025)
for k in range(0,14,2): y=dyb-1.05+k*.27; cap(D,'besi',(dx0+1.32,y,Z+(k+1)*.19),(dx0+1.32,y,Z+(k+1)*.19+.88),.012,.012,6)
for h in (.45,.88): cap(D,'besi',(dx0+1.32,dyb-1.05,Z+.19+h),(dx0+1.32,dyb-1.05+13*.27,Z+14*.19+h),.022,.022,8)
D.box('dputih',dx0+1.45,sx0,dyb,dyb+.14,Z+2.15,F1-.06); D.box('putihcat',sx0-.05,sx0-.01,dyb-.72,dyb,Z,Z+2.1); D.box('abu',sx0-.09,sx0-.05,dyb-.65,dyb-.60,Z+1.0,Z+1.05)
# glass block di dinding kiri
for i in range(3):
    for j in range(3): D.box('balok',dx0+.035,dx0+.06,YG+5.0+i*.21,YG+5.19+i*.21,Z+2.35+j*.21,Z+2.54+j*.21)
# meja, kursi, komputer
def kursi(x,y,a):
    c,q=math.cos(a),math.sin(a); f=lambda u,v,z:(x+u*c-v*q,y+u*q+v*c,Z+z)     # menghadap +u
    D.obox('hitamk2',*f(0,0,0)[:2],.46,.48,Z+.43,Z+.50,a); D.obox('hitamk2',*f(-.24,0,0)[:2],.06,.46,Z+.52,Z+.98,a)
    for s_ in (-.25,.25):
        P=[f(-.24,s_,.62),f(.22,s_,.62),f(.26,s_,.03),f(-.26,s_,.03)]
        for p_,r_ in zip(P,P[1:]): cap(D,'besi',p_,r_,.016,.016,6)
MT['hitamk2']=mat('hitamk2',(.022,.022,.026),.6)
def meja(cx):
    y=dyb-1.55; D.box('mejak',cx-.75,cx+.75,y-.36,y+.36,Z+.71,Z+.75); D.box('mejak',cx-.72,cx+.72,y-.30,y-.27,Z+.12,Z+.71); [D.box('mejak',x,x+.04,y-.34,y+.34,Z,Z+.71) for x in (cx-.74,cx+.70)]
    D.box('hitamk2',cx+.12,cx+.62,y+.02,y+.05,Z+.88,Z+1.18); D.box('hitamk2',cx+.33,cx+.41,y+.03,y+.06,Z+.75,Z+.9); D.box('putihcat',cx-.45,cx-.15,y-.22,y+.0,Z+.75,Z+.765)
    kursi(cx+.1,y+.75,-math.pi/2); kursi(cx-.42,y-.80,math.pi/2); kursi(cx+.36,y-.82,math.pi/2)
meja(-8.0); meja(-4.0)
# kipas berdiri & rak brosur
def kipas(x,y):
    D.cyl('hitamk2',x,y,.20,.18,Z,Z+.04,20); cap(D,'hitamk2',(x,y,Z),(x,y,Z+1.15),.018,.018,8)
    for r_ in (.08,.14,.20,.25): 
        for k in range(24): a_,c_=k*math.pi/12,(k+1)*math.pi/12; cap(D,'hitamk2',(x+r_*math.cos(a_),y-.06,Z+1.25+r_*math.sin(a_)),(x+r_*math.cos(c_),y-.06,Z+1.25+r_*math.sin(c_)),.004,.004,4)
    for k in range(3): a_=k*2.09; D.quad('abu',(x,y-.03,Z+1.25),(x+.2*math.cos(a_),y-.05,Z+1.25+.2*math.sin(a_)),(x+.21*math.cos(a_+.7),y-.02,Z+1.25+.21*math.sin(a_+.7)),(x+.05,y-.03,Z+1.25))
    cap(D,'hitamk2',(x,y-.02,Z+1.25),(x,y+.12,Z+1.25),.06,.05,10)
kipas(-6.35,dyb-1.0)
def brosur(x,y):
    D.box('putihcat',x-.22,x+.22,y+.10,y+.13,Z,Z+1.65)
    for k in range(4): z=Z+.45+k*.3; D.box('alum',x-.2,x+.2,y-.02,y+.10,z,z+.02); [D.box(m_,x-.19+i*.13,x-.08+i*.13,y+.05,y+.07,z+.02,z+.22) for i,m_ in enumerate(('lis','rolbirux','putihcat'))]
MT['rolbirux']=mat('rolbirux',(.05,.18,.45),.4)
brosur(-6.35,dyb-.25); brosur(-2.15,dyb-.25)
for y in (YG+2.2,YG+5.4):
    for x in (-9.3,-4.3): D.box('lampud',x-.62,x+.62,y-.05,y+.05,F1-.10,F1-.072)
D.build('dalam',True,('alum','besi'))
orang(-7.9,dyb-1.55+.73,Z,-math.pi/2,pose='duduk',kepala=0,baju=(.84,.84,.82),cel=(.05,.05,.055)); orang(-3.9,dyb-1.55+.73,Z,-math.pi/2,pose='duduk',kepala=1,**dict(baju=MERAH,cel=(.05,.05,.055)))
put_car(-9.55,YG+3.0,-math.pi/2+.10,Z,'rocky',(.88,.89,.90)); put_car(-4.0,YG+3.0,-math.pi/2-.10,Z,'ayla',(.62,.015,.025))
for x in (-9.3,-4.2):
    d=bpy.data.lights.new('dl','AREA'); d.shape='RECTANGLE'; d.size,d.size_y=3.6,2.4; d.energy=75; d.color=(1,.97,.93); q=bpy.data.objects.new('dl',d); q.location=(x,dyb-2.0,F1-.18); q.visible_camera=False; COL.objects.link(q)
    q.data.energy=120
# sorot ke tiap mobil + sorot ke latar merah
for x,y,tx,ty,en in ((-8.6,YG+.9,-9.5,YG+2.9,170),(-5.0,YG+.9,-4.0,YG+2.9,170),(-8.3,dyb-1.7,-8.3,dyb,70),(-4.1,dyb-1.7,-4.1,dyb,70)):
    d=bpy.data.lights.new('sr','SPOT'); d.energy=en; d.spot_size=1.5 if en>100 else 1.7; d.spot_blend=.7; d.shadow_soft_size=.12; d.color=(1,.96,.90); q=bpy.data.objects.new('sr',d); q.location=(x,y,F1-.2); q.rotation_euler=(Vector((tx,ty,Z+(.6 if en>100 else 1.6)))-Vector(q.location)).to_track_quat('-Z','Y').to_euler(); q.visible_camera=False; q.visible_glossy=False; COL.objects.link(q)
