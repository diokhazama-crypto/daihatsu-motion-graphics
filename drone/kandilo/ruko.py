# Deretan bangunan di tepi jalan sekitar MTQ, bundaran & Kandilo Plaza: ruko, rumah panggung kayu bertingkat, rumah berpagar, kantor; letak garis muka dari satelit, gaya dari Street View
RK=random.Random(77); b=Batch(); AK[0]=b
DD=((.72,.66,.52),(.80,.78,.72),(.62,.70,.62),(.74,.52,.42),(.78,.70,.44),(.58,.66,.72),(.70,.62,.58),(.82,.80,.76)); PT=((.02,.17,.09),(.025,.13,.34),(.60,.53,.36),(.33,.035,.04),(.05,.30,.32),(.46,.47,.48)); GA=((.30,.055,.040),(.22,.070,.05),(.15,.050,.045),(.33,.10,.06),(.20,.085,.055)); SA=((.46,.47,.47),(.33,.34,.35),(.36,.15,.08),(.14,.24,.32),(.16,.29,.21))
def badan(f,W,D,z0,z1,c,m='tembok'): x,y,_=f.P(W/2,-D/2,0); b.obox(m,x,y,W,D,z0,z1,math.atan2(f.u[1],f.u[0]),c)
def isi_toko(f,u0,u1,z1):      # toko buka: ruang gelap, rak barang warna-warni, lampu
    f.q('gelapm',u0,u1,.15,z1,.012); [K(f,'kayup',u0+.1,u1-.1,.02,.22,z,z+.04) for z in (.75,1.25,1.75,2.2)]
    for z in (.2,.79,1.29,1.79):
        u=u0+.14
        while u<u1-.35: w=RK.uniform(.12,.42); K(f,'catv',u,u+w,.03,.03+RK.uniform(.1,.24),z,z+RK.uniform(.22,.43),RK.choice(((.6,.08,.06),(.75,.55,.1),(.08,.25,.5),(.75,.74,.7),(.1,.4,.2),(.55,.35,.2)))); u+=w+.03
    K(f,'lampup',(u0+u1)/2-.5,(u0+u1)/2+.5,.06,.12,z1-.12,z1-.06); K(f,'catv',u0+.15,u0+min(1.5,(u1-u0)*.5),.45,.95,.14,1.05,(.55,.6,.62)); K(f,'kacag',u0+.2,u0+min(1.45,(u1-u0)*.48),.50,.96,.35,1.0)
def ruko(f,W,D,nl,petak=True,atap=0):
    n=max(1,round(W/4.3)); w=W/n; lt=3.55; H_=.15+lt*nl; c0=RK.choice(DD); g_=RK.choice(GA); gaya=RK.randrange(2); badan(f,W,D,0,H_,c0); K(f,'betonm',-.1,W+.1,0,2.1,0,.15); sg=RK.choice(SA)
    for k in range(n):
        u0,u1=k*w,(k+1)*w; c=RK.choice(DD) if petak else c0; 
        if petak: f.b.add('tembok',[f.P(u0,.008,0),f.P(u1,.008,0),f.P(u1,.008,H_),f.P(u0,.008,H_)],[(0,1,2,3)],[[(0,0),(w,0),(w,H_),(0,H_)]],c)
        t=RK.random(); a_,e_=u0+.30,u1-.30; m_=RK.choice(PT)
        if t<.30: isi_toko(f,a_,e_,2.75)
        elif t<.68: lipat(f,a_,e_,.17,2.75,.02,'catv',m_)
        else: q=(a_+e_)/2; rol(f,a_,q-.06,.17,2.75,.02,'catv',RK.choice(PT)); rol(f,q+.06,e_,.17,2.75,.02,'catv',m_)
        RK.random()<.85 and papan(f,u0+.25,u1-.25,2.86,3.60,.16); 
        if RK.random()<.55: kanopi(f,u0+.05,u1-.05,2.84,RK.uniform(1.6,2.5),RK.choice(SA),turun=.36)
        for l in range(1,nl):
            z=.15+lt*l; bk=(k+l+gaya)%2==0 and w>3.4
            K(f,'catputih',u0,u1,0,.14,z-.10,z+.08)
            if bk: balkon(f,u0+.12,u1-.12,z+.02,1.15,gaya=gaya); K(f,'kayutua',u0+w*.5-.42,u0+w*.5+.42,0,.05,z+.05,z+2.15); jendela(f,u0+w*.20,z+.95,.9,1.2,2,0); jendela(f,u0+w*.80,z+.95,.9,1.2,2,0); K(f,'putih',u0+w*.5-.5,u0+w*.5+.5,0,.08,z+2.15,z+2.24)
            else: jendela(f,u0+w*.5,z+.85,w*.62,1.35,max(3,round(w*.62/.62)),0,kaca='kacab' if gaya else 'kacag'); [K(f,'hitamk',u0+w*.5+q*.34-.10,u0+w*.5+q*.34+.10,0,.02,z+2.55,z+2.72) for q in range(-3,4)]; K(f,'putih',u0+.25,u1-.25,0,.55,z+2.40,z+2.49)
            RK.random()<.6 and ac(f,u0+.62,z+.05 if not bk else z+2.35,0)
        u1<W-.1 and K(f,'putih',u1-.10,u1+.10,0,.16,0,H_); K(f,'catv',u0+.10,u0+.17,.02,.10,.2,H_,(.7,.7,.68))
    for s_,o in ((0,(W,0)),(1,(0,-D))):      # sisi samping: bekas plester, jendela kecil, pipa
        g=Muka(b,*f.P(o[0],o[1],0)[:2],math.atan2(f.u[1],f.u[0])+(math.pi/2 if s_==0 else -math.pi/2)); 
        for l in range(nl): [jendela(g,q,.15+lt*l+1.3,.75,.9,2,0,atas=False,teralis=True) for q in np.arange(2.2,D-1.2,3.6)]
        K(g,'catv',.25,.33,0,.08,0,H_,(.75,.75,.72))
    if atap==0: badan(f,W+.3,D+.3,H_,H_+.18,(.7,.7,.68)); g=f; [K(f,'tembok',-.05,W+.05,q-.16,q,H_+.1,H_+1.05,c0) for q in (.10,-D+.1)]; [K(f,'tembok',q,q+.16,-D,0,H_+.1,H_+1.05,c0) for q in (-.05,W-.11)]; K(f,'putih',-.12,W+.12,-.08,.20,H_+1.05,H_+1.17); tandon(*f.P(W*.72,-D*.6,0)[:2],H_+.15,RK.choice(('oranye','biru','perak'))); parabola(*f.P(W*.25,-D*.4,0)[:2],H_+.15,RK.uniform(0,6)); badan(Muka(b,*f.P(W*.35,-D*.55,0)[:2],math.atan2(f.u[1],f.u[0])),2.6,3.,H_,H_+2.3,c0)
    else:
        atapg(f,W,D,H_+.25,D*.20,1.0,g_ if atap==1 else sg,'genteng' if atap==1 else 'seng_r',0,c0); K(f,'catputih',-.1,W+.1,0,.12,H_-.15,H_+.25)
        if atap==1:
            for k in range(n):      # gunungan kecil tiap petak
                u=(k+.5)*w; r_=w*.42; zb=H_+.10; A=[f.P(u-r_,1.05,zb),f.P(u+r_,1.05,zb),f.P(u,1.05,zb+1.35)]; b.add('tembok',A,[(0,1,2)],[[(0,0),(2*r_,0),(r_,1.35)]],(.72,.70,.66)); f.poli('putih',[(u+.28*math.cos(q*.785),zb+.48+.28*math.sin(q*.785)) for q in range(8)],1.07)
                for s_ in (-1,1): E=[f.P(u+s_*(r_+.25),1.25,zb-.15),f.P(u,1.25,zb+1.55),f.P(u,-D*.30,zb+1.55),f.P(u+s_*(r_+.25),-D*.06,zb-.15)]; b.add('genteng',E,[(0,1,2,3)],[[(0,0),(0,2.4),(4,2.4),(4,0)]],g_); balok(b,'catputih',E[0],E[1],.04,.18)
def rumah_kayu(f,W,D):      # rumah bertingkat dinding papan, serambi atas berlangkan, tiang bata, AC berjajar (samping bundaran)
    c=RK.choice(((.80,.72,.34),(.60,.72,.62),(.66,.74,.80),(.82,.76,.62))); H_=6.9; badan(f,W,D,0,H_,c); g_=(.13,.045,.055)
    for z in np.arange(3.9,H_,.19): f.q('catv',0,W,z,z+.022,.012)
    K(f,'andesit',0,W,0,.05,0,1.15); n=max(2,round(W/3.6)); w=W/n
    for k in range(n+1): u=min(W-.2,max(.2,k*w)); K(f,'terakota',u-.2,u+.2,1.35,1.75,0,3.3); K(f,'catv',u-.06,u+.06,1.62,1.74,3.6,6.5,(.45,.56,.66))
    for k in range(n):
        u=(k+.5)*w; jendela(f,u,4.55,1.45,1.35,3,0,(.50,.60,.68)); K(f,'catv',u-.72,u+.72,0,.03,5.95,6.2,(.50,.60,.68)); (ac(f,u,2.1) if k%3!=1 else None); jendela(f,u+(.3 if k%3!=1 else 0),.95,1.3,1.1,3,0,teralis=True) if k%3 else (K(f,'kayutua',u-.5,u+.5,0,.06,.1,2.2),K(f,'catv',u-.58,u+.58,0,.04,2.2,2.3,(.9,.9,.86)))
    kanopi(f,-.3,W+.3,3.75,1.9,g_,'genteng',0,False,.5); balkon(f,0,W*.32,3.72,1.7,gaya=0); balkon(f,W*.62,W,3.72,1.7,gaya=0); atapg(f,W,D,H_+.1,D*.24,1.9,g_,'genteng',0,c)
def rumah_pagar(f,W,D):      # rumah satu lantai mundur, gunungan depan, teras, garasi, pagar besi biru/putih, pot
    c=RK.choice(DD); g_=RK.choice(GA+SA[2:3]); hm=5.2; o=f.P(.8,-hm,0); g=Muka(b,o[0],o[1],math.atan2(f.u[1],f.u[0])); w,d=W-1.6,D-hm; badan(g,w,d,0,3.5,c); K(g,'ubinkr',-.2,w+.2,0,2.0,0,.22); K(g,'kayutua',w*.5-.5,w*.5+.5,0,.06,.22,2.35); [K(g,'catv',w*.5+e-.17,w*.5+e+.17,.06,.08,q,q+.8,(.30,.17,.09)) for e in (-.24,.24) for q in (.4,1.35)]; K(g,'putih',w*.5-.6,w*.5+.6,0,.08,2.35,2.45)
    for u in (w*.20,w*.80): jendela(g,u,1.0,1.7,1.35,3,0); [K(g,'hitamk',u+q-.1,u+q+.1,0,.02,2.65,2.85) for q in (-.5,0,.5)]
    for u in (.1,w*.33,w*.67,w-.1): bubut(b,'putih',*g.P(u,1.8,0)[:2],[(.20,.2),(.20,.5),(.12,.6),(.11,2.7),(.18,2.9),(.18,3.1)],12)
    atapg(g,w,d,3.5,d*.26,2.1,g_,RK.choice(('genteng','genteng','seng_r')),RK.choice((0,d*.3)),c); u=w*.5; A=[g.P(u-2.3,2.15,3.05),g.P(u+2.3,2.15,3.05),g.P(u,2.15,4.5)]; b.add('catputih',A,[(0,1,2)],[[(0,0),(4.6,0),(2.3,1.45)]])
    for s_ in (-1,1): E=[g.P(u+s_*2.6,2.4,2.9),g.P(u,2.4,4.65),g.P(u,-2.2,4.65),g.P(u+s_*2.6,-.6,2.9)]; b.add('genteng',E,[(0,1,2,3)],[[(0,0),(0,3.2),(4.6,3.2),(3,0)]],g_); balok(b,'kayutua',E[0],E[1],.05,.2)
    f.q('pavingb',0,W,0,.01,0); datar(b,'pavingb',[f.P(.2,-.2,0)[:2],f.P(W-.2,-.2,0)[:2],f.P(W-.2,-hm,0)[:2],f.P(.2,-hm,0)[:2]],.07); cp=RK.choice(((.55,.68,.76),(.80,.80,.78),(.10,.12,.13),(.14,.32,.22)))
    nb=max(2,round(W/2.9)); wp=W/nb
    for k in range(nb+1): u=min(W-.2,max(.2,k*wp)); K(f,'tembok',u-.19,u+.19,-.4,0,0,1.65,(.74,.76,.76)); K(f,'putih',u-.25,u+.25,-.46,.06,1.65,1.75)
    for k in range(nb):
        u0,u1=k*wp+.2,(k+1)*wp-.2; gt=k==nb-1; gt or K(f,'tembok',u0,u1,-.28,-.10,0,.45,(.74,.76,.76)); [K(f,'catv',u0,u1,-.21,-.17,z,z+.04,cp) for z in (.55,1.40)]; [K(f,'catv',q-.011,q+.011,-.20,-.18,.12 if gt else .45,1.55,cp) for q in np.arange(u0+.08,u1,.125)]
        if not gt: q=(u0+u1)/2; o_=[(q,.62),(q+.33,.97),(q,1.32),(q-.33,.97)]; f.bingkai('catv',[(q+(x-q)*.72,.97+(z-.97)*.72) for x,z in o_],o_,-.22,-.15)
    for k in range(RK.randrange(4,8)): x,y,_=f.P(RK.uniform(.6,W*.7),RK.uniform(-1.4,-.8),0); bubut(b,RK.choice(('terakota','hitamk','putih')),x,y,[(.16,.07),(.24,.42),(.27,.44),(.22,.40)],12); inst(SEMAK_K,(x,y,.38),RK.random()*6,(.38,.7,RK.uniform(.7,1.3)))
    tandon(*f.P(W-1.1,-D+1,0)[:2],2.2)
def kantor(f,W,D):      # kantor dinas: kaca tinggi, atap limas bertumpuk, serambi gunungan, tiang bendera, papan hijau
    hm=7.; o=f.P(.5,-hm,0); g=Muka(b,o[0],o[1],math.atan2(f.u[1],f.u[0])); w,d=W-1,D-hm; badan(g,w,d,0,6.8,(.80,.79,.75)); n=max(3,round(w/2.2)); q=w/n
    for k in range(n): jendela(g,(k+.5)*q,.9,q-.5,4.6,2,0,kaca='kacab'); K(g,'putih',k*q-.14,k*q+.14,0,.45,0,6.4)
    K(g,'putih',-.3,w+.3,0,1.2,6.2,6.4); atapg(g,w,d,6.8,3.,1.6,(.30,.055,.04),'genteng',d*.35); h=Muka(b,*g.P(w/2-3.6,4.2,0)[:2],math.atan2(f.u[1],f.u[0])); [b.obox('putih',*h.P(u,-e,0)[:2],.4,.4,0,3.5) for u in (.3,6.9) for e in (.3,3.6)]; K(h,'ubinkr',-.3,7.5,-4.2,.4,0,.3); atapg(h,7.2,4.2,3.5,1.2,1.0,(.30,.055,.04),'genteng',1.9)
    for s_ in (-1,1): E=[h.P(3.6+s_*2.7,1.1,3.7),h.P(3.6,1.1,6.3),h.P(3.6,-4,6.3),h.P(3.6+s_*2.7,-4,3.7)]; b.add('genteng',E,[(0,1,2,3)],[[(0,0),(0,3.7),(5,3.7),(5,0)]],(.30,.055,.04)); balok(b,'kayutua',E[0],E[1],.06,.3)
    b.add('kayutua',[h.P(1.2,.9,3.8),h.P(6.,.9,3.8),h.P(3.6,.9,6.0)],[(0,1,2)],[[(0,0),(5,0),(2.5,2.2)]]); datar(b,'pavingb',[f.P(0,0,0)[:2],f.P(W,0,0)[:2],f.P(W,-hm,0)[:2],f.P(0,-hm,0)[:2]],.07); bendera(b,*f.P(W*.3,-2.2,0)[:2],8.,.5); K(f,'rolh',W*.62,W*.62+3.6,-.9,-.7,.3,2.2); K(f,'putih',W*.62+.2,W*.62+3.4,-.7,-.68,1.9,1.94)
    for k in range(int(W/2.6)+1): u=min(W-.2,.2+k*2.6); K(f,'terakota',u-.22,u+.22,-.45,0,0,1.4); K(f,'putih',u-.28,u+.28,-.5,.05,1.4,1.5)
    [K(f,'hitamk',u-.012,u+.012,-.24,-.21,.2,1.25) for u in np.arange(.5,W*.58,.14)]; [K(f,'hitamk',.2,W*.58,-.25,-.20,z,z+.04) for z in (.25,1.2)]
def deret(P0,P1,D,pola):      # barisan bangunan di kiri garis P0->P1, muka menghadap kanan (jalan)
    P0,P1=np.array(P0,float),np.array(P1,float); L=np.linalg.norm(P1-P0); t=(P1-P0)/L; a=math.atan2(t[1],t[0]); q=0; i=0; datar(b,'betonk',[tuple(P0+np.array((t[1],-t[0]))*3.),tuple(P1+np.array((t[1],-t[0]))*3.),tuple(P1),tuple(P0)],.075,a,tuple(P0))
    while q<L-6:
        k,W=pola[i%len(pola)]; i+=1; W=min(W,L-q); d=D*RK.uniform(.85,1.); W<6 and (k:='r1'); f=Muka(b,*(P0+t*q),a)
        {'r1':lambda:ruko(f,W,d,1,True,2),'r2':lambda:ruko(f,W,d,2,True,1),'r2s':lambda:ruko(f,W,d,2,True,2),'r3':lambda:ruko(f,W,d,3,False,0),'r4':lambda:ruko(f,W,d,4,False,0),'k':lambda:rumah_kayu(f,W,d),'p':lambda:rumah_pagar(f,W,max(d,14)),'d':lambda:kantor(f,W,max(d,17))}[k](); q+=W+RK.uniform(.3,1.1)
PL=dict(A=(('p',13),('r2s',13),('k',16),('p',12),('r1',9)),B=(('r3',9),('r2',17),('k',19),('r3',9),('p',12)),C=(('r2',18),('r3',9),('d',26),('r2s',12),('p',13)),D=(('r2s',13),('r3',13),('r2',17),('r1',9),('p',12)),E=(('r4',22),('r2',17),('r1',9),('r3',13)),F=(('k',15),('p',13),('r2s',13),('p',14),('r3',9)),G=(('r3',13),('r2',17),('p',13),('k',16),('r2s',13)))
for P0,P1,D,p in tata.DERET: deret(P0,P1,D,PL[p])
b.build('deret_bangunan',True,('galv','hitamk'))
b=Batch(); [bendera(b,*c,5.5,RK.uniform(.2,.9)) for c,t in jejer([(-497,-48.2),(-438.5,-23.3)],9.)]; [bendera(b,*c,5.5,RK.uniform(.2,.9)) for c,t in jejer([(-380,-82),(-363.5,-148)],11.)]; b.build('bendera')
# mobil & motor parkir di depan deretan toko
for (P0,P1,D,p),n0 in zip(tata.DERET,(1,0,2,1,0,1,2,0,1,1)):
    t=np.array(P1,float)-P0; L=np.linalg.norm(t); t/=L; n=np.array((t[1],-t[0])); a=math.atan2(t[1],t[0])
    for k,q in enumerate(np.arange(5+n0*2,L-4,7.5)):
        if p in 'ABC' and (k+n0)%3!=2: put_car(*(np.array(P0)+t*q+n*4.6),a,.05)
        elif p in 'ABCDG': [motor(JM[(k*3+e+n0)%7][0],*(np.array(P0)+t*(q+e*.95)+n*1.9),.075,a+math.pi/2+RK.uniform(-.15,.15),JM[(k*3+e+n0)%7][1]) for e in range(3)]
