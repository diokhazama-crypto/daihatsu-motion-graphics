# Siring Kandilo: jalan dua jalur bermedian, promenade andesit, pagar besi hitam-emas, panggung huruf I LOVE PASER, menara silinder, taman
RS=tata.halus(tata.RUAS,4); KR=geser(RS,9.2); KL=geser(RS,-9.2)      # arah garis ke -x: kiri = sungai (-y)
if KR[40][1]>KL[40][1]: KR,KL=KL,KR
b=Batch(); SR=np.r_[0,np.cumsum(np.linalg.norm(np.diff(RS,axis=0),axis=1))]
def pitak(m,A,B,z): 
    for i in range(len(A)-1): b.add(m,[(*A[i],z),(*B[i],z),(*B[i+1],z),(*A[i+1],z)],[(0,1,2,3)],[[(SR[i],0),(SR[i],float(np.linalg.norm(B[i]-A[i]))),(SR[i+1],float(np.linalg.norm(B[i+1]-A[i+1]))),(SR[i+1],0)]])
g_=lambda d:geser(RS,d if geser(RS,1)[40][1]<RS[40][1] else -d)      # d>0 ke arah sungai
pitak('aspalj',g_(-9.2),g_(9.2),.052)
for d in (-8.9,-1.15,1.15,8.9): pitak('marka',g_(d-.06),g_(d+.06),.064)
for d in (-5.0,5.0):
    for c,t in jejer(g_(d),7.5): b.obox('marka',*c,3.,.12,.05,.064,math.atan2(t[1],t[0]))
# median: kanstin, tanah, perdu pangkas, bunga, lampu dua lengan
MD=[i for i in range(len(RS)) if RS[i][0]<-246 and not(-392<RS[i][0]<-366) and RS[i][0]>-596]
for seg in np.split(np.array(MD),np.where(np.diff(MD)>1)[0]+1):
    P=RS[seg]; A_,B_=g_(-.72)[seg],g_(.72)[seg]
    for Q in (A_,B_): kanstin_bw(b,Q,.05,.20,.18,.6)
    for p,q,r,s_ in zip(A_[:-1],B_[:-1],B_[1:],A_[1:]): b.add('tanaht',[(*p,.20),(*q,.20),(*r,.20),(*s_,.20)],[(0,1,2,3)])
    for k,(c,t) in enumerate(jejer(P,2.1)):
        u=R.random()
        if u<.30: inst(SEMAK_K,(*c,.18),math.atan2(t[1],t[0]),(R.uniform(.8,1.15),R.uniform(.85,1.1),R.uniform(.7,1.05)))
        elif u<.85: inst(R.choice(RUMPUT),(*c,.2),R.random()*6,(.55,.42,R.uniform(.9,1.7)))
        elif u<.93: inst(FOX[2],(*c,.1),R.random()*6,R.uniform(.45,.6))
    for c,t in jejer(P,27.): pju(b,*c,math.atan2(t[1],t[0])+math.pi/2,True,9.2,.1)
[kanstin_bw(b,g_(d)[[i for i in range(len(RS)) if RS[i][0]>(-600 if d>0 else -500) and RS[i][0]<-384]],.05) for d in (9.32,-9.32)]
b.build('jalan_siring',True,('galv',))
# ---------- promenade ----------
b=Batch(); FL=np.array(tata.TEPI,float); FL=FL[FL[:,0]>-590]; ZT=.16
def ke_tepi(p,n):      # potong garis tepi siring dari titik p arah n
    best=None
    for a,c in zip(FL[:-1],FL[1:]):
        d=c-a; A_=np.array([[n[0],-d[0]],[n[1],-d[1]]]); D_=np.linalg.det(A_)
        if abs(D_)<1e-9: continue
        t,u=np.linalg.solve(A_,a-p)
        if -.001<=u<=1.001 and t>0 and (best is None or t<best): best=t
    return best
KX_=g_(9.45); ST=[]; tt_=np.gradient(RS,axis=0); tt_/=np.linalg.norm(tt_,axis=1)[:,None]; nn_=np.column_stack([tt_[:,1],-tt_[:,0]]); nn_=nn_ if nn_[40][1]<0 else -nn_
for i in range(len(RS)):
    if -588<RS[i][0]<-372:
        L_=ke_tepi(KX_[i],nn_[i]); L_ and L_<45 and ST.append((KX_[i],nn_[i],L_,SR[i]))
def jl(m,f0,f1,z,z1=None):
    for (p,n,L,s0),(q,o,M_,s1) in zip(ST[:-1],ST[1:]):
        a0,a1,c0,c1=f0(L),f0(M_),f1(L),f1(M_); b.add(m,[(*(p+n*a0),z),(*(p+n*c0),z if z1 is None else z1),(*(q+o*c1),z if z1 is None else z1),(*(q+o*a1),z)],[(0,1,2,3)],[[(s0,a0),(s0,c0),(s1,c1),(s1,a1)]])
jl('andesit',lambda L:0,lambda L:min(L,11.),ZT); jl('rumputl',lambda L:min(L,11.),lambda L:max(min(L,11.),L-3.2),ZT-.02); jl('andesit',lambda L:max(min(L,11.),L-3.2),lambda L:L,ZT); jl('pemandu',lambda L:1.35,lambda L:1.72,ZT+.012)
jl('hijaumt',lambda L:L-.62,lambda L:L-.62,ZT,ZT+.50); jl('hijaumt',lambda L:L-.62,lambda L:L-.05,ZT+.50); jl('hijaumt',lambda L:L-.05,lambda L:L-.05,ZT+.5,ZT-.4); jl('kanstin',lambda L:L-1.15,lambda L:L-1.15,ZT,ZT+.12); jl('kanstin',lambda L:L-1.15,lambda L:L-.62,ZT+.12)
PG=np.array([p+n*(L-.32) for p,n,L,_ in ST]); Z_=ZT+.5
for c,t in jejer(PG,1.9):      # pagar besi: tiang berkepala, panel atas & bawah, ikal dan wajik emas
    a=math.atan2(t[1],t[0]); p,q=[c+t*e for e in (-.95,.95)]; b.obox('hitamk',*p,.13,.13,Z_,Z_+.98,a); b.obox('emas',*p,.15,.15,Z_+.72,Z_+.80,a); b.cyl('hitamk',*p,.085,.02,Z_+.98,Z_+1.10,8)
    for z in (.10,.28,.66,.86): balok(b,'hitamk',(*p,Z_+z),(*q,Z_+z),.035,.035)
    for k in range(4):
        m_=p+t*(.34+.41*k); E=[(*(m_+t*.155*math.cos(e)),Z_+.47+.155*math.sin(e)) for e in np.linspace(0,2*math.pi,13)]; [cap(b,'hitamk',u,v,.012,.012,4) for u,v in zip(E[:-1],E[1:])]; d=.085; E=[(*(m_+t*x),Z_+.47+y) for x,y in ((d,0),(0,d),(-d,0),(0,-d),(d,0))]; [cap(b,'emas',u,v,.014,.014,4) for u,v in zip(E[:-1],E[1:])]
        cap(b,'hitamk',(*(m_+t*.205),Z_+.28),(*(m_+t*.205),Z_+.66),.012,.012,4); [cap(b,'hitamk',(*(m_+t*(e-.1)),Z_+.66),(*(m_+t*(e+.1)),Z_+.86),.009,.009,4) for e in (-.1,.1)]; [cap(b,'hitamk',(*(m_+t*(e+.1)),Z_+.66),(*(m_+t*(e-.1)),Z_+.86),.009,.009,4) for e in (-.1,.1)]
def titik(x,d):      # titik promenade pada x (di garis kanstin), d meter dari kanstin
    i=min(range(len(ST)),key=lambda k:abs(ST[k][0][0]-x)); p,n,L,_=ST[i]; return p+n*(d if d>=0 else L+d),math.atan2(-n[1],-n[0])-math.pi/2      # sudut: +y lokal menghadap jalan
def bangku(x,y,a,z):
    f=lambda u,v:(x+u*math.cos(a)-v*math.sin(a),y+u*math.sin(a)+v*math.cos(a))
    for k in range(5): balok(b,'geladak',(*f(-.75,-.2+.10*k),z+.44),(*f(.75,-.2+.10*k),z+.44),.075,.03)
    for k in range(4): balok(b,'geladak',(*f(-.75,-.28-.03*k),z+.56+.10*k),(*f(.75,-.28-.03*k),z+.56+.10*k),.03,.075)
    for u in (-.68,.68): [cap(b,'hitamk',(*f(u,v0),z+z0),(*f(u,v1),z+z1),.022,.022,6) for v0,z0,v1,z1 in ((.24,0,.14,.42),(-.34,0,-.22,.42),(-.24,.42,-.39,.92),(-.26,.42,.24,.42),(.24,.42,.26,.64),(.26,.64,-.30,.66))]
TR=[(-421.2,-197.2),(-443.2,-205.6)]
for x in range(-578,-378,11):
    if -413<x<-380: continue
    p,a=titik(x,3.1); min(math.dist(p,q) for q in TR)>3 and bangku(*p,a,ZT); q,a2=titik(x+5,-2.4); bangku(*q,a2,ZT)
for x in np.arange(-575,-376,16.5):
    if -411<x<-382: continue
    p,a=titik(x,2.4); lampu_taman(*p,ZT); q,_=titik(x+8,-2.0); lampu_taman(*q,ZT); b.cyl('galv',*(q+np.array((.9,.3))),.20,.26,ZT+.15,ZT+.75,14)
for x,y in TR:      # menara silinder 'Paser MAS'
    b.cyl('batub',x,y,1.85,1.85,ZT,ZT+.28,8); b.cyl('batub',x,y,1.6,1.6,ZT+.28,ZT+.5,8); bubut(b,'hijaumt',x,y,[(1.22,ZT+.5),(1.22,ZT+1.0),(1.10,ZT+1.05)],48); bubut(b,'anyam',x,y,[(1.10,ZT+1.05),(1.10,ZT+7.1)],64,(3,0,2.6)); bubut(b,'hijaumt',x,y,[(1.10,ZT+7.1),(1.24,ZT+7.12),(1.24,ZT+7.62),(1.18,ZT+7.63)],48); bubut(b,'pitam',x,y,[(1.18,ZT+7.63),(1.18,ZT+8.20)],64,(1,0,1)); bubut(b,'hijaumt',x,y,[(1.18,ZT+8.2),(1.26,ZT+8.21),(1.26,ZT+8.72),(1.0,ZT+8.74),(0,ZT+8.76)],48)
# ---------- panggung & huruf ----------
CH=np.array((-396.6,-192.4)); EX=np.array((-.9204,-.3910)); NF=np.array((-.3910,.9204)); AH=math.atan2(EX[1],EX[0]); H=lambda u,v:tuple(CH+EX*u+NF*v)
ZP_=.64; PP=[(-12.9,-1.75),(12.9,-1.75),(12.9,2.6),(8.6,2.6),(7.2,1.75),(-7.2,1.75),(-8.6,2.6),(-12.9,2.6)]; W_=[H(*p) for p in PP]; datar(b,'ubinp',W_,ZP_,AH,H(0,0)); tepi_p(b,'batub',W_,ZT,ZP_-.05); tepi_p(b,'ubinp',[H(u*1.003,v*1.006) for u,v in PP],ZP_-.05,ZP_+.001)
datar(b,'ubinp',[H(*p) for p in ((-8.6,2.6),(-7.2,1.75),(7.2,1.75),(8.6,2.6),(8.6,3.3),(-8.6,3.3))],ZT+.05,AH,H(0,0)); tepi_p(b,'batub',[H(*p) for p in ((-8.6,1.5),(8.6,1.5),(8.6,3.3),(-8.6,3.3))],ZT,ZT+.05)
for s_ in (-1,1):
    for k in range(2): b.obox('ubinp',*H(s_*(12.9+.17+.34*(1-k)),.4),.34,4.3,ZT,ZT+.16*(k+1),AH)
    c=H(s_*8.0,2.75); b.cyl('hitamk',*c,.30,.38,ZT,ZT+.5,18); b.cyl('tanaht',*c,.34,.34,ZT+.47,ZT+.49,14); inst(PALMPOT,(*c,ZT+.45),1.,.9)
b.obox('batub',*H(.6,1.75),.95,.62,ZT+.05,ZT+.62,AH); b.obox('hitamk',*H(.6,1.78),.86,.54,ZT+.62,ZT+.64,AH)
for u in (-5.6,-2.2,2.8,5.6):      # lampu sorot berkerangkeng
    c=H(u,2.75); b.obox('batub',*c,.22,.22,ZT,ZT+.25,AH); b.obox('hitamk',*c,.24,.16,ZT+.3,ZT+.5,AH); b.obox('lampup',*H(u,2.66),.2,.01,ZT+.32,ZT+.48,AH)
    for x in (-.2,-.07,.07,.2): [cap(b,'hitamk',(*H(u+x,2.75+y),ZT+.22),(*H(u+x,2.75+y),ZT+.58),.008,.008,4) for y in (-.2,.2)]
    for z in (.22,.40,.58): E=[(*H(u+x,2.75+y),ZT+z) for x,y in ((-.2,-.2),(.2,-.2),(.2,.2),(-.2,.2),(-.2,-.2))]; [cap(b,'hitamk',p,q,.008,.008,4) for p,q in zip(E[:-1],E[1:])]
ZB=ZP_+.66; b.obox('batub',*H(0,-.25),17.4,1.2,ZP_,ZB-.06,AH); b.obox('hitamk',*H(0,-.25),17.5,1.3,ZB-.06,ZB,AH); b.quad('motifk',(*H(8.7,.36),ZP_+.01),(*H(-8.7,.36),ZP_+.01),(*H(-8.7,.36),ZB-.07),(*H(8.7,.36),ZB-.07),[(5.8,0),(0,0),(0,1),(5.8,1)][::1])
b.build('siring_kandilo',True,('hitamk','emas','anyam','hijaumt','pitam','galv'))
_ft={k:bpy.data.fonts.load('/usr/share/fonts/truetype/liberation/Liberation'+f) for k,f in (('s','Sans-Bold.ttf'),('r','Serif-Bold.ttf'))}
def huruf(ch,m,u,z,lb,tg,tebal=.50,font='s',gemuk=.030,miring=0.,v=-.25):      # huruf timbul: kotak pas lb x tg, tepi tumpul
    cu=bpy.data.curves.new('h'+ch,'FONT'); cu.body=ch; cu.font=_ft[font]; cu.size=1; cu.offset=gemuk; cu.extrude=.1; cu.bevel_depth=0; cu.resolution_u=10; o=bpy.data.objects.new('h',cu); COL.objects.link(o); bpy.context.view_layer.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
    V=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',V); V=V.reshape(-1,3); lo_,hi_=V.min(0),V.max(0); X=(V[:,0]-(lo_[0]+hi_[0])/2)/(hi_[0]-lo_[0])*lb; Y=(V[:,1]-lo_[1])/(hi_[1]-lo_[1])*tg; D_=V[:,2]/.1*tebal/2; uvx=X+u; uvy=Y/tg
    if miring: c,s_=math.cos(miring),math.sin(miring); yc=Y-tg/2; X,Y=X*c-yc*s_,X*s_+yc*c+tg/2
    # X lokal ke kanan pembaca = EX, muka menghadap jalan = NF
    W=np.column_stack([CH[0]+EX[0]*(u+X)+NF[0]*(v+D_),CH[1]+EX[1]*(u+X)+NF[1]*(v+D_),z+Y]); me.vertices.foreach_set('co',W.ravel()); me.flip_normals() if np.cross(EX,NF)*-1<0 and 0 else None
    uv=me.uv_layers.new(name='UVMap') if not me.uv_layers else me.uv_layers[0]; uv.name='UVMap'; li=np.empty(len(me.loops),'i'); me.loops.foreach_get('vertex_index',li); uv.data.foreach_set('uv',np.column_stack([uvx[li],uvy[li]]).astype('f').ravel()); me.materials.clear(); me.materials.append(MT[m]); me.update(); COL.objects.link(bpy.data.objects.new('huruf_'+ch,me))
huruf('I','hI',-5.85,ZB,.74,2.02); huruf('L','hL',-3.78,ZB+1.50,1.02,1.58,font='r'); huruf('O','hO',-2.52,ZB+1.50,1.22,1.52,font='r',gemuk=.045,miring=-.38); huruf('V','hL',-3.72,ZB,1.30,1.58,font='r'); huruf('E','hL',-2.48,ZB,1.12,1.50,font='r')
for ch,m,u,lb in (('P','hP',.35,1.32),('A','hA',1.98,1.62),('S','hS',3.47,1.34),('E','hE',4.76,1.22),('R','hR',6.10,1.42)): huruf(ch,m,u,ZB,lb,2.02)
# ---------- pohon, taman tugu di kaki jembatan ----------
for k,x in enumerate((-377,-418,-431,-452,-463,-474,-500,-511,-523,-534,-546,-557,-569)): p,_=titik(x,5.3 if k%2 else 3.9); tanam((KETAPANG,MANGGA,RINDANG[0],RINDANG[1%len(RINDANG)])[k%4],*p,R.uniform(.42,.62),ZT); b=Batch(); b.obox('kanstin',*p,1.3,1.3,ZT,ZT+.16,.38); b.obox('tanaht',*p,1.1,1.1,ZT+.1,ZT+.17,.38); b.build('bak')
b=Batch(); x,y=-487.5,-228.8; bubut(b,'batub',x,y,[(2.5,ZT),(2.5,ZT+.5),(2.05,ZT+.5),(2.05,ZT+.3),(0,ZT+.34)],28); tanam(MANGGA,x,y,1.0,ZT+.2)
x,y=-563.5,-272.5; [b.cyl(m,x,y,r,r,z0,z1,8) for m,r,z0,z1 in (('batub',5.2,ZT,ZT+.3),('hijaum',3.9,ZT+.3,ZT+.75),('ubinp',3.6,ZT+.75,ZT+.85),('batub',1.5,ZT+.85,ZT+1.4))]      # tugu perisai
for s_ in (-1,1): V=[(x+s_*.16*NF[0]+EX[0]*u,y+s_*.16*NF[1]+EX[1]*u,ZT+z) for u,z in ((0,1.4),(.85,1.9),(.85,4.2),(0,4.8),(-.85,4.2),(-.85,1.9))]; b.add('hitamk',V,[(0,1,2,3,4,5)]); V=[(x+s_*.19*NF[0]+EX[0]*u,y+s_*.19*NF[1]+EX[1]*u,ZT+z) for u,z in ((0,1.65),(.66,2.05),(.66,4.05),(0,4.5),(-.66,4.05),(-.66,2.05))]; b.add('emasu',V,[(0,1,2,3,4,5)],[[(u/1.4+.5,z/1.4) for u,z in ((0,0),(.66,.4),(.66,2.4),(0,2.85),(-.66,2.4),(-.66,.4))]])
b.obox('hitamk',x,y,1.7,.32,ZT+1.9,ZT+4.2,AH); [b.cyl('emas',x+EX[0]*u,y+EX[1]*u,.10,.02,ZT+4.3,ZT+5.2+h,8) for u,h in ((-.5,0),(-.25,.35),(0,.7),(.25,.35),(.5,0))]; b.build('tugu',True,('emas',))
# ---------- motor & mobil parkir, pengunjung ----------
for k,x in enumerate(np.r_[np.arange(-470,-413,1.9),np.arange(-379,-372,1.1),-405,-400.2,-393.5]): 
    if R.random()<.72: p,a=titik(x,-0.0); n=ST[min(range(len(ST)),key=lambda q:abs(ST[q][0][0]-x))][1]; motor(JM[k*3%7][0],*(p-n*1.25),.055,a+math.pi/2*(1 if k%5 else .8)+R.uniform(-.2,.2)+math.pi/2*0,JM[k*3%7][1])
for x in (-481,-488.5,-497,-512,-521,-540): p,a=titik(x,0); n=ST[min(range(len(ST)),key=lambda q:abs(ST[q][0][0]-x))][1]; put_car(*(p-n*1.5),.055,a)if 0 else put_car(*(p-n*1.5),a,.055)
_hd=AH-math.pi/2+math.pi      # menghadap jalan
for n,u,v,z,a,j in (('tamu1',-1.05,.95,ZP_,0,'bicara'),('tamu2',-.35,1.0,ZP_,.25,'bicara'),('ngopi1',4.3,1.0,ZP_,-.15,'diam'),('tamu3',7.6,1.2,ZP_,2.2,'bicara'),('jual2',8.3,.7,ZP_,-.9,'bicara'),('ngopi3',-6.6,1.1,ZP_,.4,'diam')): orang(n,*H(u,v),z,math.atan2(NF[1],NF[0])+math.pi/2+a,j)
pejalan('tamu1',[tuple(titik(x,2.9)[0]) for x in (-412,-425,-440,-455,-470)],ZT,1.1,-3); pejalan('jual2',[tuple(titik(x,3.6)[0]) for x in (-412.5,-425.5,-440.5,-455.5,-470.5)],ZT,1.1,-3); pejalan('ngopi3',[tuple(titik(x,2.3)[0]) for x in (-472,-455,-440,-420,-412)],ZT,1.2,-5); pejalan('jual1',[tuple(titik(x,-1.9)[0]) for x in (-450,-430,-412,-400)],ZT,1.05,-4)
for n,x,d,a in (('ngopi1',-433,-1.6,0),('jual1',-458,-1.6,.2)): p,a_=titik(x,d); orang(n,*p,ZT,a_+a,'diam')
