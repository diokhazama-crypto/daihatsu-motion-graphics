# Kandilo Plaza (pusat belanja 3 lantai beratap merah), tugu bundaran, dan bangunan penanda di sekitar jembatan
PC=np.array((-286.,20.5)); PA=math.radians(-2.9); PX_,PY_=158.,41.; cA,sA=math.cos(PA),math.sin(PA)
def G(u,v): return (float(PC[0]+u*cA-v*sA),float(PC[1]+u*sA+v*cA))
def gk(m,u0,u1,v0,v1,z0,z1): c=G((u0+u1)/2,(v0+v1)/2); b.obox(m,*c,abs(u1-u0),abs(v1-v0),z0,z1,PA)
GT=(.36,.068,.045); b=Batch(); AK[0]=b; RP=random.Random(21)
def atap(m_,P,uvL,uvT,col=GT): b.add(m_,P,[(0,1,2,3)],[[(0,0),(uvL,0),(uvL,uvT),(0,uvT)]],col)
NPZ={x+286.+79.:n for x,n in ((-350.,'dewi'),(-347.3,'any'),(-344.8,'nilam'),(-340.6,'vny'),(-338.4,'meysha'),(-335.9,'amel'),(-312.,'man'),(-300.,'adry'),(-282.,'livia'),(-235.5,'aymona'))}; HZ=(4.3,8.1,11.9); X2,Y2=PX_/2,PY_/2
gk('kremp',-X2+2.6,X2-2.6,-Y2+2.6,Y2-2.6,0,3.3); gk('kremp',-X2,X2,-Y2,Y2,3.3,HZ[2]); gk('betonk',-X2-4,X2+4,-Y2-6,Y2+2,0,.14)
def muka_lt(f,L,dpn=True):      # satu sisi bangunan: salon & kios ber-rolling door krem/hijau, kisi bambu cokelat, jendela kaca hijau, tiga atap genteng merah
    n=round(L/5.3); w=L/n
    for k in range(n+1): u=min(L-.28,max(.28,k*w)); f.kotak('putih',u-.28,u+.28,0,.34,.6,HZ[2]-.15); f.kotak('putih',u-.22,u+.22,2.25,2.70,0,3.55); f.kotak('ubinkr',u-.25,u+.25,2.22,2.73,.6,1.05); balok(b,'kayutua',f.P(u,.3,2.75),f.P(u,2.3,3.35),.12,.16)
    f.kotak('ubinkr',0,L,0,2.95,0,.6); [f.kotak('ubinkr',0,L,2.95,2.95+.32*(2-e),.0,.2*(e+1)) for e in (0,1)]; f.kotak('kayutua',0,L,2.35,2.60,3.35,3.60)
    for k in range(n):
        u0,u1=k*w+.34,(k+1)*w-.34; um=(u0+u1)/2; t=(k*7+3)%11
        uk=(k+.5)*w; nx=[(NPZ[q],q) for q in NPZ if abs(q-uk)<w/2-.1] if dpn and L>100 else []; tm=('salon' if nx and any(a_ in('dewi','any','nilam','vny','meysha','amel','livia') for a_,_ in nx) else ('kain','sembako','kosmetik','elektronik','kain','motor')[(k*5+2)%6])
        for a_,c_ in ((u0,um-.07),(um+.07,u1)): ruang(f,a_,c_,2.64,2.55,tm,.62)
        f.kotak('putih',um-.07,um+.07,-2.5,.06,.6,2.66); f.kotak('kremp',k*w,(k+1)*w,-.25,0,2.64,3.35); [f.kotak('kremp',q_-.34 if s_ else q_,q_ if s_ else q_+.34,-2.6,0,.0,2.7) for q_,s_ in ((k*w,0),((k+1)*w,1))]
        for nm_,q in nx: nama(f,nm_,min(u1-1.05,max(u0+1.05,q)),2.1,3.24,.10)
        f.kotak('putih',u0,u1,0,.10,HZ[0]+.15,HZ[0]+.85); f.q('gelapm',u0,u1,HZ[0]+.85,HZ[1]-.55,.03); [f.kotak('kayutua',u0,u1,.05,.11,z,z+.08) for z in (HZ[0]+.85,(HZ[0]+HZ[1])/2+.1,HZ[1]-.63)]
        for q,x in enumerate(np.arange(u0,u1-.05,.155)): RP.random()<.975 and K(f,'kayup' if q%2 else 'kayutua',x,x+.085,.11,.16,HZ[0]+.85,HZ[1]-.55)
        z0,z1=HZ[1]+1.02,HZ[2]-.68; f.kotak('putih',u0,u1,0,.14,HZ[1]+.3,z0-.06); m_=4; wd=(u1-u0)/m_; zt=z0+(z1-z0)*.70
        for q in range(m_):
            a_,c_=u0+wd*q,u0+wd*(q+1); f.q('kacahj' if (k*3+q)%5 else 'kacag',a_,c_,z0,zt,.06); f.q('kacag' if (k+q)%4 else 'kacahj',a_,c_,zt,z1,.055)
            if (k*5+q)%9==0: b.add('kacahj',[f.P(a_,.5,z0),f.P(c_,.5,z0),f.P(c_,.08,zt),f.P(a_,.08,zt)],[(0,1,2,3)])
        [K(f,'putih',u0+wd*q-.035,u0+wd*q+.035,.04,.13,z0,z1) for q in range(m_+1)]; [K(f,'putih',u0,u1,.04,.13,z-.035,z+.035) for z in (z0,zt,z1)]
        if (k*3)%7==0: ac(f,u0+.6,HZ[1]+.32,.1)
        if k%4==1: cap(b,'putih',f.P(u0-.62,.42,.6),f.P(u0-.62,.42,HZ[2]-.3),.05,.05,7)
    for z,d in ((HZ[0]-.15,2.9),(HZ[1]-.1,1.7),(HZ[2],1.5)):
        h=.95 if d>2 else .72; a_,c_=f.P(-.0,d,z-h),f.P(L,d,z-h); e_,g_=f.P(L,0,z+.18),f.P(0,0,z+.18); atap('genteng',[a_,c_,e_,g_],L,math.hypot(d,h)); b.add('kayup',[tuple(np.array(p)-(0,0,.07)) for p in (g_,e_,c_,a_)],[(0,1,2,3)]); f.kotak('marunp',0,L,d-.05,d+.03,z-h-.16,z-h+.03); f.kotak('putih',0,L,0,.10,z+.16,z+.34)
        for u in np.arange(0,L+.1,w/2): u=min(L-.1,max(.1,u)); balok(b,'kayutua',f.P(u,.1,z-h-.45),f.P(u,d-.2,z-h-.05),.12,.14); balok(b,'kayutua',f.P(u,.0,z+.02),f.P(u,d-.08,z-h-.12),.07,.11)
        for u in np.arange(.2,L,.33): b.add('genteng',[f.P(u-.10,d+.035,z-h+.06),f.P(u+.10,d+.035,z-h+.06),f.P(u,d+.045,z-h-.045)],[(0,1,2)],None,GT)
    f.kotak('betonm',0,L,-.1,1.35,HZ[2]+.10,HZ[2]+.42); [cap(b,'galv',f.P(u,1.1,HZ[2]+.4),f.P(u,1.1,HZ[2]+1.1),.02,.02,5) for u in np.arange(2,L,5.3)]
MT['abuh']=mat('abuh',(.13,.17,.155),.4,coat=.3); MT['kacahj']=mat('kacahj',(.040,.125,.110),.07,spec=1,coat=1)
S_=((G(-X2,-Y2),PA,PX_),(G(X2,-Y2),PA+math.pi/2,PY_),(G(X2,Y2),PA+math.pi,PX_),(G(-X2,Y2),PA-math.pi/2,PY_))
for (p,a,L) in S_: muka_lt(Muka(b,*p,a),L)
ze,zr,X3,Y3=HZ[2]+.2,HZ[2]+5.6,X2+.6,Y2+.6; r_=X3-Y3      # atap limas panjang + dua atap naikan
E_=[(*G(u,v),ze) for u,v in ((-X3,-Y3),(X3,-Y3),(X3,Y3),(-X3,Y3))]+[(*G(-r_,0),zr),(*G(r_,0),zr)]; sl=math.hypot(Y3,zr-ze); b.add('genteng',E_,[(0,1,5,4),(2,3,4,5)],[[(0,0),(2*X3,0),(X3+r_,sl),(X3-r_,sl)]]*2,GT); b.add('genteng',E_,[(1,2,5),(3,0,4)],[[(0,0),(2*Y3,0),(Y3,sl)]]*2,GT)
for u0,u1 in ((-62,-6),(6,62)):
    z0=zr-1.5; A_=[(*G(u,v),z0) for u,v in ((u0,-5),(u1,-5),(u1,5),(u0,5))]; R_=[(*G(u0-1.2,0),zr+1.5),(*G(u1+1.2,0),zr+1.5)]; [gk('marunp',u0+.8,u1-.8,s_*3.1-.06,s_*3.1+.06,z0-1,z0+1.0) for s_ in (-1,1)]
    b.add('genteng',A_+R_,[(0,1,5,4),(2,3,4,5)],[[(0,0),(u1-u0,0),(u1-u0,5.9),(0,5.9)]]*2,tuple(v*.9 for v in GT)); b.add('kayup',A_+R_,[(1,2,5),(3,0,4)])
def limas(u,v,w,z,h,ov=1.0,puncak=True):      # atap piramida berundak khas menara
    for w_,z_,h_ in ((w/2+ov,z,h*.55),(w/2*.62,z+h*.50,h*.62)):
        P=[(*G(u+a*w_,v+c*w_),z_) for a,c in ((-1,-1),(1,-1),(1,1),(-1,1))]+[(*G(u,v),z_+h_*1.3)]; s_=math.hypot(w_,h_*1.3); b.add('genteng',P,[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],[[(0,0),(2*w_,0),(w_,s_)]]*4,GT); [cap(b,'marunp',P[i],P[4],.10,.07,6) for i in range(4)]
    t=(*G(u,v),z+h*1.3); [balok(b,'marunp',t,(*G(u+s_*.7,v),z+h*1.3+1.0),.12,.2) for s_ in (-1,1)]
def menara_p(u,v,w,d,atap_=True,nama=None,h=17.2):
    gk('kremp',u-w/2,u+w/2,v-d/2,v+d/2,0,h)
    for a,c in ((-1,-1),(1,-1),(1,1),(-1,1)): gk('marunp',u+a*w/2-.28,u+a*w/2+.28,v+c*d/2-.28,v+c*d/2+.28,0,h-.9) if atap_ else None
    gk('marunp',u-w/2-.2,u+w/2+.2,v-d/2-.2,v+d/2+.2,h-1.25,h-1.0); nk=max(3,round(w/1.0)); [gk('marunp',u-w/2+(k+.5)*w/nk-.16,u-w/2+(k+.5)*w/nk+.16,v-d/2-.12,v+d/2+.12,h,h+.95) for k in range(nk)]; nd=max(3,round(d/1.)); [gk('marunp',u-w/2-.12,u+w/2+.12,v-d/2+(k+.5)*d/nd-.16,v-d/2+(k+.5)*d/nd+.16,h,h+.95) for k in range(nd)]
    gk('kremp',u-w/2+.3,u+w/2-.3,v-d/2+.3,v+d/2-.3,h,h+.9); gk('marunp',u-w/2-.35,u+w/2+.35,v-d/2-.35,v+d/2+.35,h+.95,h+1.25); atap_ and limas(u,v,max(w,d),h+1.25,2.9)
    for fc,(a,L) in enumerate(((0,w),(math.pi/2,d),(math.pi,w),(-math.pi/2,d))):
        sg=[(-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2)][fc]; f=Muka(b,*G(u+sg[0],v+sg[1]),PA+a); nj=max(2,int(L/1.35)); [f.bingkai('marunp',[(x-.28,z0+.06),(x+.28,z0+.06),(x+.28,z0+1.34),(x-.28,z0+1.34)],[(x-.36,z0-.02),(x+.36,z0-.02),(x+.36,z0+1.42),(x-.36,z0+1.42)],0,.05) for z0 in (h-3.6,) for x in np.linspace(.9,L-.9,nj)] if not nama else None
        if nama is not None and fc in nama:
            f.kotak('marunp',0,L,0,.10,h-6.35,h-6.15); [f.bingkai('marunp',[(x-.30,h-9.2),(x+.30,h-9.2),(x+.30,h-7.2),(x-.30,h-7.2)],[(x-.40,h-9.3),(x+.40,h-9.3),(x+.40,h-7.1),(x-.40,h-7.1)],0,.06) for x in np.linspace(1.1,L-1.1,5)]
            e=.62; lk=tulis('K','merahb',f,e,h-3.35,1.45,.02,.16); tulis('ANDILO','abuh',f,e+lk+.06,h-3.05,.86,.02,.14,'r'); lk=tulis('P','merahb',f,e+1.05,h-4.75,1.25,.02,.16); tulis('laza','abuh',f,e+1.1+lk,h-4.62,.80,.02,.14); tulis('Tanah Grogot','hijaumt',f,e+.55,h-5.65,.42,.02,.10,'r'); [cap(b,'galv',f.P(u,0,h-1.1),f.P(u,1.1,h-.9),.02,.02,5) or K(f,'hitamk',u-.16,u+.16,1.0,1.22,h-1.05,h-.82) for u in (1.6,L-1.6)]
        for z in (4.9,8.3,11.6):      # garis panel & jendela kisi kecil
            if z<h-4.4: f.kotak('putih',.3,L-.3,0,.03,z,z+.05)
            if z<h-5 and fc%2: K(f,'hitamk',L*.5-.42,L*.5+.42,0,.03,z+.7,z+1.8); [K(f,'putih',L*.5-.42,L*.5+.42,.02,.10,z+.7+q*.18,z+.75+q*.18) for q in range(7)]
        if not atap_ and fc==0: jendela(f,L*.5,8.8,2.6,1.4,5,0); K(f,'catv',.5,.62,0,.12,.2,h-1,(.72,.70,.64)); [ac(f,L*.5+q,6.3) for q in (-1.2,.1)]
        if atap_ and nama is None: K(f,'hitamk',L/2-.16,L/2+.16,.9,1.15,h-1.3,h-1.05)
def pelana(u,v,arah,w=10.5,dp=7.5):      # serambi masuk beratap pelana bertumpuk
    ca,sa=math.cos(arah),math.sin(arah); g=lambda x,y:G(u+x*ca-y*sa,v+x*sa+y*ca)      # y = keluar dari gedung (negatif)
    for x in (-w/2+.9,w/2-.9): [b.obox('putih',*g(x,y),.55,.55,0,4.2,PA+arah) for y in (-dp+.9,-1)]
    for k in range(4): b.obox('ubinkr',*g(0,-dp+.2-.32*(3-k)),w-3,.34,0,.15*(k+1),PA+arah)
    b.obox('ubinkr',*g(0,-dp/2+.3),w-1.5,dp-.6,0,.6,PA+arah); col=GT; f=Muka(b,*g(-w/2+1.4,-.35),PA+arah); lb=w-2.8; lipat(f,0,lb*.24,.62,3.2,0); lipat(f,lb*.25,lb*.75,.62,3.2,0); lipat(f,lb*.76,lb,.62,3.2,0); f.kotak('putih',-.2,lb+.2,0,.15,3.2,3.9)
    for s_ in (-1,1): b.obox('ubinkr',*g(s_*(w/2-.9),-dp+.9),.68,.68,.0,1.1,PA+arah); [balok(b,'putih',(*g(s_*(w/2-.9),y),3.1),(*g(s_*(w/2+.5),y-.5),3.95),.10,.16) for y in (-dp+.9,-1)]; balok(b,'putih',(*g(s_*(w/2-.9),-dp+.9),3.75),(*g(s_*(w/2-.9),-.3),3.75),.28,.36)
    balok(b,'putih',(*g(-w/2+.9,-dp+.9),3.75),(*g(w/2-.9,-dp+.9),3.75),.28,.36)
    o,i=w/2+1.3,w/2-1.2; A_=[(*g(x,y),z) for x,y,z in ((-o,-dp-1.2,3.9),(o,-dp-1.2,3.9),(o,.2,3.9),(-o,.2,3.9),(-i,-dp+1.2,5.3),(i,-dp+1.2,5.3),(i,.2,5.3),(-i,.2,5.3))]; b.add('genteng',A_,[(0,1,5,4),(1,2,6,5),(3,0,4,7)],[[(0,0),(2*o,0),(2*o-2,2.6),(2,2.6)]]*3,col); b.add('kayup',A_,[(3,2,1,0)])
    for w_,z0,z1,y0 in ((i+.8,5.1,8.9,-dp+.5),(i*.55,7.4,10.1,-dp-.1)):
        R0,R1=(*g(0,y0-.5),z1+.2),(*g(0,.2),z1); L_,K_2=[(*g(s_*w_,y0),z0) for s_ in (-1,1)],[(*g(s_*w_,.2),z0) for s_ in (-1,1)]; sl=math.hypot(w_,z1-z0); b.add('genteng',[L_[0],K_2[0],R1,R0],[(0,3,2,1)],[[(0,0),(0,sl),(dp,sl),(dp,0)]],col); b.add('genteng',[L_[1],K_2[1],R1,R0],[(0,1,2,3)],[[(0,0),(dp,0),(dp,sl),(0,sl)]],col); P=[(*g(x,y0+.8),z) for x,z in ((-w_*.86,z0+.1),(w_*.86,z0+.1),(0,z1-.35))]; b.add('kayup',P,[(0,1,2)],[[(0,0),(6,0),(3,4)]]); [balok(b,'kayutua',L_[k],R0,.10,.34) for k in (0,1)]; [balok(b,'kayutua',(*L_[k][:2],L_[k][2]-.34),(*R0[:2],R0[2]-.40),.08,.16) for k in (0,1)]
        wh=lambda x:z0+.1+(z1-z0-.45)*(1-abs(x)/(w_*.86)); [balok(b,'kayutua',(*g(x,y0+.76),z0+.1),(*g(x,y0+.76),max(z0+.14,min(wh(x),z0+(z1-z0)*.52))),.035,.03) for x in np.arange(-w_*.8,w_*.81,.21)]
        for z in np.arange(z0+(z1-z0)*.53,z1-.55,.115): x=(w_*.86)*(1-(z-z0-.1)/(z1-z0-.45)); x>.08 and balok(b,'kayutua',(*g(-x,y0+.72),z),(*g(x,y0+.72),z),.10,.045)
        balok(b,'genteng',R0,R1,.30,.16); [balok(b,'marunp',(*g(s_*.0,y0-.45),z1+.1),(*g(s_*.75,y0-.45),z1+1.0),.07,.16) for s_ in (-1,1)]
for u in (-69,1,70): menara_p(u,-Y2+.3,6.6,8.0,False)
_f=Muka(b,*G(1-3.3,-Y2+.3-4.),PA); nama(_f,'pegadaian',3.3,4.4,8.0,.14)
for u in (-35.5,36.5): menara_p(u,-Y2+1.2,7.2,7.0,True); pelana(u,-Y2-2.2,0)
for u in (-35.5,36.5): menara_p(u,Y2-1.,5.6,5.0,False)
menara_p(-X2+.6,8.,7.0,8.,True,(3,)); pelana(-X2-2.8,2.5,-math.pi/2,9.5,6.5); menara_p(X2-.6,4.,7.0,8.,True,(1,)); pelana(X2+2.8,-2.,math.pi/2,9.5,6.5)
# taman tepi, trotoar, parkir
Pk=[(-372,49),(-376,20),(-376,8),(-370,0),(-358,-5),(-300,-9),(-205,-14)]; kanstin_bw(b,tata.halus(Pk,2),.05); datar(b,'pavingb',[G(-90,-Y2-8.6),G(84,-Y2-8.),G(84,-Y2),G(-90,-Y2)],.15,PA)
def bak(u0,u1,v,lb=1.9,h=.95,pilar=False):      # bak tembok putih ujung membulat, kaki hitam, semak rapat
    r=lb/2; P=[(u0+r+r*math.cos(t),v+r*math.sin(t)) for t in np.linspace(math.pi/2,math.pi*1.5,10)]+[(u1-r+r*math.cos(t),v+r*math.sin(t)) for t in np.linspace(-math.pi/2,math.pi/2,10)]; W_=[G(*p) for p in P]; c_=((u0+u1)/2,v); I_=[G(c_[0]+(p[0]-c_[0])*(1-.16/max(.6,(u1-u0)/2)),v+(p[1]-v)*(1-.15/r)) for p in P]
    tepi_p(b,'batub',W_,.1,.32); tepi_p(b,'putih',W_,.32,h); n=len(P); b.add('putih',[(*p,h) for p in W_]+[(*p,h) for p in I_],[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]); datar(b,'tanaht',I_,h-.08)
    for u in np.arange(u0+.7,u1-.5,.72): [inst(SEMAK_K,(*G(u+RP.uniform(-.1,.1),v+e),h-.12),RP.random()*6,(.62,.85,RP.uniform(.55,.95))) for e in (-.38,.38)]
    if pilar: [(gk('putih',u-.2,u+.2,v-r-.04,v-r+.36,.1,h+.65),gk('putih',u-.28,u+.28,v-r-.12,v-r+.44,h+.65,h+.77)) for u in np.arange(u0+1.4,u1-.8,3.2)]
VB=-Y2-5.2
for u_ in np.arange(-66,68,2.3): (-54<u_<-27 or 18<u_<45) or gk('putih',u_,u_+1.1,VB-.2,VB+.05,.14,.32)      # ganjal parkir
for u0,u1 in ((-78,-72.6),(-53,-43.2),(19,29),(43.6,49)): bak(u0,u1,VB,1.7,.9,u0<-50)
for v0 in np.arange(-Y2-1,Y2-3,6.5):      # sisi barat menghadap bundaran
    if not -4.5<v0+2.6<10.5: [bubut(b,'putih',*G(-X2-5.4,v0+e),[(.1,.1),(.5,.12),(.62,.62),(.66,.66),(.55,.62)],14) or inst(SEMAK_K,(*G(-X2-5.4,v0+e),.5),RP.random()*6,(.7,1.2,1.1)) for e in (.6,3.4)]
for s_ in (-1,1): menara_besi(b,*G(36.5+s_*7.4,-Y2-4.6),11.,1.35,PA); menara_besi(b,*G(-35.5+s_*7.4,-Y2-4.6),11.,1.35,PA)
for c,t in jejer(Pk,5.2):      # pot persegi hitam berbonsai di trotoar, tiap 5 m
    n_=np.array((-t[1],t[0])); p=c+n_*(1.3 if (np.array(PC)-c)@n_>0 else -1.3); b.obox('batub',*p,.85,.42,.1,.52,math.atan2(t[1],t[0])); K(Muka(b,*p),'putih',-.16,.16,.21,.22,.25,.4); inst(SEMAK_K,(*p,.46),RP.random()*6,(.6,.95,RP.uniform(.6,1.0)))
# baliho di sudut barat daya
B0=np.array((-366.5,-2.5)); ba=math.atan2(-.42,.91); cap(b,'putihj',(*B0,0),(*B0,5.),.24,.24,16); f=Muka(b,*(B0-np.array((math.cos(ba),math.sin(ba)))*2.7),ba); K(f,'hitamk',0,5.4,-.35,.20,4.9,13.0); f.q('balihom',.08,5.32,4.98,12.92,.21,[(0,0),(1,0),(1,1),(0,1)]); [cap(b,'galv',f.P(u,.2,13.0),f.P(u,1.3,13.3),.03,.03,6) or K(f,'hitamk',u-.2,u+.2,1.15,1.45,13.15,13.35) for u in (1.2,2.7,4.2)]; [cap(b,'galv',f.P(u,-.36,z),f.P(u+1.3,-.36,z+1.95),.03,.03,5) for u in (.1,1.4,2.7,4.0) for z in (5,6.95,8.9,10.85)]
def lampu_lalin(x,y,a):      # tiang melengkung + lampu lalu lintas
    E=[(x,y,0),(x,y,4.6)]+[(x+math.cos(a)*3.2*math.sin(t),y+math.sin(a)*3.2*math.sin(t),4.6+1.2*(1-math.cos(t))) for t in np.linspace(.2,1.45,7)]; [cap(b,'kuningr' if k==0 else 'galv',p,q,.085,.075,9) for k,(p,q) in enumerate(zip(E[:-1],E[1:]))]
    for p,z in ((E[-1],E[-1][2]-1.05),((x+.22*math.cos(a+1.57),y+.22*math.sin(a+1.57),0),2.5)): b.obox('hitamk',p[0],p[1],.34,.26,z,z+1.02,a+1.57); g_=Muka(b,p[0],p[1],a+math.pi/2); [g_.poli(m,[(.11*math.cos(q*.524),z+e+.11*math.sin(q*.524)) for q in range(12)],.14) for m,e in (('merahb',.85),('kuningr',.52),('hijaum',.19))]
lampu_lalin(-378.5,10,math.pi); lampu_lalin(-366,-9.5,-math.pi/2); lampu_lalin(-393.5,-44,math.pi/2); lampu_lalin(-431,-12,0)
[pju(b,*G(u,-Y2-7.3),PA-math.pi/2,False,8.5,.1) for u in (-60,-18,24,62)]
for u0 in (-62,-26,8,46):      # rel parkir besi
    for z in (.45,.85): cap(b,'karatb',(*G(u0,-Y2-6.9),z),(*G(u0+9,-Y2-6.9),z),.025,.025,6)
    [cap(b,'karatb',(*G(u0+q,-Y2-6.9),.1),(*G(u0+q,-Y2-6.9),.87),.025,.025,6) for q in np.arange(0,9.1,1.8)]
for n,u,a in (('tamu1',-31,.3),('jual1',-10.5,1.2),('tamu3',33,-.4),('ngopi2',34,2.6)): orang(n,*G(u,-Y2-5.4 if abs(u+10)<3 else -Y2-4),.62 if abs(u+10)>3 else .15,a,'bicara')
for k,u in enumerate(np.arange(-60,76,1.25)): R.random()<.55 and abs(u+35)>8 and abs(u-36)>8 and motor(JM[k*3%7][0],*G(u,-Y2-7.9),.15,PA+math.pi/2+R.uniform(-.15,.15),JM[k*3%7][1])
for u in (-64,-58,-51,-44,-22,8,15,48,55,66): put_car(*G(u,-Y2-10.2),PA+(0 if u%2 else math.pi),.05)
b.build('kandilo_plaza')
# ---------- tugu bundaran ----------
b=Batch(); x,y=-401.5,-15.; AK[0]=b; E=lambda r,n=64:[(x+r*math.cos(k*2*math.pi/n),y+r*math.sin(k*2*math.pi/n)) for k in range(n)]
kanstin_bw(b,E(6.2)+[E(6.2)[0]],.06,.34,.5,.95); datar(b,'betonk',E(6.1),.30); MT['kolamt']=MT['kolamb']
bubut(b,'putih',x,y,[(5.25,.28),(5.2,.95),(5.34,1.0),(5.34,1.16),(4.95,1.18),(4.95,.40)],64,(30,0,1)); bubut(b,'kolamb',x,y,[(4.95,1.14),(4.95,.40),(0,.40)],64,(24,0,4)); datar(b,'airk',E(4.94),.82)
for k in range(32):      # pagar besi gelap
    a=k*math.pi/16; p,q=[(x+5.14*math.cos(a+e),y+5.14*math.sin(a+e)) for e in (0,math.pi/16)]; b.obox('hitamk',*p,.07,.07,1.14,1.92,a); [cap(b,'hitamk',(*p,z),(*q,z),.022,.022,6) for z in (1.28,1.78)]; [cap(b,'hitamk',(p[0]+(q[0]-p[0])*j/5,p[1]+(q[1]-p[1])*j/5,1.28),(p[0]+(q[0]-p[0])*j/5,p[1]+(q[1]-p[1])*j/5,1.78),.011,.011,4) for j in range(1,5)]
al=.35; ca,sa=math.cos(al),math.sin(al); TG=lambda u,v:(x+u*ca-v*sa,y+u*sa+v*ca)
b.obox('putih',x,y,3.7,3.7,.4,2.5,al); b.obox('batub',x,y,3.8,3.8,.4,.95,al)
for p in (-1,1):
    for q in (-1,1):
        c_=TG(p*1.72,q*1.72); b.obox('marunp',*c_,.62,.62,.4,2.48,al)
        for k in range(4): a=al+k*math.pi/2; f=Muka(b,c_[0]-.31*math.cos(a)+.31*math.sin(a),c_[1]-.31*math.sin(a)-.31*math.cos(a),a); f.q('ukirm',0,.62,.95,2.48,.006,[(0,0),(1,0),(1,1),(0,1)])
b.obox('betonm',x,y,4.75,4.75,2.48,2.62,al); b.obox('betonm',x,y,4.95,4.95,2.62,2.80,al); b.obox('batub',x,y,2.7,2.7,2.80,4.95,al); b.obox('betonm',x,y,3.1,3.1,4.95,5.12,al); b.obox('batub',x,y,2.95,2.95,5.12,5.22,al)
for k in range(4):
    a=al+k*math.pi/2; f=Muka(b,x-1.35*math.cos(a)+1.35*math.sin(a),y-1.35*math.sin(a)-1.35*math.cos(a),a); f.kotak('putih',.28,2.42,0,.05,2.98,4.80); f.bingkai('betonm',[(.28,2.98),(2.42,2.98),(2.42,4.80),(.28,4.80)],[(.18,2.88),(2.52,2.88),(2.52,4.90),(.18,4.90)],0,.09)
    if k%2==0: f.q('perisaim',.60,2.10,2.99,4.79,.056,[(0,0),(1,0),(1,1),(0,1)])
    else: f.kotak('emasu',.55,2.15,.05,.10,3.15,4.62); [f.kotak('cokelatt',.75+e,1.95-e,.10,.115,z,z+.045) for z,e in zip(np.arange(3.35,4.45,.14),(.3,.1,0,.05,0,.12,.02,.2,.1))]; [cap(b,'emas',f.P(u,.08,z),f.P(u,.14,z),.035,.03,8) for u in (.65,2.05) for z in (3.25,4.52)]
    K(f,'hitamk',1.15,1.55,.9,1.15,2.82,3.0); K(f,'lampup',1.2,1.5,.88,.90,2.85,2.98)
ZT0,ZT1=5.22,13.4
for s_ in (-1,1): c_=TG(s_*1.18,0); b.obox('cokelatt',*c_,.26,1.45,ZT0,ZT1,al); b.obox('cokelatt',*TG(s_*1.18,0),.34,1.15,ZT0,ZT1+.02,al)
[balok(b,'cokelatt',(*TG(u,v),ZT0),(*TG(u,v),ZT1+.3),.11,.11) for u,v in ((0,-.62),(0,.62),(-.45,0),(.45,0))]
for z in np.arange(ZT0+.55,ZT1,.62):      # cincin-cincin pipih bertumpuk
    for r0,r1,z0,z1 in ((.78,1.04,z,z+.13),): bubut(b,'cokelatt',x,y,[(r0,z0),(r1,z0),(r1,z1),(r0,z1),(r0,z0)],30); [balok(b,'cokelatt',(*TG(r0*math.cos(q),r0*math.sin(q)),z+.06),(x,y,z+.06),.05,.05) for q in (.785,2.356)]
bubut(b,'cokelatt',x,y,[(.95,ZT1-.1),(1.1,ZT1),(1.1,ZT1+.16),(.5,ZT1+.3)],30); cap(b,'karatb',(x,y,ZT1),(x,y,ZT1+4.3),.07,.015,8)
for k in range(8):      # mahkota sulur besi
    a=al+k*math.pi/4
    for z0,L_,r in ((ZT1+.25,2.0,.95),(ZT1+1.3,1.6,.62),(ZT1+2.3,1.15,.36)):
        V=[(r*(math.sin(t*2.5)*.95),z0+L_*t) for t in np.linspace(0,1,9)]; V+=[(V[-1][0]+.20*(1-q*.1)*math.sin(q*.85)*1.,V[-1][1]+.20*(1-math.cos(q*.85))*(1-q*.1)) for q in range(1,7)]; W_=[(x+u*math.cos(a),y+u*math.sin(a),z) for u,z in V]; [cap(b,'karatb',p,q,.032,.028,5) for p,q in zip(W_[:-1],W_[1:])]
b.obox('karatb',x,y,.16,.16,ZT1+4.15,ZT1+4.45,al); b.build('tugu_bundaran',True,('hitamk','karatb'))
# ---------- taman bunga di sisi lain bundaran ----------
b=Batch(); x,y=-414.,50.; TM=[(-404,11),(-400,22),(-391,72),(-430,76),(-425,32),(-412.5,12.5)]; datar(b,'rumputl',TM,.12); kanstin_bw(b,TM+[TM[0]],.05); bubut(b,'pavingb',x,y,[(13,.15),(9.2,.16)],40,(40,0,4)); [bubut(b,m,x,y,[(r,.1),(r,h),(r-.5,h),(r-.5,.1)],48) for m,r,h in (('hijaumt',9.2,.75),('hijaumt',6.2,1.0),('hijaumt',3.9,1.25))]; datar(b,'airk',[(x+8.8*math.cos(k*.157),y+8.8*math.sin(k*.157)) for k in range(40)],.5)
for k in range(7): a=k*.9; cap(b,'hijaumt',(x+.9*math.cos(a),y+.9*math.sin(a),.4),(x+.35*math.cos(a),y+.35*math.sin(a),3.0),.18,.14,8)
for rw,(r0,r1,z,h,n) in enumerate(((.4,2.1,3.0,.75,7),(.35,1.7,3.3,1.0,7),(.3,1.2,3.6,1.2,6),(.2,.7,3.9,1.35,5))):      # kelopak mawar
    for k in range(n): a=(k+rw*.5)*2*math.pi/n; V=[(x+(r0+(r1-r0)*t)*math.cos(a+s_*.62*math.sin(math.pi*min(1,t*.8+.15))),y+(r0+(r1-r0)*t)*math.sin(a+s_*.62*math.sin(math.pi*min(1,t*.8+.15))),z+h*t**1.6) for t in np.linspace(0,1,6) for s_ in (-1,-.4,.4,1)]; b.add('merahb',V,[(i*4+j,i*4+j+1,(i+1)*4+j+1,(i+1)*4+j) for i in range(5) for j in range(3)])
b.build('taman_mawar',True,('merahb','hijaumt')); jajar([(-403,14),(-394,66)],5,True); jajar([(-421,14),(-429,70)],5,True)
# ---------- bangunan penanda: masjid kubah putih-emas, kios tepi seberang, lapangan futsal ----------
b=Batch(); AK[0]=b; x,y,a=-721.,-305.,.06; b.obox('kremp',x,y,24,30,0,7.2,a); b.obox('putih',x,y,25,31,7.2,7.8,a); b.obox('kremp',x,y,15,15,7.8,11.2,a); b.obox('putih',x,y,15.8,15.8,11.2,11.7,a); bubut(b,'kremp',x,y,[(6.3,11.7),(6.3,13.6)],40); bubut(b,'putih',x,y,[(6.3,13.6),(6.9,13.7),(6.9,14.1),(6.2,14.2)],40); zz=np.linspace(0,1.25,24); bubut(b,'kubahe',x,y,[(6.1*float(np.interp(q,[0,.2,.5,.8,1.,1.15,1.25],[.97,1.03,.97,.75,.45,.2,.03])),14.2+6.1*q) for q in zz],56,(1,0,1)); cap(b,'emas',(x,y,21.6),(x,y,24.6),.12,.03,8)
for k in range(4):
    c=(x+10.5*(1 if k in(1,2) else -1),y+13.5*(1 if k>1 else -1)); b.cyl('kremp',*c,1.25,1.1,0,13,8); bubut(b,'kubahe',*c,[(1.3*float(np.interp(q,[0,.3,.7,1.1,1.25],[.95,1.03,.8,.3,.03])),13+1.3*q) for q in np.linspace(0,1.25,10)],20,(1,0,1)); f=Muka(b,x+[-12,12,12,-12][k]*1.0,y+[-15,-15,15,15][k],a+k*math.pi/2); L=(24,30)[k%2]
    for q in range(int(L/3.6)): cu=(q+.5)*L/int(L/3.6); f.poli('kacag',lancip(cu,.85,4.2,1.3,6)+[(cu-.85,1.),(cu+.85,1.)],.05); f.bingkai('putih',lancip(cu,.85,4.2,1.3,6)+[(cu-.85,1.),(cu+.85,1.)],lancip(cu,1.1,4.2,1.65,6)+[(cu-1.1,.8),(cu+1.1,.8)],0,.12)
datar(b,'ubinkr',[(-738,-326),(-700,-326),(-700,-284),(-738,-284)],.12)
datar(b,'betonk',[(-541,-378),(-507,-356),(-474,-340),(-440,-316),(-378,-286),(-366,-312),(-430,-362),(-520,-452)],.10)
def kios(p,q,n,wr):
    p,q=np.array(p,float),np.array(q,float); t=(q-p)/np.linalg.norm(q-p); a=math.atan2(t[1],t[0]); w=np.linalg.norm(q-p)/n
    for k in range(n): c=p+t*w*(k+.5); b.obox(('tembok','lintas')[k%4==2],*c,w-.35,4.2,.1,2.9,a,(.55,.5,.45)); b.hip(*c,w-.3,4.6,2.9,1.1,a,wr,.35); f=Muka(b,*(c-t*(w/2-.17)+np.array((t[1],-t[0]))*2.1),a); wl_=w-.35; (f.q('gelapm',.3,wl_-.3,.9,2.3,.02),K(f,'kayup',.2,wl_-.2,0,.45,.82,.9),[K(f,'catv',.4+q*.3,.62+q*.3,.05,.25,.9,1.2,((.7,.1,.1),(.8,.6,.1),(.1,.4,.2))[q%3]) for q in range(int(wl_/.3)-3)]); papan(f,.25,wl_-.25,2.38,2.86,.05); kanopi(f,0,wl_,2.36,1.5,(.42,.43,.43),turun=.3); K(f,'catv',wl_-.02,wl_+.06,0,.1,0,2.9,(.7,.7,.68)); k%2 and bubut(b,'merahp' if k%4==1 else 'biru',*f.P(wl_*.5,1.9,0)[:2],[(.02,.0),(.28,.02),(.26,.44),(.0,.46)],10)
kios((-535,-385),(-500,-362),7,(.22,.045,.05)); kios((-488,-366),(-462,-352),5,(.22,.045,.05)); kios((-496,-356),(-466,-338),5,(.45,.46,.46)); kios((-511,-430),(-477,-398),8,(.22,.045,.05))
FS=[(-412,-345),(-425,-318),(-380,-297),(-367,-324)]; datar(b,'rumputl',FS,.16); 
for p,q in zip(FS,FS[1:]+FS[:1]): p,q=np.array(p,float),np.array(q,float); L=np.linalg.norm(q-p); n=round(L/4); [cap(b,'hijaumt',(*(p+(q-p)*k/n),.1),(*(p+(q-p)*k/n),7.),.05,.05,6) for k in range(n)]; [cap(b,'hijaumt',(*p,z),(*q,z),.035,.035,5) for z in (3.5,7.)]; b.add('jalah',[(*p,.1),(*q,.1),(*q,7),(*p,7)],[(0,1,2,3)],[[(0,0),(L,0),(L,6.9),(0,6.9)]]); cap(b,'putihj',(*(p+(q-p)*.03),.19),(*(q-(q-p)*.03),.19),.05,.05,4)
SG=tata.halus(tata.SUNGAI,8); hw=SG[:,2]/2; _t=np.gradient(SG[:,:2],axis=0); _t/=np.linalg.norm(_t,axis=1)[:,None]; _n=np.column_stack([_t[:,1],-_t[:,0]])      # tanggul seberang berumput & alang-alang
pita(b,'rumputl',SG[:,:2]+_n*(hw+16)[:,None],-15,24,.045)
for i in range(5200):
    k=R.randrange(len(SG)); e=R.uniform(2,40); p=SG[k,:2]+_n[k]*(hw[k]+e)+_t[k]*R.uniform(-4,4)
    any(tata.di(P,*p) for P in ([(-541,-378),(-507,-356),(-474,-340),(-440,-316),(-378,-286),(-366,-312),(-430,-362),(-520,-452)],)) or tata.jgaris([tata.JA,tata.JB],*p)<6 or inst(R.choice(ALANG+RUMPUT),(*p,0),R.random()*6,R.uniform(.9,1.9))
b.build('penanda',True,('kubahe','emas'))
