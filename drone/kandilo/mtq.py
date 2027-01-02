# Pelataran MTQ: lantai putih bermedali, selasar lengkung berkubah, gerbang utama, 6 pilar bermahkota emas, panggung, lapangan rumput
OM=np.array((-459.,-71.)); MV=np.array((.339,-.941)); MU=np.array((.941,.339)); AM=math.atan2(MU[1],MU[0]); ZL=.34
def Q(u,v): p=OM+MU*u+MV*v; return (float(p[0]),float(p[1]))
def kt(b,m,u0,u1,v0,v1,z0,z1): c=Q((u0+u1)/2,(v0+v1)/2); b.obox(m,*c,abs(u1-u0),abs(v1-v0),z0,z1,AM)
b=Batch(); DS=[(-3.2,-3.2),(39.7,-3.2),(39.7,95.),(-3.2,95.)]
datar(b,'pavingb',[Q(-7.5,-14),Q(45,-14),Q(48,88),Q(48,96),Q(-9,96),Q(-9,0)],.085,AM,Q(0,0)); datar(b,'ubinmt',[Q(*p) for p in DS],ZL,AM,Q(0,0)); tepi_p(b,'kanstin',[Q(*p) for p in DS],0,ZL-.001)
for v in (21.4,46.,69.8): c=Q(18.25,v); P=[(c[0]+MU[0]*x+MV[0]*y,c[1]+MU[1]*x+MV[1]*y) for x,y in ((-7,7),(7,7),(7,-7),(-7,-7))]; b.add('medali',[(*p,ZL+.006) for p in P],[(0,1,2,3)],[[(0,0),(1,0),(1,1),(0,1)]])
# panggung bertepi lengkung di ujung bundaran
tp=[(1.5,-9),(35,-9)]+[(35,1.5),(33.5,3.2),(30.5,3.6),(29.6,5.0),(27.6,5.2)]+[(18.25+9.3*math.cos(a),5.2+8.2*math.sin(a)) for a in np.linspace(.05,math.pi-.05,22)]+[(8.9,5.2),(6.9,5.0),(6.,3.6),(3,3.2),(1.5,1.5)]
for k,d in enumerate((0,.35,.70)): P=[Q(18.25+(u-18.25)*(1-d/18),v-d if v>0 else v) for u,v in tp]; datar(b,'ubinkr',P,ZL+.16*(k+1),AM,Q(0,0)); tepi_p(b,'terakota',P,ZL+.16*k,ZL+.16*(k+1)-.001)
datar(b,'terakota',[Q(18.25+11*math.cos(a),-9-7.2*math.sin(a)) for a in np.linspace(0,math.pi,20)],.20,AM,Q(0,0))
datar(b,'terakota',[Q(6,95),Q(30.5,95),Q(33,108),Q(8,109.5)],.20,AM,Q(0,0)); tepi_p(b,'kanstin',[Q(6,95),Q(30.5,95),Q(33,108),Q(8,109.5)],0,.199)
datar(b,'terakota',[Q(39.7,37),Q(47.5,37),Q(47.5,49),Q(39.7,49)],.20,AM,Q(0,0)); datar(b,'rumputl',[Q(33.,96),Q(47,92),Q(50,98),Q(44,104),Q(34.5,107.5)],.12,AM); datar(b,'rumputl',[Q(-9,96),Q(5.5,95.5),Q(7.6,109),Q(-6,113)],.12,AM)
b.build('mtq_lantai')
# ---------- selasar lengkung ----------
def lengkungan(f,cu,a,zs,h): return lancip(cu,a,zs,h,8)
def selasar(b,P0,P1,d=2.9,n=None,tg=4.15):      # deret lengkung: dua muka, pilar hijau tua berlis putih, atap datar
    L=math.dist(P0,P1); n=n or max(1,round(L/3.05)); w=L/n; a=math.atan2(P1[1]-P0[1],P1[0]-P0[0]); c_=((P0[0]+P1[0])/2,(P0[1]+P1[1])/2)
    for sg in (0,1):
        f=Muka(b,*(P0 if sg==0 else P1),a+sg*math.pi)
        for k in range(n):
            u=k*w; f.lubang('hijaum',u,u+w,ZL,tg,lengkungan(f,u+w/2,w/2-.42,2.35,1.15),d/2,.42,'hijaumt'); g_=lengkungan(f,u+w/2,w/2-.42,2.35,1.15); f.bingkai('hijaumt',g_,lengkungan(f,u+w/2,w/2-.28,2.35,1.33),d/2,d/2+.05,False)
        for k in range(n+1):
            u=k*w; f.kotak('hijaumt',u-.30,u+.30,d/2-.40,d/2+.10,ZL,tg-.05); f.kotak('hijaum',u-.12,u+.12,d/2+.02,d/2+.125,ZL+1.3,tg-.3); f.kotak('putih',u-.44,u+.44,d/2-.46,d/2+.16,ZL+1.10,ZL+1.22); f.kotak('hijaum',u-.40,u+.40,d/2-.44,d/2+.14,ZL,ZL+1.10); f.kotak('putih',u-.34,u+.34,d/2-.42,d/2+.14,tg-.42,tg-.32)
        for k in range(n):      # bidang di atas lengkung: panel timbul & garis
            u=(k+.5)*w; [f.bingkai('hijaumt',[(u+s_*(w*.36)-.10,tg-.95),(u+s_*(w*.36)+.10,tg-.95),(u+s_*(w*.36)+.10,tg-.55),(u+s_*(w*.36)-.10,tg-.55)],[(u+s_*(w*.36)-.15,tg-1.0),(u+s_*(w*.36)+.15,tg-1.0),(u+s_*(w*.36)+.15,tg-.5),(u+s_*(w*.36)-.15,tg-.5)],d/2,d/2+.04) for s_ in (-1,1)]; f.kotak('putih',u-w/2+.42,u+w/2-.42,d/2,d/2+.05,tg-.20,tg-.13)
        for u in np.arange(.35,L,.7): f.kotak('hijaumt',u-.05,u+.05,d/2+.10,d/2+.17,tg+.22,tg+.46)
        f.kotak('hijaumt',-.1,L+.1,d/2-.05,d/2+.16,tg,tg+.12); f.kotak('putih',-.15,L+.15,d/2-.05,d/2+.24,tg+.12,tg+.20); f.kotak('hijaum',-.1,L+.1,d/2-.08,d/2+.12,tg+.20,tg+.48); f.kotak('putih',-.12,L+.12,d/2-.10,d/2+.14,tg+.48,tg+.54)
    b.obox('atapbeton',*c_,L,d+.1,tg+.05,tg+.22,a); b.obox('putih',*c_,L,d-.1,tg-.02,tg+.04,a)
def kubahm(b,x,y,z,r):
    zz=np.linspace(0,1.22,26); rr=np.interp(zz,[0,.16,.34,.52,.70,.86,1.0,1.10,1.17,1.22],[.955,1.0,.995,.93,.80,.635,.44,.275,.14,.045]); bubut(b,'putih',x,y,[(r*.9,z-.16),(r*1.12,z-.14),(r*1.12,z),(r*.95,z+.02)],40); bubut(b,'kubahm',x,y,[(r*q,z+r*s_) for q,s_ in zip(rr,zz)],56,(1,0,1)); t=z+1.2*r
    bubut(b,'hijaumt',x,y,[(.10,t),(.14,t+.15),(.42,t+.32),(.44,t+.38),(.12,t+.46),(.07,t+.75),(.16,t+.86),(.05,t+1.0),(.03,t+1.9),(.004,t+2.2)],18)
def paviliun(b,u,v,s_=2.55,tg=5.6,r=2.25,besar=False,puter=0.):
    x,y=Q(u,v); w=s_*2
    for k in range(4):
        a=AM+puter+k*math.pi/2; f=Muka(b,x-s_*math.cos(a),y-s_*math.sin(a),a); h_=1.75 if besar else 1.45; zs=3.35 if besar else 2.75; a_=s_-.78
        g_=lancip(s_,a_,zs,h_,10); f.lubang('hijaum',0,w,ZL,tg,g_,s_,.45,'hijaumt'); f.bingkai('hijaumt',g_,lancip(s_,a_+.20,zs,h_+.24,10),s_,s_+.07,False)
        for c in (0,w): f.kotak('hijaumt',c-.44,c+.44,s_-.4,s_+.14,ZL,tg-.05); f.kotak('putih',c-.54,c+.54,s_-.45,s_+.24,ZL+1.15,ZL+1.30); f.kotak('hijaum',c-.50,c+.50,s_-.42,s_+.20,ZL,ZL+1.15); f.kotak('putih',c-.50,c+.50,s_-.45,s_+.20,tg-.75,tg-.62)
        for z in np.arange(ZL+1.55,tg-.85,.42): [f.q('hijaumt',c-.44,c+.44,z,z+.03,s_+.144) for c in (0,w)]
        f.kotak('hijaumt',.44,w-.44,s_,s_+.07,tg-.35,tg-.27); o=[(s_,tg-.95),(s_+.2,tg-.68),(s_,tg-.41),(s_-.2,tg-.68)]; f.poli('putih',o,s_+.05); [f.kotak('putih',u-.07,u+.07,s_+.24,s_+.46,tg+.06,tg+.20) for u in np.arange(-.2,w+.3,.42)]
        cap(b,'hitamk',f.P(s_,s_-.5,tg-.05),f.P(s_,s_-.5,tg-1.0),.012,.012,4) if k==0 else None
        e_=.004*(k%2); f.kotak('hijaumt',-.35,w+.35,s_-.2,s_+.28,tg+e_,tg+.20); f.kotak('putih',-.55,w+.55,s_-.2,s_+.50,tg+.20-e_,tg+.36+e_)      # selisih tipis: sudut dua lis tidak sebidang (dulu jadi kotak hitam)
    b.obox('atapbeton',x,y,w+.6,w+.6,tg+.05,tg+.34,AM+puter); bubut(b,'hijaum',x,y,[(r*.93,tg+.3),(r*.93,tg+.75)],40); kubahm(b,x,y,tg+.9,r)
b=Batch()
KV=(0,12.5,25.,42.8,60.6,73.1,85.6)
for u in (0,36.5):
    for k,v in enumerate(KV): paviliun(b,u,v,*((3.0,6.9,2.75,True) if k==3 else (2.5,5.5,2.2)))
    for k,(v0,v1) in enumerate(zip(KV[:-1],KV[1:])):
        e0,e1=(3.0 if k==3 else 2.5),(3.0 if k==2 else 2.5)
        if k in (2,3):      # di kiri-kanan paviliun besar: sayap lebih tinggi bersusur balustrade
            s0,s1=(v1-e1-3.4,v1-e1) if k==2 else (v0+e0,v0+e0+3.4); selasar(b,Q(u,s0),Q(u,s1),3.2,1,5.0); selasar(b,Q(u,v0+e0),Q(u,s0)) if k==2 else selasar(b,Q(u,s1),Q(u,v1-e1))
            for sd in (-1,1): [kt(b,'putih',u+sd*1.5-.07,u+sd*1.5+.07,q-.08,q+.08,5.5,6.15) for q in np.linspace(s0+.3,s1-.3,7)]; kt(b,'hijaum',u+sd*1.5-.14,u+sd*1.5+.14,s0,s1,6.15,6.3)
        else: selasar(b,Q(u,v0+e0),Q(u,v1-e1))
UT=((6.3,-7.5),(18.25,-8.6),(30.2,-7.5))      # deret ujung (panggung)
for k,(u,v) in enumerate(UT): paviliun(b,u,v,*((3.0,6.9,2.75,True) if k==1 else (2.4,5.5,2.1)))
selasar(b,Q(8.7,-7.7),Q(15.25,-8.4),2.9,2); selasar(b,Q(21.25,-8.4),Q(27.8,-7.7),2.9,2)
b.build('mtq_selasar',True,('kubahm',))
# ---------- gerbang utama menghadap sungai ----------
b=Batch(); GU,GV=18.5,92.; 
def topi(u0,u1,v0,v1,z):      # mahkota datar melebar ke atas
    A_=[Q(*p) for p in ((u0,v0),(u1,v0),(u1,v1),(u0,v1))]; B_=[Q(*p) for p in ((u0-.55,v0-.55),(u1+.55,v0-.55),(u1+.55,v1+.55),(u0-.55,v1+.55))]; b.add('hijaumt',[(*p,z) for p in A_]+[(*p,z+.62) for p in B_],[(i,(i+1)%4,4+(i+1)%4,4+i) for i in range(4)]+[(3,2,1,0)]); [b.quad('hijaumt',(*p,z+.62),(*q,z+.62),(*q,z+.80),(*p,z+.80)) for p,q in zip(B_,B_[1:]+B_[:1])]; datar(b,'atapbeton',B_,z+.74)
def pilon(u,w,d,tg,pk=True,v=GV):
    kt(b,'hijaum',u-w/2,u+w/2,v-d/2,v+d/2,ZL,tg); kt(b,'hijaumt',u-w/2-.08,u+w/2+.08,v-d/2-.08,v+d/2+.08,ZL,ZL+1.35); topi(u-w/2,u+w/2,v-d/2,v+d/2,tg)
    for sg in (0,1):
        c=Q(u-w/2 if sg==0 else u+w/2,v+d/2 if sg==0 else v-d/2); f=Muka(b,*c,AM+sg*math.pi); 
        for z in np.arange(2.2,tg-.3,.62): f.q('hijaumt',0,w,z,z+.03,.004)
        m=w/2; o=[(m+.22,2.1),(m+.22,tg-1.75),(m+.48,tg-1.25),(m,tg-.55),(m-.48,tg-1.25),(m-.22,tg-1.75),(m-.22,2.1)]; f.poli('putih',o,.045); f.bingkai('hijaumt',o,[(m+(x-m)*1.42,z+(.14 if z>tg-.9 else -.1 if z<2.5 else 0)) for x,z in o],.01,.07)
for s_ in (-1,1): pilon(GU+s_*6.1,2.7,3.0,10.2)
for sg in (0,1):      # badan tengah berbukaan lengkung lancip berundak
    c=Q(GU-4.75 if sg==0 else GU+4.75,GV+1.15 if sg==0 else GV-1.15); f=Muka(b,*c,AM+sg*math.pi); a_=2.15; zs=4.3; g_=[(4.75+a_+.45,ZL),(4.75+a_+.45,3.0),(4.75+a_,3.4),(4.75+a_,zs)]+lancip(4.75,a_,zs,2.4,8)[1:-1]+[(4.75-a_,zs),(4.75-a_,3.4),(4.75-a_-.45,3.0),(4.75-a_-.45,ZL)]
    L_=g_[::-1]; f.q('hijaum',0,L_[0][0],ZL,9.3,0); f.q('hijaum',L_[-1][0],9.5,ZL,9.3,0)
    for p,q in zip(L_[:-1],L_[1:]):
        if q[0]-p[0]>1e-4: b.add('hijaum',[f.P(p[0],0,p[1]),f.P(q[0],0,q[1]),f.P(q[0],0,9.3),f.P(p[0],0,9.3)],[(0,1,2,3)])
        b.quad('ubinmt',f.P(p[0],0,p[1]),f.P(p[0],-1.15,p[1]),f.P(q[0],-1.15,q[1]),f.P(q[0],0,q[1]))
    f.bingkai('hijaumt',g_,[(4.75+(x-4.75)*1.13,z+(.34 if z>zs+.5 else .0)) for x,z in g_],0,.14,False)
    for z in np.arange(2.2,9.2,.62): w_=max([abs(x-4.75) for x,zz in g_ if zz>=z-.3] or [0])*1.15; [f.q('hijaumt',*q,z,z+.03,.004) for q in ((0,4.75-w_-.1),(4.75+w_+.1,9.5))]
    for e_,z_ in ((1.34,.62),(1.52,.95)): f.bingkai('hijaumt',[(4.75+(x-4.75)*e_,z+z_*.55 if z>zs+.3 else z) for x,z in g_[2:-2]],[(4.75+(x-4.75)*(e_+.022),z+z_*.55+.045 if z>zs+.3 else z) for x,z in g_[2:-2]],0,.035,False)
    o=[(4.75,7.45),(5.35,8.25),(4.75,9.05),(4.15,8.25)]; f.poli('putih',o,.05); f.bingkai('hijaumt',o,[(4.75+(x-4.75)*1.2,8.25+(z-8.25)*1.2) for x,z in o],0,.07)
kt(b,'hijaum',GU-2.9,GU+2.9,GV-1.13,GV+1.13,9.28,10.6); topi(GU-2.9,GU+2.9,GV-1.15,GV+1.15,10.6); [kt(b,'hijaumt',GU+s_*2.9 if s_>0 else GU-4.75,GU+4.75 if s_>0 else GU-2.9,GV-1.2,GV+1.2,9.28,9.5) for s_ in (-1,1)]
pilon(-5.,2.4,2.2,8.6); pilon(42.,2.4,2.2,8.6)
def pilar_emas(u,v):      # pilar bulat hijau, kaki putih, mahkota daun emas
    x,y=Q(u,v); b.obox('putih',x,y,1.5,1.5,.1,ZL+.35,AM); b.obox('hijaumt',x,y,1.3,1.3,ZL+.35,ZL+1.15,AM); b.obox('putih',x,y,1.45,1.45,ZL+1.15,ZL+1.35,AM); bubut(b,'putih',x,y,[(.66,ZL+1.35),(.70,ZL+1.45),(.56,ZL+1.62)],28); bubut(b,'hijaum',x,y,[(.50,ZL+1.6),(.48,ZL+4),(.43,7.1)],32)
    for k in range(20): a=k*math.pi/10; cap(b,'hijaumt',(x+.497*math.cos(a),y+.497*math.sin(a),ZL+1.65),(x+.432*math.cos(a),y+.432*math.sin(a),7.05),.016,.014,4)
    bubut(b,'emas',x,y,[(.46,7.1),(.52,7.14),(.46,7.22),(.44,7.3),(.50,7.75),(.66,8.1)],28)
    for rw,(z0,h,r0,r1,n) in enumerate(((7.24,.42,.47,.68,10),(7.52,.48,.49,.82,10))):      # daun akantus melengkung keluar
        for k in range(n):
            a=(k+rw*.5)*2*math.pi/n; c,s_=math.cos(a),math.sin(a); P=[((r0+(r1-r0)*t**2.2),z0+h*math.sin(t*1.9)) for t in np.linspace(0,1,6)]
            for i,((ra,za),(rb,zb_)) in enumerate(zip(P[:-1],P[1:])): wa,wb=.155*(1-(i/5)**3*.8),.155*(1-((i+1)/5)**3*.8); b.add('emas',[(x+ra*c-s_*wa,y+ra*s_+c*wa,za),(x+ra*c+s_*wa,y+ra*s_-c*wa,za),(x+rb*c+s_*wb,y+rb*s_-c*wb,zb_),(x+rb*c-s_*wb,y+rb*s_+c*wb,zb_)],[(0,1,2,3)])
    for k in range(4):
        a=AM+math.pi/4+k*math.pi/2; c=(x+.72*math.cos(a),y+.72*math.sin(a),8.02); E=[(c[0]+.15*(1-q*.11)*math.cos(q*.9)*math.cos(a),c[1]+.15*(1-q*.11)*math.cos(q*.9)*math.sin(a),c[2]+.15*(1-q*.11)*math.sin(q*.9)) for q in range(8)]; [cap(b,'emas',p,q,.05,.045,6) for p,q in zip(E[:-1],E[1:])]
    b.obox('emas',x,y,1.5,1.5,8.16,8.32,AM); b.obox('putih',x,y,1.3,1.3,8.32,8.40,AM)
for u in (-1.3,2.9,7.1,29.9,34.1,38.3): pilar_emas(u,GV)
b.build('mtq_gerbang',True,('emas',))
# ---------- bak tanaman, lampu sorot tinggi, lapangan ----------
b=Batch()
for u,v in ((31.5,101),(34.5,99.5),(37.5,98),(41,96.5),(1.5,101.5),(-2.5,102.5),(-6,103.5),(41.6,30),(41.6,33.5),(41.6,54),(41.6,60)): x,y=Q(u,v); b.obox('hijaumt',x,y,1.9,1.5,.1,.52,AM); b.obox('hijaum',x,y,2.0,1.6,.44,.56,AM); b.obox('tanaht',x,y,1.7,1.3,.5,.57,AM); inst(SEMAK_K,(x,y,.55),AM,(1.1,1.35,R.uniform(.7,1.)))
def tiang_sorot(x,y,h=19.):
    b.cyl('galv',x,y,.20,.10,0,h,14); b.obox('kanstin',x,y,.8,.8,0,.35); E=[(x+.75*math.cos(a),y+.75*math.sin(a),h) for a in np.linspace(0,6.283,13)]; [cap(b,'galv',p,q,.03,.03,5) for p,q in zip(E[:-1],E[1:])]
    for a in np.arange(0,6.2,1.57): cap(b,'galv',(x,y,h-.2),(x+.75*math.cos(a),y+.75*math.sin(a),h),.025,.025,5); b.obox('batub',x+.8*math.cos(a),y+.8*math.sin(a),.16,.48,h+.05,h+.42,a); b.obox('lampup',x+.89*math.cos(a),y+.89*math.sin(a),.02,.42,h+.08,h+.39,a)
for u,v in ((18,-12.5),(-5,43),(44,90),(43.5,0)): tiang_sorot(*Q(u,v))
LP=[(-479,-67),(-534,-85),(-497,-203),(-441,-181)]; datar(b,'rumputl',LP,.10); 
def pagar_jala(A_,B_,h=5.,topang=True,sis=1):      # pagar kawat tinggi lapangan
    L=math.dist(A_,B_); n=max(1,round(L/3.)); t=(np.array(B_)-A_)/L; nr=np.array((-t[1],t[0]))*sis; P=[np.array(A_)+t*L*k/n for k in range(n+1)]; a=math.atan2(t[1],t[0]); b.obox('kanstin',*((np.array(A_)+B_)/2),L,.25,0,.5,a)
    for k,p in enumerate(P):
        cap(b,'galv',(*p,.3),(*p,h),.055,.055,8); topang and cap(b,'galv',(*(p+nr*1.9),.05),(*p,h*.62),.045,.045,7)
        if k<n: q=P[k+1]; [cap(b,'galv',(*p,z),(*q,z),.032,.032,6) for z in (1.4,2.6,3.8,h)]; b.add('jalak',[(*p,.5),(*q,.5),(*q,h),(*p,h)],[(0,1,2,3)],[[(0,0),(L/n,0),(L/n,h-.5),(0,h-.5)]])
pagar_jala(LP[2],LP[3],5.,True,-1); pagar_jala(LP[1],LP[2],3.2,False); pagar_jala(LP[0],LP[1],3.2,False)
for c,o in ((np.array((-506,-78.)),1),(np.array((-470,-190.)),-1)):      # gawang
    t=np.array((-.95,-.312)); n_=np.array((.312,-.95))*-o; p,q=c-t*3.66,c+t*3.66; [cap(b,'putihj',(*e,.1),(*e,2.54),.06,.06,10) for e in (p,q)]; cap(b,'putihj',(*p,2.54),(*q,2.54),.06,.06,10); [cap(b,'putihj',(*e,2.54),(*(e+n_*1.6),.1),.03,.03,6) for e in (p,q)]; b.add('jalak',[(*p,2.5),(*q,2.5),(*(q+n_*1.6),.1),(*(p+n_*1.6),.1)],[(0,1,2,3)],[[(0,0),(7.3,0),(7.3,2.9),(0,2.9)]])
# jalan kecil di barat lapangan & jalan sisi kanan MTQ, trotoar
LRh=tata.halus(tata.LR,4); pita(b,'aspalj',np.column_stack([LRh,LRh[:,0]*0]),-8,8,.056)
for d in (-7.7,7.7): pita(b,'marka',np.column_stack([LRh,LRh[:,0]*0]),d-.06,d+.06,.068)
for s_ in (-1,1): P_=geser(LRh,s_*8.15)[3:-3]; kanstin_bw(b,P_[3:] if P_[0][0]<-400 else P_[:-3],.05)      # sisi barat dibuka selebar belokan bundaran
Q_=geser(LRh,0)[6:-7]; [kanstin_bw(b,geser(Q_,e),.05,.2,.18,.6) for e in (-.6,.6)]; pita(b,'tanaht',np.column_stack([Q_,Q_[:,0]*0]),-.55,.55,.2); [inst(SEMAK_K,(*c,.18),math.atan2(t[1],t[0]),(R.uniform(.8,1.1),1,R.uniform(.7,1))) if k%3==0 else inst(R.choice(RUMPUT),(*c,.2),k,(.5,.5,1.3)) for k,(c,t) in enumerate(jejer(Q_,2.2))]; [pju(b,*c,math.atan2(t[1],t[0])+math.pi/2) for c,t in jejer(Q_,30)]
datar(b,'aspalk',tata.SIMPANG,.072); datar(b,'rumputl',tata.TAMAN,.12); bubut(b,'pavingb',-366,-62.5,[(6.8,.1),(6.8,.5),(0,.51)],36,(40,0,4)); 
AK[0]=b
def bangku(u,v,a=0.):      # bangku taman besi-kayu
    x,y=Q(u,v); a+=AM; f=Muka(b,x-.8*math.cos(a),y-.8*math.sin(a),a); [K(f,'kayup',0,1.6,-.42+q*.15,-.30+q*.15,ZL+.42,ZL+.46) for q in range(3)]; [K(f,'kayup',0,1.6,-.50,-.46,ZL+.58+q*.16,ZL+.69+q*.16) for q in range(3)]; [(balok(b,'hitamk',f.P(e,.0,ZL),f.P(e,.0,ZL+.42),.05,.05),balok(b,'hitamk',f.P(e,-.5,ZL),f.P(e,-.54,ZL+1.05),.05,.05),balok(b,'hitamk',f.P(e,-.5,ZL+.40),f.P(e,.02,ZL+.40),.05,.05)) for e in (.12,1.48)]
for v in (6.5,18.7,31,36.5,48.5,54,67,79): bangku(3.2,v,-math.pi/2); bangku(33.3,v,math.pi/2)
# trotoar beton berlembar di keliling MTQ + halte kecil
for P in ([Q(45.2,2),Q(48.4,88)],[(-470,-50),(-452,-46),(-436,-44)],): 
    for c,t in jejer(P,1.25): b.obox('betonk',*c,1.18,1.9,.06,.115,math.atan2(t[1],t[0]))
hx,hy=Q(45.6,30); a=AM-math.pi/2; f=Muka(b,hx-1.8*math.cos(a),hy-1.8*math.sin(a),a); [b.obox('galv',*f.P(u,d,0)[:2],.09,.09,.1,2.7) for u in (.1,3.5) for d in (0,-1.5)]; K(f,'catv',-.3,3.9,-1.8,.6,2.7,2.95,(.42,.38,.50)); K(f,'catv',0,3.6,-1.55,-1.5,.5,2.1,(.50,.46,.58)); K(f,'betonm',.3,3.3,-1.3,-.9,.1,.52)
# ubin salem bergaris abu di gerbang samping & gerbang utama
for k in range(4): kt(b,'andesit',39.9,47.3,38.2+k*2.9,38.9+k*2.9,.2,.207); kt(b,'andesit',9.5+k*5.6,10.6+k*5.6,96,107.5,.2,.207) if k!=3 else None
b.build('mtq_lapangan',True,('galv',))
Lg=np.array([(-541,-82.),(-500,-208.)]); b=Batch(); pita(b,'aspalj',np.column_stack([tata.halus(Lg,8),tata.halus(Lg,8)[:,0]*0]),-7.,-3.2,.05); b.build('gang')
# pepohonan persis deretan di citra satelit: palem ekor tupai berseling pohon rindang
def jajar(P,st,pl,s0=.5,s1=.68):
    for k,(c,t) in enumerate(jejer(P,st)): c=c+np.array((R.uniform(-.5,.5),R.uniform(-.5,.5))); (tanam(FOX[k%3],*c,R.uniform(.95,1.2),.08) if pl and k%2 else tanam(RB[(k*3)%len(RB)],*c,R.uniform(s0,s1),.08))
jajar([Q(-6,1),Q(-6.3,90)],3.5,False,.75,1.0); jajar([(-471,-47),(-452,-43),(-436,-41),(-424,-52),(-414,-64),(-407,-82),(-404,-88)],3.6,True,.72,1.0); jajar([(-398,-108),(-391,-124),(-386,-140),(-383,-152)],3.8,True,.7,.95); jajar([(-538,-90),(-506,-168)],3.6,False,.62,.85); jajar([(-507,-176),(-499,-203)],3.6,False,.7,.9); jajar([Q(33,103),Q(47,96)],4.5,True); jajar([Q(4,104),Q(-6,108)],3.5,False,.5,.6)
jajar([(-380,-66),(-388,-50),(-383,-27),(-366,-23)],5.5,False,.5,.65)
LU=[(-532,-78),(-500,-66),(-476,-60),(-470,-51),(-452,-47),(-437,-46),(-424,-58),(-438,-52),(-455,-58),(-462,-66),(-480,-65)]; b=Batch(); datar(b,'rumputl',LU,.05); b.build('lot_utara')      # lahan di utara lapangan: rumput liar berselang tanah
for i in range(1500): x,y=R.uniform(-532,-424),R.uniform(-80,-44); tata.di(LU,x,y) and inst(R.choice(RUMPUT),(x,y,.02),R.random()*6,(R.uniform(.7,1.3),R.uniform(.7,1.3),R.uniform(.35,.9)))
for i in range(2600): x,y=R.uniform(-536,-440),R.uniform(-204,-66); tata.di(LP,x,y) and inst(R.choice(RUMPUT),(x,y,.04),R.random()*6,(R.uniform(.9,1.5),R.uniform(.9,1.5),R.uniform(.22,.42)))
# pengunjung & mobil
for n,u,v,a,j in (('tamu3',16,36,.4,'bicara'),('jual2',16.9,36.6,2.7,'bicara'),('tamu2',23.5,57,1.5,'diam'),('ngopi3',18.2,99,0,'bicara'),('tamu1',19.1,99.6,2.9,'bicara')): orang(n,*Q(u,v),ZL if v<95 else .2,a+AM,j)
pejalan('ngopi1',[Q(18,104),Q(18.3,92),Q(17,70),Q(15,40)],ZL,1.2,-4); pejalan('jual1',[Q(8,30),Q(26,34),Q(30,60)],ZL,1.1,-2); pejalan('tamu1',[Q(28,80),Q(24,50),Q(20,20)],ZL,1.1,0)
for x,y,a in ((-388.2,-148,-1.25),(-392.6,-132,-1.2),(-525,-76,-1.25),(-529,-77.5,-1.25),(-533,-79,-1.25),(-419,-175.4,.34)): put_car(x,y,a,.06)
