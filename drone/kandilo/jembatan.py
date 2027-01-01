# Jembatan Kandilo: lengkung rangka baja hijau 80 m, dua lengkung samping 42 m, gelagar hijau, lisplang merah, pilar merah, tanjakan di kedua sisi
JL_=np.linalg.norm(tata.JB-tata.JA); JD=(tata.JB-tata.JA)/JL_; JN=np.array((-JD[1],JD[0])); U0,U1=200.7,280.7; JSd=math.atan2(JD[1],JD[0])
def zj(u):      # lengkung memanjang lantai
    u=np.asarray(u,float); k=np.where(u<241,(u/241),(JL_-u)/(JL_-241)); k=np.clip(k,0,1); return .06+9.0*(1-(1-k)**1.9)*np.clip(k/.10,0,1)**.35
def J(u,v,z=0.): p=tata.JA+JD*u+JN*v; return (float(p[0]),float(p[1]),float(zj(u))+z)
b=Batch(); US=np.r_[np.arange(-2,JL_+2,2.)]
def lajur(m,v0,v1,z0,z1,lo=-2,hi=1e9,uvv=0):
    for p,q in zip(US[:-1],US[1:]):
        if p<lo or q>hi: continue
        L=math.hypot(v1-v0,z1-z0); b.add(m,[J(p,v0,z0),J(q,v0,z0),J(q,v1,z1),J(p,v1,z1)],[(0,1,2,3)],[[(p,v0 if uvv else 0),(q,v0 if uvv else 0),(q,v1 if uvv else L),(p,v1 if uvv else L)]])
def profil(m,P,lo=-2,hi=1e9): [lajur(m,p[0],q[0],p[1],q[1],lo,hi) for p,q in zip(P,P[1:]+P[:1])]      # penampang searah jarum jam dilihat dari pangkal
lajur('aspalj',-3.5,3.5,0,0,uvv=1); [lajur('marka',s_*3.28-.05,s_*3.28+.05,.006,.006) for s_ in (-1,1)]
for s_ in (-1,1):
    P=[(3.74,.17),(4.98,.17),(4.98,-.42),(3.74,-.42)]; PR=[(4.98,-.62),(4.98,.62),(4.90,.66),(4.90,.78),(5.36,.78),(5.36,.64),(5.26,.58),(5.26,-.12),(5.40,-.20),(5.40,-.62)]
    for m,Q in (('turap',P),('merahj',PR)): Q=[(s_*v,z) for v,z in Q]; profil(m,Q if s_<0 else Q[::-1])
    for k,u in enumerate(np.arange(0,JL_,.62)): p=J(u+.31,s_*3.62); balok(b,('kanstin','hitamc')[k%2],J(u+.006,s_*3.62,.07),J(u+.61,s_*3.62,.07),.24,.30)
    for u in np.arange(1,JL_-1,2.): balok(b,'merahp',J(u,s_*5.12,.76),J(u,s_*5.12,1.30),.13,.13); u<JL_-3 and [cap(b,'merahp',J(u,s_*5.12,z),J(u+2,s_*5.12,z),.033,.033,7) for z in (1.0,1.22)]
    for u in np.arange(3,JL_,4.): cap(b,'galv',J(u,s_*5.20,.12),J(u,s_*5.52,.05),.05,.05,7)      # lubang air
lajur('betonw',5.0,-5.0,-.45,-.45)
lo,hi=46,JL_-38      # gelagar pelat hijau dengan pengaku tegak
for s_ in (-1,1):
    for v in (4.55,1.6):
        d=-1.75
        for p,q in zip(US[:-1],US[1:]):
            if p<lo or q>hi: continue
            balok(b,'hijauj',J(p,s_*v,(-.45+d)/2),J(q,s_*v,(-.45+d)/2),.05,1.28); [balok(b,'hijauj',J(p,s_*v,z),J(q,s_*v,z),.44,.05) for z in (-.47,d)]
            [balok(b,'hijauj',J(p+.6,s_*(v+e),d+.04),J(p+.6,s_*(v+e),-.5),.16 if 0 else .03,.17,(JN[0],JN[1],0)) for e in (.1,-.1)]
for u in np.arange(lo+2,hi,6.667): balok(b,'hijauj',J(u,-4.5,-1.0),J(u,4.5,-1.0),.25,.6); u<hi-7 and [balok(b,'hijauj',J(u,-s_*4.3,-1.5),J(u+6.667,s_*4.3,-1.5),.12,.12) for s_ in (-1,1)]
# pilar
def pilar(u,besar=False,air=False):
    z=float(zj(u))-1.8; r=1.35 if besar else .62; bawah=AIR-2 if air else 0
    for s_ in (-1,1):
        p=J(u,s_*(4.9 if besar else 3.3)); b.cyl('merahj',p[0],p[1],r,r,bawah,z-(1.2 if besar else .9),28); b.cyl('hijaumt' if 0 else 'merahp',p[0],p[1],r+.12,r+.12,bawah+(1.9 if air else 0),bawah+(2.2 if air else .35),28)
    p=J(u,0); w=12.9 if besar else 9.4; b.obox('merahj',p[0],p[1],3.3 if besar else 1.5,w,z-1.25 if besar else z-.95,z,JSd)
    if besar:
        b.obox('kanstin',p[0],p[1],5.2,15.,AIR-2,AIR+.9,JSd)
        for s_ in (-1,1):
            q=J(u,s_*5.9); b.obox('hijauj',q[0],q[1],2.2,1.1,z,z+.35,JSd); b.obox('batub',q[0],q[1],1.6,.9,z+.35,z+.55,JSd)
            for e in np.arange(-5,5.1,1.25):      # cerucuk kayu penahan batang hanyut
                for v in (9.3,10.6): c=J(u+e,s_*v); h=R.uniform(.2,1.1); b.cyl('tongkang',c[0]+R.uniform(-.1,.1),c[1],.16,.14,AIR-2,1.1+h,9)
            for z_ in (-.9,.1,1.0): [balok(b,'tongkang',(*J(u-5.3,s_*v)[:2],z_),(*J(u+5.3,s_*v)[:2],z_+.05),.14,.2) for v in (9.1,10.8)]
            for e in (-5,-2.5,0,2.5,5): [balok(b,'tongkang',(*J(u+e,s_*9.0)[:2],z_),(*J(u+e,s_*10.9)[:2],z_),.12,.18) for z_ in (-.6,.8)]
for u in (58,82,106,131,158.7): pilar(u)
pilar(U0,True,True); pilar(U1,True,True); [pilar(u) for u in (322.7,346,368)]
for lo_,hi_,ar in ((0,57,1),(JL_-47,JL_,-1)):      # kaki tanjakan: dinding tertutup lalu tiang baji beton
    for u in np.arange(lo_,hi_,2.):
        z=float(zj(u+1))-.45
        if z<1.1: [balok(b,'betonw',(*J(u,s_*5.0)[:2],z/2-.1),(*J(u+2,s_*5.0)[:2],z/2-.1),.3,max(.1,z+.3)) for s_ in (-1,1)]
        elif int(u/2)%2==0:
            for s_ in (-1,1): a,c=J(u+1,s_*5.1),J(u+1,s_*3.2); V=[(a[0],a[1],z),(c[0],c[1],z),(c[0],c[1],0),(J(u+1,s_*4.0)[0],J(u+1,s_*4.0)[1],0),(a[0],a[1],z-.45)]; o=np.array([*JD,0])*.22; A_=[tuple(np.array(v)-o) for v in V]; B_=[tuple(np.array(v)+o) for v in V]; b.add('betonw',A_+B_,[(0,1,2,3,4),(9,8,7,6,5)]+[(i,5+i,5+(i+1)%5,(i+1)%5) for i in range(5)])
b.build('jembatan_lantai',True,('galv','merahp'))
# ---------- lengkung utama ----------
b=Batch(); VB=5.95; NP=12
def zb(t): return 13.0*4*t*(1-t)
def dt(t): return 1.15+3.05*math.sin(math.pi*min(1,max(0,t)))**.75
def A1(t,s_,atas=False): t_=min(1,max(0,t)); u=U0+(U1-U0)*t_; n=np.array([-(13*4*(1-2*t_))/(U1-U0),1.]); n/=np.linalg.norm(n); o=dt(t_) if atas else 0; p=J(u+n[0]*o,s_*VB); return np.array((p[0],p[1],float(zj(U0+(U1-U0)*t_))-.55+zb(t_)+n[1]*o))
T48=np.linspace(0,1,49); VJ=(JN[0],JN[1],0)
def batang(p,q,w,h,m='hijauj'): balok(b,m,p,q,h,w,VJ)      # w = tebal arah melintang, h = tinggi di bidang rangka
def kait(p,q,w=.28,h=.30):      # profil I: dua sayap + badan
    p,q=np.array(p),np.array(q); d=(q-p)/np.linalg.norm(q-p); n=np.cross(d,VJ); n/=np.linalg.norm(n); batang(p,q,w*.25,h*.9); [batang(p+n*e*h/2,q+n*e*h/2,w,.035) for e in (-1,1)]
def simpul(p,s_,r=.62):      # pelat buhul segi delapan berbaut
    for sd in (-1,1):
        c=np.array(p)+np.array(VJ)*sd*.245; d3=np.array((*JD,0)); V=[tuple(c+d3*r*1.15*math.cos(a)+np.array((0,0,1))*r*.8*math.sin(a)) for a in np.arange(.39,6.3,.785)]; b.add('hijauj',V,[tuple(range(8)) if sd*1<0 else tuple(range(8))[::-1]])
        for a in np.arange(0,6.28,.63): q=c+d3*r*.85*math.cos(a)+np.array((0,0,1))*r*.58*math.sin(a); balok(b,'hijaumt',q,q+np.array(VJ)*sd*.03,.05,.05)
for s_ in (-1,1):
    for at,w,h in ((False,.46,.62),(True,.46,.50)): [batang(A1(t,s_,at),A1(t2,s_,at),w,h) for t,t2 in zip(T48[:-1],T48[1:])]; [ [balok(b,'hijauj',A1(t,s_,at)+np.array(VJ)*e*.24,A1(t2,s_,at)+np.array(VJ)*e*.24,h+.14,.03,VJ) for e in (-1,1)] for t,t2 in zip(T48[:-1:1],T48[1:]) ] if 0 else None
    for k in range(1,NP):
        t=k/NP; kait(A1(t,s_),A1(t,s_,True)); simpul(A1(t,s_),s_); 
    for k in range(NP):
        m_=(k+.5)/NP; 
        if 0<k<NP-1: kait(A1(k/NP,s_),A1(m_,s_,True)); kait(A1(m_,s_,True),A1((k+1)/NP,s_)); simpul(A1(m_,s_,True),s_,.5)
    for t in (0,1): p=A1(t,s_); q=A1(.04 if t==0 else .96,s_,True); balok(b,'hijauj',p+np.array((0,0,-.55)),(p+q)/2+np.array((0,0,.25)),1.25,.95,VJ)
    for k in range(1,NP):      # kabel penggantung + jangkar di gelagar
        p=A1(k/NP,s_); u=U0+(U1-U0)*k/NP; q=np.array(J(u,s_*VB,-.35)); cap(b,'putihj',tuple(q),tuple(p),.052,.052,9); cap(b,'galv',tuple(q),tuple(q+np.array((0,0,1.0))),.075,.075,9); b.obox('hijauj',q[0],q[1],.6,.5,q[2]-.75,q[2]+.12,JSd); balok(b,'hijauj',J(u,s_*4.5,-.9),J(u,s_*6.2,-.9),.3,.55)
    for k in range(2,73):      # untaian lampu hias: kawat halus + butir
        t=k/74; p=A1(t,s_); u=U0+(U1-U0)*t; q=np.array(J(u,s_*(VB+.12),.3)); cap(b,'galv',tuple(q),tuple(p),.007,.007,4); [b.cyl('manik',p[0],p[1],.028,.028,z,z+.06,5) for z in np.arange(q[2]+.4,p[2]-.3,.52)]
    for p,q in zip(np.arange(U0-44,U1+42,2.)[:-1],np.arange(U0-44,U1+42,2.)[1:]): balok(b,'hijauj',J(p,s_*VB,-.62),J(q,s_*VB,-.62),.34,.62); balok(b,'putihj',J(p,s_*(VB+.18),-.22),J(q,s_*(VB+.18),-.22),.03,.17)
for at,lst in ((True,[k/NP/2 for k in range(3,2*NP-2,2)]),(False,[k/NP for k in range(2,NP-1)])):      # ikatan angin: batang silang & X
    for i,t in enumerate(lst):
        p,q=A1(t,-1,at),A1(t,1,at); balok(b,'hijauj',p,q,.26,.30)
        if i+1<len(lst): p2,q2=A1(lst[i+1],-1,at),A1(lst[i+1],1,at); balok(b,'hijauj',p,q2,.16,.18); balok(b,'hijauj',q,p2,.16,.18); c=(p+q2)/2; b.obox('hijauj',c[0],c[1],.8,.8,c[2]-.02,c[2]+.12,JSd)
for t,sg in ((1/NP,1),(1-1/NP,-1)):      # portal masuk + rambu tinggi 5 m
    p,q=A1(t,-1),A1(t,1); balok(b,'hijauj',p,q,.34,.55); p,q=A1(t+sg*.5/NP,-1,True),A1(t+sg*.5/NP,1,True); balok(b,'hijauj',p,q,.34,.5)
    c=(A1(t,-1)+A1(t,1))/2; d3=np.array((*JD,0))*-sg; n3=np.array(VJ); c=c+d3*.22; V=[tuple(c+n3*.48*x+np.array((0,0,.48))*z) for x,z in ((0,-1),(sg,0),(0,1),(-sg,0))]; b.add('hitamk',[tuple(np.array(v)*1) for v in V],[(0,1,2,3)]); V=[tuple(c+d3*.012+n3*.43*x+np.array((0,0,.43))*z) for x,z in ((0,-1),(sg,0),(0,1),(-sg,0))]; b.add('kuningr',V,[(0,1,2,3)])
t=.5; c=(A1(t,-1,True)+A1(t,1,True))/2; cap(b,'galv',tuple(c),tuple(c+np.array((0,0,4.2))),.03,.012,6)      # penangkal petir
# ---------- lengkung samping ----------
for a_,c_ in ((U0-42,U0),(U1,U1+42)):
    W_=lambda t,s_,z=None: np.array(J(a_+(c_-a_)*t,s_*VB,(-.45+6.3*4*t*(1-t)) if z is None else z)); n=7
    for s_ in (-1,1):
        q=np.linspace(0,1,29); [batang(W_(t,s_),W_(t2,s_),.50,.66) for t,t2 in zip(q[:-1],q[1:])]
        for k in range(1,n):
            kait(W_(k/n,s_,-.45),W_(k/n,s_),.30,.42); simpul(W_(k/n,s_)-np.array((0,0,.2)),s_,.66); simpul(W_(k/n,s_,-.35),s_,.5)
            if k<n-1: (kait(W_(k/n,s_),W_((k+1)/n,s_,-.45),.28,.38) if k<n/2-.6 else kait(W_(k/n,s_,-.45),W_((k+1)/n,s_),.28,.38))
# ---------- pagar kawat di atas lengkung ----------
for s_ in (-1,1):
    X=np.arange(U0-41,U1+41,2.)
    for p,q in zip(X[:-1],X[1:]):
        balok(b,'galv',J(p,s_*5.43,.2),J(p,s_*5.43,1.95),.07,.09); balok(b,'galv',J(p,s_*5.43,1.93),J(p,s_*5.10,2.30),.06,.07); [cap(b,'galv',J(p,s_*v,z),J(q,s_*v,z),.026,.026,6) for v,z in ((5.43,.86),(5.43,1.93),(5.10,2.30))]
        b.add('jalak',[J(p,s_*5.43,.8),J(q,s_*5.43,.8),J(q,s_*5.43,1.95),J(p,s_*5.43,1.95)],[(0,1,2,3)],[[(p,0),(q,0),(q,1.15),(p,1.15)]]); b.add('jalak',[J(p,s_*5.43,1.95),J(q,s_*5.43,1.95),J(q,s_*5.10,2.30),J(p,s_*5.10,2.30)],[(0,1,2,3)],[[(p,0),(q,0),(q,.48),(p,.48)]])
for k,u in enumerate((30,62,94,126,152,330,362,394)): s_=1 if k%2 else -1; p=J(u,s_*5.32); b.obox('merahj',p[0],p[1],.5,.5,p[2]-.3,p[2]+.8,JSd); pju(b,p[0],p[1],math.atan2(-s_*JN[1],-s_*JN[0]),False,8.2,p[2]+.5)
b.build('jembatan_rangka',True,('galv','putihj','manik'))
# jalan samping di kaki tanjakan
b=Batch()
for s_ in (-1,1): A_=[tuple(tata.JA+JD*u+JN*s_*v) for u,v in ((-8,6.6),(118,6.6),(118,11.3),(-8,11.3))]; datar(b,'aspalj',A_,.06,JSd); P=[tuple(tata.JA+JD*u+JN*s_*11.5) for u in np.arange(-4,118,4)]; kanstin_bw(b,P,.06,hp=False)
b.build('jalan_kaki_jembatan')
# ---------- lalu lintas di atas jembatan ----------
JBT=[]
for s_,v in ((1,7.2),(-1,-6.9)):
    for k,u in enumerate(np.arange(-150 if s_>0 else 60,560,31.)):
        u=u+R.uniform(-8,8); JBT.append((put_car(0,0,-500),u,v,s_*-1.75,True)) if k%3!=1 else None
        e=bpy.data.objects.new('motor_jbt',None); COL.objects.link(e); L_=naik(*_jm[len(JBT)*3%7],('naik1','naik2')[k%2],0,0,0,0); [setattr(w_,'parent',e) for w_ in L_]; ganti_baju(L_[-1],k%6); JBT.append((e,u+14,v*1.0,s_*-2.6,False))
_hj=hidup
def hidup(t):
    _hj(t)
    for o,u,v,lt,mb in JBT:
        q=(u+v*t); u_=not -1<q<JL_+1; [setattr(w_,'hide_render',u_) for w_ in (o,*o.children)]
        if u_: continue
        p=J(q,lt,.012); q2=np.array(J(q+1.2,lt))-np.array(J(q-1.2,lt)); kem=math.atan2(q2[2],2.4); o.location=p; o.rotation_euler=(0,-kem if v>0 else kem,JSd+(math.pi if v<0 else 0))
        if mb:
            for w_ in next(w for q_,w,c_ in CARLIST if q_ is o): w_.rotation_euler[1]=abs(v)*t/.30
