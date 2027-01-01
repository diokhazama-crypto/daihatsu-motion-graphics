# Kandilo Plaza (pusat belanja 3 lantai beratap merah), tugu bundaran, dan bangunan penanda di sekitar jembatan
PC=np.array((-286.,20.5)); PA=math.radians(-2.9); PX_,PY_=158.,41.; cA,sA=math.cos(PA),math.sin(PA)
def G(u,v): return (float(PC[0]+u*cA-v*sA),float(PC[1]+u*sA+v*cA))
def gk(m,u0,u1,v0,v1,z0,z1): c=G((u0+u1)/2,(v0+v1)/2); b.obox(m,*c,abs(u1-u0),abs(v1-v0),z0,z1,PA)
GT=(.335,.070,.045); b=Batch()
def atap(m_,P,uvL,uvT,col=GT): b.add(m_,P,[(0,1,2,3)],[[(0,0),(uvL,0),(uvL,uvT),(0,uvT)]],col)
HZ=(4.3,8.1,11.9); X2,Y2=PX_/2,PY_/2
gk('kremp',-X2,X2,-Y2,Y2,0,HZ[2]); gk('batub',-X2-4,X2+4,-Y2-6,Y2+2,0,.14)
def muka_lt(f,L):      # satu sisi bangunan: toko berpintu gulung, kisi kayu, jendela kaca, tiga atap tempel merah
    n=round(L/5.3); w=L/n
    for k in range(n+1): u=min(L-.28,max(.28,k*w)); f.kotak('putih',u-.28,u+.28,0,.34,0,HZ[2]-.15); f.kotak('kremp',u-.24,u+.24,2.3,2.78,.1,3.3)
    for k in range(n):
        u0,u1=k*w+.34,(k+1)*w-.34; m='hijaumt' if k%5==2 else 'ubinkr'; f.q(m,u0,u1,.15,2.9,.05); [f.kotak(m,u0,u1,.05,.085,z,z+.03) for z in np.arange(.25,2.9,.13)]; f.kotak('batub',u0,u1,.05,.2,2.9,3.15)
        f.q('gelapm',u0,u1,HZ[0]+.85,HZ[1]-.55,.03); [f.kotak('kayup',x,x+.10,.06,.14,HZ[0]+.85,HZ[1]-.55) for x in np.arange(u0,u1,.24)]
        f.kotak('alum',u0,u1,.03,.10,HZ[1]+.95,HZ[2]-.6); m_=max(2,round((u1-u0)/1.3)); [f.q('kacab' if (k*3+q)%4 else 'kacag',u0+(u1-u0)*q/m_+.05,u0+(u1-u0)*(q+1)/m_-.05,HZ[1]+1.02,HZ[2]-.68,.11) for q in range(m_)]
    for z,d in ((HZ[0]-.15,2.9),(HZ[1]-.1,1.7),(HZ[2],1.5)):
        h=.95 if d>2 else .72; a_,c_=f.P(-.0,d,z-h),f.P(L,d,z-h); e_,g_=f.P(L,0,z+.18),f.P(0,0,z+.18); atap('seng_r',[a_,c_,e_,g_],L,math.hypot(d,h)); b.add('kayup',[tuple(np.array(p)-(0,0,.07)) for p in (g_,e_,c_,a_)],[(0,1,2,3)]); f.kotak('marunp',0,L,d-.05,d+.03,z-h-.16,z-h+.03); [balok(b,'marunp',f.P(u,.1,z-h-.45),f.P(u,d-.2,z-h-.05),.12,.14) for u in np.arange(w,L-1,w)]
S_=((G(-X2,-Y2),PA,PX_),(G(X2,-Y2),PA+math.pi/2,PY_),(G(X2,Y2),PA+math.pi,PX_),(G(-X2,Y2),PA-math.pi/2,PY_))
for (p,a,L) in S_: muka_lt(Muka(b,*p,a),L)
ze,zr,X3,Y3=HZ[2]+.2,HZ[2]+5.6,X2+.6,Y2+.6; r_=X3-Y3      # atap limas panjang + dua atap naikan
E_=[(*G(u,v),ze) for u,v in ((-X3,-Y3),(X3,-Y3),(X3,Y3),(-X3,Y3))]+[(*G(-r_,0),zr),(*G(r_,0),zr)]; sl=math.hypot(Y3,zr-ze); b.add('seng_r',E_,[(0,1,5,4),(2,3,4,5)],[[(0,0),(2*X3,0),(X3+r_,sl),(X3-r_,sl)]]*2,GT); b.add('seng_r',E_,[(1,2,5),(3,0,4)],[[(0,0),(2*Y3,0),(Y3,sl)]]*2,GT)
for u0,u1 in ((-62,-6),(6,62)):
    z0=zr-1.5; A_=[(*G(u,v),z0) for u,v in ((u0,-5),(u1,-5),(u1,5),(u0,5))]; R_=[(*G(u0-1.2,0),zr+1.5),(*G(u1+1.2,0),zr+1.5)]; [gk('marunp',u0+.8,u1-.8,s_*3.1-.06,s_*3.1+.06,z0-1,z0+1.0) for s_ in (-1,1)]
    b.add('seng_r',A_+R_,[(0,1,5,4),(2,3,4,5)],[[(0,0),(u1-u0,0),(u1-u0,5.9),(0,5.9)]]*2,tuple(v*.9 for v in GT)); b.add('kayup',A_+R_,[(1,2,5),(3,0,4)])
def limas(u,v,w,z,h,ov=1.0,puncak=True):      # atap piramida berundak khas menara
    for w_,z_,h_ in ((w/2+ov,z,h*.55),(w/2*.62,z+h*.50,h*.62)):
        P=[(*G(u+a*w_,v+c*w_),z_) for a,c in ((-1,-1),(1,-1),(1,1),(-1,1))]+[(*G(u,v),z_+h_*1.3)]; s_=math.hypot(w_,h_*1.3); b.add('seng_r',P,[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],[[(0,0),(2*w_,0),(w_,s_)]]*4,GT); [cap(b,'marunp',P[i],P[4],.10,.07,6) for i in range(4)]
    t=(*G(u,v),z+h*1.3); [balok(b,'marunp',t,(*G(u+s_*.7,v),z+h*1.3+1.0),.12,.2) for s_ in (-1,1)]
def menara_p(u,v,w,d,atap_=True,nama=None,h=17.2):
    gk('kremp',u-w/2,u+w/2,v-d/2,v+d/2,0,h)
    for a,c in ((-1,-1),(1,-1),(1,1),(-1,1)): gk('marunp',u+a*w/2-.28,u+a*w/2+.28,v+c*d/2-.28,v+c*d/2+.28,0,h-.9) if atap_ else None
    gk('marunp',u-w/2-.2,u+w/2+.2,v-d/2-.2,v+d/2+.2,h-1.25,h-1.0); nk=max(3,round(w/1.0)); [gk('marunp',u-w/2+(k+.5)*w/nk-.16,u-w/2+(k+.5)*w/nk+.16,v-d/2-.12,v+d/2+.12,h,h+.95) for k in range(nk)]; nd=max(3,round(d/1.)); [gk('marunp',u-w/2-.12,u+w/2+.12,v-d/2+(k+.5)*d/nd-.16,v-d/2+(k+.5)*d/nd+.16,h,h+.95) for k in range(nd)]
    gk('kremp',u-w/2+.3,u+w/2-.3,v-d/2+.3,v+d/2-.3,h,h+.9); gk('marunp',u-w/2-.35,u+w/2+.35,v-d/2-.35,v+d/2+.35,h+.95,h+1.25); atap_ and limas(u,v,max(w,d),h+1.25,2.9)
    for fc,(a,L) in enumerate(((0,w),(math.pi/2,d),(math.pi,w),(-math.pi/2,d))):
        sg=[(-w/2,-d/2),(w/2,-d/2),(w/2,d/2),(-w/2,d/2)][fc]; f=Muka(b,*G(u+sg[0],v+sg[1]),PA+a); nj=max(2,int(L/1.35)); [f.bingkai('marunp',[(x-.28,z0+.06),(x+.28,z0+.06),(x+.28,z0+1.34),(x-.28,z0+1.34)],[(x-.36,z0-.02),(x+.36,z0-.02),(x+.36,z0+1.42),(x-.36,z0+1.42)],0,.05) for z0 in (h-3.6,) for x in np.linspace(.9,L-.9,nj)] if not nama else None
        if nama is not None and fc in nama: f.q('namap',L*.08,L*.92,h-6.0,h-1.9,.04,[(0,0),(1,0),(1,1),(0,1)])
def pelana(u,v,arah,w=10.5,dp=7.5):      # serambi masuk beratap pelana bertumpuk
    ca,sa=math.cos(arah),math.sin(arah); g=lambda x,y:G(u+x*ca-y*sa,v+x*sa+y*ca)      # y = keluar dari gedung (negatif)
    for x in (-w/2+.9,w/2-.9): [b.obox('putih',*g(x,y),.55,.55,0,4.2,PA+arah) for y in (-dp+.9,-1)]
    for k in range(4): b.obox('ubinkr',*g(0,-dp+.2-.32*(3-k)),w-3,.34,0,.15*(k+1),PA+arah)
    b.obox('ubinkr',*g(0,-dp/2+.3),w-1.5,dp-.6,0,.6,PA+arah); col=GT
    o,i=w/2+1.3,w/2-1.2; A_=[(*g(x,y),z) for x,y,z in ((-o,-dp-1.2,3.9),(o,-dp-1.2,3.9),(o,.2,3.9),(-o,.2,3.9),(-i,-dp+1.2,5.3),(i,-dp+1.2,5.3),(i,.2,5.3),(-i,.2,5.3))]; b.add('seng_r',A_,[(0,1,5,4),(1,2,6,5),(3,0,4,7)],[[(0,0),(2*o,0),(2*o-2,2.6),(2,2.6)]]*3,col); b.add('kayup',A_,[(3,2,1,0)])
    for w_,z0,z1,y0 in ((i+.8,5.1,8.9,-dp+.5),(i*.55,7.4,10.1,-dp-.1)): R0,R1=(*g(0,y0-.5),z1+.2),(*g(0,.2),z1); L_,K_2=[(*g(s_*w_,y0),z0) for s_ in (-1,1)],[(*g(s_*w_,.2),z0) for s_ in (-1,1)]; sl=math.hypot(w_,z1-z0); b.add('seng_r',[L_[0],K_2[0],R1,R0],[(0,3,2,1)],[[(0,0),(0,sl),(dp,sl),(dp,0)]],col); b.add('seng_r',[L_[1],K_2[1],R1,R0],[(0,1,2,3)],[[(0,0),(dp,0),(dp,sl),(0,sl)]],col); P=[(*g(x,y0+.8),z) for x,z in ((-w_*.86,z0+.1),(w_*.86,z0+.1),(0,z1-.35))]; b.add('kayup',P,[(0,1,2)],[[(0,0),(6,0),(3,4)]]); [balok(b,'marunp',L_[k],R0,.10,.32) for k in (0,1)]
for u in (-69,1,70): menara_p(u,-Y2+.3,6.6,8.0,False)
for u in (-35.5,36.5): menara_p(u,-Y2+1.2,7.2,7.0,True); pelana(u,-Y2-2.2,0)
for u in (-35.5,36.5): menara_p(u,Y2-1.,5.6,5.0,False)
menara_p(-X2+.6,8.,7.0,8.,True,(3,)); pelana(-X2-2.8,2.5,-math.pi/2,9.5,6.5); menara_p(X2-.6,4.,7.0,8.,True,(1,)); pelana(X2+2.8,-2.,math.pi/2,9.5,6.5)
# taman tepi, trotoar, parkir
Pk=[(-372,49),(-376,20),(-376,8),(-370,0),(-358,-5),(-300,-9),(-205,-14)]; kanstin_bw(b,tata.halus(Pk,2),.05); datar(b,'pavingb',[G(-90,-Y2-8.6),G(84,-Y2-8.),G(84,-Y2),G(-90,-Y2)],.15,PA)
for k,u in enumerate(np.arange(-74,74,6.6)): (abs(u+35)>8 and abs(u-36)>8) and (gk('kremp',u-2.3,u+2.3,-Y2-3.9,-Y2-3.0,.1,.75),[inst(SEMAK_K,(*G(u+e,-Y2-3.45),.6),PA,(1.15,1,.8)) for e in (-1.5,0,1.5)])
for k,u in enumerate(np.arange(-60,76,1.25)): R.random()<.55 and abs(u+35)>8 and abs(u-36)>8 and motor(JM[k*3%7][0],*G(u,-Y2-6.2),.15,PA+math.pi/2+R.uniform(-.15,.15),JM[k*3%7][1])
for u in (-64,-58,-51,-44,-22,8,15,48,55,66): put_car(*G(u,-Y2-10.2),PA+(0 if u%2 else math.pi),.05)
b.build('kandilo_plaza')
# ---------- tugu bundaran ----------
b=Batch(); x,y=-401.5,-15.; E=lambda r,n=48:[(x+r*math.cos(k*2*math.pi/n),y+r*math.sin(k*2*math.pi/n)) for k in range(n)]
kanstin_bw(b,E(5.9)+[E(5.9)[0]],.06,.26,.36,.66); bubut(b,'batuh',x,y,[(5.7,.06),(5.7,.34),(5.0,.36),(5.0,1.0),(4.72,1.02),(4.72,.30)],48,(30,0,1)); bubut(b,'kolamb',x,y,[(4.72,1.0),(4.72,.28),(0,.28)],48,(24,0,4)); datar(b,'airk',E(4.7),.72)
for k in range(24): a=k*math.pi/12; p,q=[(x+4.86*math.cos(a+e),y+4.86*math.sin(a+e)) for e in (0,math.pi/12)]; b.obox('galv',*p,.10,.10,1.0,1.72,a); [cap(b,'galv',(*p,z),(*q,z),.028,.028,6) for z in (1.15,1.65)]; [cap(b,'galv',(p[0]+(q[0]-p[0])*j/6,p[1]+(q[1]-p[1])*j/6,1.15),(p[0]+(q[0]-p[0])*j/6,p[1]+(q[1]-p[1])*j/6,1.65),.014,.014,4) for j in range(1,6)]
al=.35; b.obox('kremp',x,y,3.3,3.3,.3,2.2,al); [b.obox('marunp',x+2.3*math.cos(al+math.pi/4+k*math.pi/2),y+2.3*math.sin(al+math.pi/4+k*math.pi/2),.62,.62,.3,2.25,al) for k in range(4)]; b.obox('batub',x,y,4.3,4.3,2.2,2.42,al); b.obox('batub',x,y,2.5,2.5,2.42,4.4,al); b.obox('batub',x,y,2.9,2.9,4.4,4.62,al)
for k in range(4):
    a=al+k*math.pi/2; f=Muka(b,x-1.25*math.cos(a),y-1.25*math.sin(a),a); f.kotak('kremp',.22,2.28,1.2,1.29,2.6,4.25); 
    if k%2==0: f.kotak('emasu',.55,1.95,1.25,1.34,2.95,3.95)
    else: o=[(1.25,2.72),(1.82,3.1),(1.82,4.1),(.68,4.1),(.68,3.1)]; f.poli('lintas',o,1.31); f.bingkai('emas',[(1.25+(u-1.25)*.9,3.45+(z-3.45)*.9) for u,z in o],o,1.3,1.34)
for a,c in ((-1,-1),(1,-1),(1,1),(-1,1)): px,py=.62*a*math.cos(al)-.62*c*math.sin(al),.62*a*math.sin(al)+.62*c*math.cos(al); balok(b,'kayutua',(x+px,y+py,4.6),(x+px*.8,y+py*.8,11.4),.34,.34); cap(b,'kayutua',(x+px*.8,y+py*.8,11.4),(x+px*.5,y+py*.5,12.7),.13,.02,6)
for z in np.arange(5.1,11.3,.52): b.obox('kayutua',x,y,1.45-.045*(z-4.6),1.45-.045*(z-4.6),z,z+.12,al)
cap(b,'kayutua',(x,y,11.2),(x,y,14.0),.22,.03,8); b.build('tugu_bundaran',True,('galv',))
# ---------- taman bunga di sisi lain bundaran ----------
b=Batch(); x,y=-414.,50.; TM=[(-405,8),(-400,22),(-391,72),(-430,76),(-428,30),(-416,8)]; datar(b,'rumputl',TM,.12); kanstin_bw(b,TM+[TM[0]],.05); bubut(b,'pavingb',x,y,[(13,.15),(9.2,.16)],40,(40,0,4)); [bubut(b,m,x,y,[(r,.1),(r,h),(r-.5,h),(r-.5,.1)],48) for m,r,h in (('hijaumt',9.2,.75),('hijaumt',6.2,1.0),('hijaumt',3.9,1.25))]; datar(b,'airk',[(x+8.8*math.cos(k*.157),y+8.8*math.sin(k*.157)) for k in range(40)],.5)
for k in range(7): a=k*.9; cap(b,'hijaumt',(x+.9*math.cos(a),y+.9*math.sin(a),.4),(x+.35*math.cos(a),y+.35*math.sin(a),3.0),.18,.14,8)
for rw,(r0,r1,z,h,n) in enumerate(((.4,2.1,3.0,.75,7),(.35,1.7,3.3,1.0,7),(.3,1.2,3.6,1.2,6),(.2,.7,3.9,1.35,5))):      # kelopak mawar
    for k in range(n): a=(k+rw*.5)*2*math.pi/n; V=[(x+(r0+(r1-r0)*t)*math.cos(a+s_*.62*math.sin(math.pi*min(1,t*.8+.15))),y+(r0+(r1-r0)*t)*math.sin(a+s_*.62*math.sin(math.pi*min(1,t*.8+.15))),z+h*t**1.6) for t in np.linspace(0,1,6) for s_ in (-1,-.4,.4,1)]; b.add('merahb',V,[(i*4+j,i*4+j+1,(i+1)*4+j+1,(i+1)*4+j) for i in range(5) for j in range(3)])
b.build('taman_mawar',True,('merahb','hijaumt')); jajar([(-403,14),(-394,66)],5,True); jajar([(-421,14),(-429,70)],5,True)
# ---------- bangunan penanda: masjid kubah putih-emas, kios tepi seberang, lapangan futsal ----------
b=Batch(); x,y,a=-721.,-305.,.06; b.obox('kremp',x,y,24,30,0,7.2,a); b.obox('putih',x,y,25,31,7.2,7.8,a); b.obox('kremp',x,y,15,15,7.8,11.2,a); b.obox('putih',x,y,15.8,15.8,11.2,11.7,a); bubut(b,'kremp',x,y,[(6.3,11.7),(6.3,13.6)],40); bubut(b,'putih',x,y,[(6.3,13.6),(6.9,13.7),(6.9,14.1),(6.2,14.2)],40); zz=np.linspace(0,1.25,24); bubut(b,'kubahe',x,y,[(6.1*float(np.interp(q,[0,.2,.5,.8,1.,1.15,1.25],[.97,1.03,.97,.75,.45,.2,.03])),14.2+6.1*q) for q in zz],56,(1,0,1)); cap(b,'emas',(x,y,21.6),(x,y,24.6),.12,.03,8)
for k in range(4):
    c=(x+10.5*(1 if k in(1,2) else -1),y+13.5*(1 if k>1 else -1)); b.cyl('kremp',*c,1.25,1.1,0,13,8); bubut(b,'kubahe',*c,[(1.3*float(np.interp(q,[0,.3,.7,1.1,1.25],[.95,1.03,.8,.3,.03])),13+1.3*q) for q in np.linspace(0,1.25,10)],20,(1,0,1)); f=Muka(b,x+[-12,12,12,-12][k]*1.0,y+[-15,-15,15,15][k],a+k*math.pi/2); L=(24,30)[k%2]
    for q in range(int(L/3.6)): cu=(q+.5)*L/int(L/3.6); f.poli('kacag',lancip(cu,.85,4.2,1.3,6)+[(cu-.85,1.),(cu+.85,1.)],.05); f.bingkai('putih',lancip(cu,.85,4.2,1.3,6)+[(cu-.85,1.),(cu+.85,1.)],lancip(cu,1.1,4.2,1.65,6)+[(cu-1.1,.8),(cu+1.1,.8)],0,.12)
datar(b,'ubinkr',[(-738,-326),(-700,-326),(-700,-284),(-738,-284)],.12)
datar(b,'betonk',[(-541,-378),(-507,-356),(-474,-340),(-440,-316),(-378,-286),(-366,-312),(-430,-362),(-520,-452)],.10)
def kios(p,q,n,wr):
    p,q=np.array(p,float),np.array(q,float); t=(q-p)/np.linalg.norm(q-p); a=math.atan2(t[1],t[0]); w=np.linalg.norm(q-p)/n
    for k in range(n): c=p+t*w*(k+.5); b.obox(('tembok','lintas')[k%4==2],*c,w-.35,4.2,.1,2.9,a,(.55,.5,.45)); b.hip(*c,w-.3,4.6,2.9,1.1,a,wr,.35); f=Muka(b,*(c-t*(w/2-.17)+np.array((t[1],-t[0]))*2.1),a); f.q('gelapm',.3,w-.65,.5,2.3,.03)
kios((-535,-385),(-500,-362),7,(.22,.045,.05)); kios((-488,-366),(-462,-352),5,(.22,.045,.05)); kios((-496,-356),(-466,-338),5,(.45,.46,.46)); kios((-511,-430),(-477,-398),8,(.22,.045,.05))
FS=[(-412,-345),(-425,-318),(-380,-297),(-367,-324)]; datar(b,'rumputl',FS,.16); 
for p,q in zip(FS,FS[1:]+FS[:1]): p,q=np.array(p,float),np.array(q,float); L=np.linalg.norm(q-p); n=round(L/4); [cap(b,'hijaumt',(*(p+(q-p)*k/n),.1),(*(p+(q-p)*k/n),7.),.05,.05,6) for k in range(n)]; [cap(b,'hijaumt',(*p,z),(*q,z),.035,.035,5) for z in (3.5,7.)]; b.add('jalah',[(*p,.1),(*q,.1),(*q,7),(*p,7)],[(0,1,2,3)],[[(0,0),(L,0),(L,6.9),(0,6.9)]]); cap(b,'putihj',(*(p+(q-p)*.03),.19),(*(q-(q-p)*.03),.19),.05,.05,4)
SG=tata.halus(tata.SUNGAI,8); hw=SG[:,2]/2; _t=np.gradient(SG[:,:2],axis=0); _t/=np.linalg.norm(_t,axis=1)[:,None]; _n=np.column_stack([_t[:,1],-_t[:,0]])      # tanggul seberang berumput & alang-alang
pita(b,'rumputl',SG[:,:2]+_n*(hw+16)[:,None],-15,24,.045)
for i in range(5200):
    k=R.randrange(len(SG)); e=R.uniform(2,40); p=SG[k,:2]+_n[k]*(hw[k]+e)+_t[k]*R.uniform(-4,4)
    any(tata.di(P,*p) for P in ([(-541,-378),(-507,-356),(-474,-340),(-440,-316),(-378,-286),(-366,-312),(-430,-362),(-520,-452)],)) or tata.jgaris([tata.JA,tata.JB],*p)<6 or inst(R.choice(ALANG+RUMPUT),(*p,0),R.random()*6,R.uniform(.9,1.9))
b.build('penanda',True,('kubahe','emas'))
