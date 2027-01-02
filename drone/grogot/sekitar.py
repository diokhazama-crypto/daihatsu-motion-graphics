# Bangunan di sekitar masjid, dibuat satu per satu menurut Street View Okt 2025 + denah satelit: deret kanan (Jl. samping gapura kanan), jalan lurus di depan gapura,
# deret tepi sungai kanan & kiri, sisi kiri masjid (tembok limau, hotel putih, bengkel), dan jalan gapura kiri. Acak memakai RS sendiri supaya benda lain di adegan tidak bergeser.
_R0=R.getstate(); RS=random.Random(77); b=Batch()
MT.update(papank=papan_('papank',(.20,.185,.165),(.36,.335,.30),.19,'X',.35), papanc=papan_('papanc',(.16,.095,.055),(.29,.18,.105),.19,'X',.25), papanp=papan_('papanp',(.44,.44,.41),(.66,.65,.60),.19,'X',.45), papang=papan_('papang',(.03,.25,.19),(.06,.35,.27),.21,'X',.3),
 warna=mat('warna',(1,1,1),.55,vcol=True), besic=mat('besic',(1,1,1),.42,vcol=True,spec=.6), papanb=mat('papanb',(1,1,1),.6,tex=T_+'papan_butik'), papanr=mat('papanr',(1,1,1),.55,tex=T_+'papan_toko'), tirai=mat('tirai',(.50,.40,.15),.8), lampuk=mat('lampuk',(.9,.9,.85),.3,ealways=1.2,ecol=(1,.96,.86)), lampug=mat('lampug',(.9,.9,.85),.3,ealways=14,ecol=(1,.95,.86)), batut=MT['batuh'])
KRT=((.235,.095,.052),(.28,.125,.065),(.20,.075,.045),(.32,.17,.10)); PDR=((.42,.41,.39),(.50,.49,.46),(.36,.345,.33),(.46,.42,.37)); MRH=((.25,.045,.04),(.30,.06,.05),(.22,.04,.038)); BRU=((.16,.33,.52),(.19,.37,.56),(.15,.31,.49)); ABU=((.20,.20,.20),(.25,.25,.25),(.17,.17,.175)); HJU=((.10,.20,.15),(.13,.24,.18))
COKLAT=(.20,.105,.065); BRG=((.75,.08,.08),(.85,.72,.12),(.12,.36,.68),(.80,.80,.76),(.10,.45,.22),(.88,.42,.08),(.62,.16,.42),(.22,.22,.25),(.9,.86,.7),(.45,.75,.85))
def kt(f,m,u0,u1,d0,d1,z0,z1,c=(1,1,1),bawah=False):      # kotak berwarna
    P=f.P; q=lambda *a:b.quad(m,*a,None,c); q(P(u0,d1,z0),P(u1,d1,z0),P(u1,d1,z1),P(u0,d1,z1)); q(P(u1,d1,z0),P(u1,d0,z0),P(u1,d0,z1),P(u1,d1,z1)); q(P(u0,d0,z0),P(u0,d1,z0),P(u0,d1,z1),P(u0,d0,z1)); q(P(u1,d0,z0),P(u0,d0,z0),P(u0,d0,z1),P(u1,d0,z1)); q(P(u0,d1,z1),P(u1,d1,z1),P(u1,d0,z1),P(u0,d0,z1))
    if bawah: q(P(u0,d0,z0),P(u1,d0,z0),P(u1,d1,z0),P(u0,d1,z0))
def tg(c,a=.10): k=RS.uniform(1-a,1+a); return tuple(min(.9,v*k) for v in c)
def atap(f,u0,u1,d0,z0,d1,z1,pal,acak=.5,u0b=None,u1b=None,lbr=.84):      # atap seng lembar demi lembar: (d0,z0) sisi atas -> (d1,z1) bibir bawah; u0b,u1b = ujung di sisi atas (limas)
    P=f.P; n=max(1,round(abs(u1-u0)/lbr)); L=math.hypot(d1-d0,z1-z0); nr=max(1,round(L/2.6)); u0b=u0 if u0b is None else u0b; u1b=u1 if u1b is None else u1b; c=RS.choice(pal)
    for j in range(nr):
        for i in range(n):
            if RS.random()<acak: c=RS.choice(pal)
            k=tg(c,.13); t0,t1=j/nr,(j+1)/nr; e=.03 if j else 0; w=lambda i_,t:(u0b+(u1b-u0b)*i_/n)*(1-t)+(u0+(u1-u0)*i_/n)*t; V=[(w(i,t1),t1),(w(i+1,t1),t1),(w(i+1,t0),t0),(w(i,t0),t0)]
            b.add('seng_r',[P(u,d0+(d1-d0)*t,z0+(z1-z0)*t+.012*((i+j)%2)+(nr-j)*.008) for u,t in V],[(0,1,2,3)],[[(u,-t*L) for u,t in V]],k)
    a_=[P(u0,d1,z1-.07),P(u1,d1,z1-.07),P(u1b,d0,z0-.07),P(u0b,d0,z0-.07)]; b.add('kayup',a_,[(3,2,1,0)]); cap(b,'kayup',P(u0,d1-.04,z1-.07),P(u1,d1-.04,z1-.07),.045,.045,4)
def lipat(f,u0,u1,z0,z1,c=COKLAT,d=0.,lis=None):      # pintu besi lipat: lipatan zigzag + rel & rangka
    n=max(4,int((u1-u0)/.115)); 
    for i in range(n): x,y=u0+(u1-u0)*i/n,u0+(u1-u0)*(i+1)/n; e,g_=(d,d-.055) if i%2 else (d-.055,d); b.quad('besic',f.P(x,e,z0),f.P(y,g_,z0),f.P(y,g_,z1),f.P(x,e,z1),None,tg(c,.07))
    kt(f,'besic',u0-.05,u1+.05,d-.10,d+.05,z1-.10,z1+.10,tuple(v*.8 for v in c)); [kt(f,'besic',u0,u1,d,d+.012,z,z+.05,w) for z,w in (lis or ())]
def rol(f,u0,u1,z0,z1,c=(.55,.55,.53),d=0.):      # rolling door bilah mendatar
    n=int((z1-z0)/.095)
    for i in range(n): y=z0+(z1-z0)*i/n; h=(z1-z0)/n; b.quad('besic',f.P(u0,d,y),f.P(u1,d,y),f.P(u1,d-.022,y+h),f.P(u0,d-.022,y+h),None,tg(c,.04))
    [kt(f,'besic',u-.05,u+.05,d-.04,d+.05,z0,z1,tuple(v*.7 for v in c)) for u in (u0,u1)]; kt(f,'besic',u0-.05,u1+.05,d-.3,d+.06,z1,z1+.32,tuple(v*.85 for v in c))
def isi(f,u0,u1,z0,z1,D=3.,jenis='toko',lantai='ubinm'):      # ruang toko terbuka: lantai, dinding, rak barang, etalase, lampu
    P=f.P; b.quad(lantai,P(u0,0,z0+.01),P(u1,0,z0+.01),P(u1,-D,z0+.01),P(u0,-D,z0+.01)); q=lambda a,c_,e,g_:b.quad('warna',a,c_,e,g_,None,(.50,.50,.46)); q(P(u0,-D,z0),P(u1,-D,z0),P(u1,-D,z1),P(u0,-D,z1)); q(P(u0,0,z0),P(u0,-D,z0),P(u0,-D,z1),P(u0,0,z1)); q(P(u1,-D,z0),P(u1,0,z0),P(u1,0,z1),P(u1,-D,z1)); q(P(u0,0,z1),P(u1,0,z1),P(u1,-D,z1),P(u0,-D,z1)); kt(f,'lampuk',(u0+u1)/2-.6,(u0+u1)/2+.6,-D*.45-.05,-D*.45+.05,z1-.08,z1-.03)
    if jenis in('toko','plastik'):
        for s_ in range(4):
            z=z0+.35+s_*.52; kt(f,'kayup',u0+.05,u1-.05,-D+.02,-D+.42,z-.03,z); x=u0+.1
            while x<u1-.2: w=RS.uniform(.10,.30); kt(f,'warna',x,min(x+w,u1-.1),-D+.05,-D+.36,z,z+RS.uniform(.16,.42),RS.choice(BRG) if jenis=='toko' else RS.choice(((.8,.8,.78),(.9,.88,.8),(.55,.68,.8)))); x+=w+.015
        for e in (u0+.08,u1-.48):
            for s_ in range(3):
                z=z0+.3+s_*.5; y=-D+.6
                while y<-.5: w=RS.uniform(.12,.3); kt(f,'warna',e,e+.4,y,min(y+w,-.4),z,z+RS.uniform(.15,.38),RS.choice(BRG)); y+=w+.02
    if jenis=='plastik' or jenis=='gantung':      # bungkusan & tas tergantung di muka toko
        for i in range(int((u1-u0)/.28)): u=u0+.2+i*.28; h=RS.uniform(.5,1.05); kt(f,'warna',u-.09,u+.09,-.05,.10,z1-.25-h,z1-.25,RS.choice(((.82,.82,.80),(.86,.70,.70),(.75,.80,.86),(.9,.88,.82)) if jenis=='plastik' else ((.10,.13,.35),(.35,.12,.12),(.16,.16,.18),(.45,.35,.2),(.5,.1,.2))))
    if jenis in('etalase','toko','makan'):
        w=min(1.9,(u1-u0)*.55); u=u0+.25; kt(f,'kacag',u,u+w,-.85,-.3,z0+.55,z0+1.02); kt(f,'putih',u-.02,u+w+.02,-.87,-.28,z0,z0+.55); kt(f,'perak',u-.02,u+w+.02,-.87,-.28,z0+1.02,z0+1.05)
    if jenis=='makan':
        for k in range(2):
            u=u0+.9+k*1.7
            if u<u1-.6: kt(f,'kayup',u-.5,u+.5,-D*.8,-D*.8+.7,z0+.72,z0+.76); [b.cyl(RS.choice(('merahb','biru')),*P(u+e,-D*.8+g_,0)[:2],.18,.14,z0,z0+.45,8) for e in (-.3,.3) for g_ in (-.3,1.)]
def spanduk(f,k,u0,u1,z0,z1,d=.06,miring=0.,n=8,kendur=.03):      # papan nomor k dari atlas; kain sedikit kendur
    x0,y1=(k%2)/2+.002,1-(k//2)/14-.001; x1,y0=x0+.496,y1-1/14+.002; P=f.P
    for i in range(n):
        a,c=i/n,(i+1)/n; g_=lambda t:-kendur*math.sin(math.pi*t*3)*(1 if kendur else 0); u=lambda t:u0+(u1-u0)*t
        b.add('papanr',[P(u(a),d+miring,z0+g_(a)),P(u(c),d+miring,z0+g_(c)),P(u(c),d,z1+g_(c)*.3),P(u(a),d,z1+g_(a)*.3)],[(0,1,2,3)],[[(x0+(x1-x0)*a,y0),(x0+(x1-x0)*c,y0),(x0+(x1-x0)*c,y1),(x0+(x1-x0)*a,y1)]])
def papan(f,k,u0,u1,z0,z1,d=.2,t=.14,c=(.12,.12,.13)): kt(f,'besic',u0-.04,u1+.04,d-t,d-.005,z0-.04,z1+.04,c); spanduk(f,k,u0,u1,z0,z1,d,0,2,0)
def jdl(f,c,w,z0,z1,d=0.,mk='kacag',mr='putih',bagi=2,wr=(1,1,1)):      # jendela berkusen
    kt(f,mr,c-w/2-.07,c+w/2+.07,d-.02,d+.05,z0-.07,z1+.07,wr); kt(f,mk,c-w/2,c+w/2,d,d+.056,z0,z1); [kt(f,mr,c-w/2+w*i/bagi-.025,c-w/2+w*i/bagi+.025,d,d+.07,z0,z1,wr) for i in range(1,bagi)]; kt(f,mr,c-w/2-.12,c+w/2+.12,d-.02,d+.12,z0-.14,z0-.07,wr)
def pintu(f,c,w,z0,h=2.15,d=0.,col=(.22,.12,.07)): kt(f,'warna',c-w/2-.07,c+w/2+.07,d-.02,d+.04,z0,z0+h+.07,(.72,.71,.68)); kt(f,'warna',c-w/2,c+w/2,d,d+.055,z0,z0+h,col); [kt(f,'warna',c-w/2+.1,c+w/2-.1,d,d+.07,z0+a,z0+e,tuple(v*.75 for v in col)) for a,e in ((.2,.95),(1.1,h-.2))]
def ac(f,u,z,d=0.): kt(f,'putih',u-.42,u+.42,d+.12,d+.44,z,z+.60,bawah=True); c_=[f.P(u-.12+.22*math.cos(a),d+.447,z+.30+.22*math.sin(a)) for a in np.linspace(0,6.283,13)[:-1]]; b.add('abu',c_,[tuple(range(12))]); [kt(f,'abu',u+e-.02,u+e+.02,d,d+.42,z-.05,z) for e in (-.3,.3)]
def pagarb(f,u0,u1,z,h=.95,d=0.,m='hitamk',jrk=.14):      # railing besi
    [cap(b,m,f.P(u0,d,z+e),f.P(u1,d,z+e),.022,.022,5) for e in (.08,h)]; [cap(b,m,f.P(u,d,z+.08),f.P(u,d,z+h),.010,.010,4) for u in np.arange(u0+.05,u1,jrk)]
def balus(f,u0,u1,z,d=0.,m='putih'): kt(f,m,u0,u1,d-.16,d+.05,z+.78,z+.92); kt(f,m,u0,u1,d-.14,d+.02,z,z+.14); [b.cyl(m,*f.P(u,d-.06,0)[:2],.065,.065,z+.14,z+.78,6) for u in np.arange(u0+.15,u1,.27)]
def pipa(f,u,z0,z1,d=.06): cap(b,'putih',f.P(u,d,z0),f.P(u,d,z1),.05,.05,6)
def tiang(f,u,d,z0,z1,r=.05,m='kayup'): b.cyl(m,*f.P(u,d,0)[:2],r,r,z0,z1,6)
def kanopi(f,u0,u1,z0,l,z1,pal,acak=.5,m='kayup',jt=2.8,tg_=True,zl=.12):      # emper seng di muka toko bertiang
    atap(f,u0,u1,0,z0,l,z1,pal,acak)
    if tg_: [tiang(f,u,l-.18,zl,z1-.06,.05,m) for u in np.linspace(u0+.12,u1-.12,max(2,round((u1-u0)/jt)+1))]
def terpal(f,u0,u1,z0,l,z1,c,n=8):      # kain terpal kendur
    P=f.P; g_=lambda s,t:-.16*math.sin(math.pi*s)*math.sin(math.pi*t); N=[(i/n,j/3) for i in range(n+1) for j in range(4)]; V=[P(u0+(u1-u0)*s,l*t,z0+(z1-z0)*t+g_(s,t)) for s,t in N]; b.add('warna',V,[(i*4+j,i*4+j+1,i*4+j+5,i*4+j+4)[::-1] for i in range(n) for j in range(3)],None,c)
def pelana(f,W,D,h,H,pal,o=.55,segi='papank',dp=.7,acak=.35,u0=0.):      # atap pelana, bubungan tegak lurus jalan: segitiga kayu menghadap jalan
    P=f.P; c=u0+W/2; a=Muka(b,*P(c,dp,0)[:2],math.atan2(f.u[1],f.u[0])+math.pi/2); zt=h+H; zb=h-H*o/(W/2)
    atap(a,0,D+dp+.5,0,zt,W/2+o,zb,pal,acak); e=Muka(b,*P(c,-D-.5,0)[:2],math.atan2(f.u[1],f.u[0])-math.pi/2); atap(e,0,D+dp+.5,0,zt,W/2+o,zb,pal,acak)
    for d,g_ in ((0.,1),(-D,-1)): V=[P(u0,d,h),P(u0+W,d,h),P(c,d,zt-.06)]; b.add(segi,V if g_>0 else V[::-1],[(0,1,2)],[[(0,0),(W,0),(W/2,H)] if g_>0 else [(W/2,H),(W,0),(0,0)]])
    for s_ in (-1,1): p,q=P(c,dp+.02,zt+.04),P(c+s_*(W/2+o),dp+.02,zb+.02); b.quad('papank',p,q,(q[0],q[1],q[2]-.2),(p[0],p[1],p[2]-.2)); b.quad('papank',(p[0],p[1],p[2]-.2),(q[0],q[1],q[2]-.2),q,p)
    cap(b,'abu',P(c,dp,zt+.02),P(c,-D-.5,zt+.02),.09,.09,6)
def pelana_s(f,u0,u1,d0,d1,h,H,pal,o=.5,acak=.35,segi='papank'):      # bubungan sejajar jalan; d1 = muka, d0 = belakang
    P=f.P; c=(d0+d1)/2; k=H/((d1-d0)/2); atap(f,u0-o,u1+o,c,h+H,d1+o,h-k*o,pal,acak); e=Muka(b,*P(0,0,0)[:2],math.atan2(f.u[1],f.u[0])+math.pi); atap(e,-u1-o,-u0+o,-c,h+H,-d0+o,h-k*o,pal,acak); cap(b,'abu',P(u0-o,c,h+H+.02),P(u1+o,c,h+H+.02),.09,.09,6)
    for u,s_ in ((u0,1),(u1,-1)): V=[P(u,d0,h),P(u,d1,h),P(u,c,h+H-.05)]; b.add(segi,V[::s_],[(0,1,2)],[[(0,0),(d1-d0,0),((d1-d0)/2,H)][::s_]])
def limas(f,u0,u1,d0,d1,h,H,pal,o=.6,acak=.3):      # atap limas empat sisi
    W,D=u1-u0+2*o,d1-d0+2*o; r=min(W,D)/2; cu,cd=(u0+u1)/2,(d0+d1)/2; a0=math.atan2(f.u[1],f.u[0])
    for k,(w,l) in enumerate(((W,D),(D,W),(W,D),(D,W))): e=Muka(b,*f.P(cu,cd,0)[:2],a0+k*math.pi/2); atap(e,-w/2,w/2,l/2-r,h+H,l/2,h,pal,acak,-max(w/2-r,.01),max(w/2-r,.01))
def motor_(f,u,d,a=0.,k=None):
    k=RS.randrange(7) if k is None else k; x,y,_=f.P(u,min(d,1.0) if d>0 else d,0); motor(JM[k][0],x,y,.17,math.atan2(f.u[1],f.u[0])+math.pi/2+a+RS.uniform(-.2,.2),JM[k][1])
def warga(f,n,u,d,hadap=1,j='bicara',z=.16):
    x,y,_=f.P(u,min(d,1.35),0)
    if not KOLAM_X.get(n): return print('habis',n)
    i=KOLAM_X[n].pop(); rg=ORANGG[i][0]; a=math.atan2(f.u[1],f.u[0])+(0 if hadap>0 else math.pi); rg.location=(x,y,z); rg.rotation_euler=(0,0,a); ORANGG[i]=(rg,j,x*.37+y*.71,(x,y,z,a),None)
PAPAN={'papan':'papank','coklat':'papanc','putihk':'papanp','hijauk':'papang'}
def deret(f,W,D,h,petak,z0=.16,dind='papank',dc=(1,1,1),pp=1.3,samping=None,lt='betonm'):
    """muka toko satu lantai: petak = [(lebar relatif, jenis, warna/isi)]; dinding samping & belakang; lantai teras sampai bibir jalan"""
    s_=samping or dind; kt(f,lt,-.1,W+.1,-D,pp,0,z0); P=f.P; q=lambda m,a,c_,e,g_:b.quad(m,a,c_,e,g_,None,dc); q(s_,P(0,-D,z0),P(0,0,z0),P(0,0,h),P(0,-D,h)); q(s_,P(W,0,z0),P(W,-D,z0),P(W,-D,h),P(W,0,h)); q(s_,P(W,-D,z0),P(0,-D,z0),P(0,-D,h),P(W,-D,h))
    T=sum(p[0] for p in petak); u=0; zt=min(h-.35,z0+2.75)
    kt(f,dind,0,W,-.14,0,zt,h,dc)
    for p in petak:
        w=p[0]*W/T; a,c,j=u+.09,u+w-.09,p[1]; x=p[2] if len(p)>2 else None; kt(f,dind,u-.0,u+.09,-.14,.02,z0,zt,dc); kt(f,dind,u+w-.09,u+w,-.14,.02,z0,zt,dc); u+=w
        if j=='lipat': lipat(f,a,c,z0,zt,x or COKLAT,-.05)
        elif j=='rol': rol(f,a,c,z0,zt-.3,x or (.55,.55,.53),-.04)
        elif j in PAPAN: kt(f,PAPAN[j],a,c,-.12,-.03,z0,zt); cap(b,'kayup',f.P(a,-.02,z0+1.),f.P(c,-.02,z0+1.),.035,.035,4)
        elif j=='buka': isi(f,a,c,z0,zt,min(3.2,D-.3),x or 'toko')
        elif j=='kaca': kt(f,'kacag',a,c,-.10,-.05,z0+.1,zt-.1); kt(f,'tirai',a,c,-.05,-.046,z0+.5,zt-.5) if x=='tirai' else 0; [kt(f,'putih',e-.04,e+.04,-.11,0,z0,zt) for e in np.linspace(a,c,max(2,round((c-a)/1.0)+1))]; [kt(f,'putih',a,c,-.11,0,e,e+.07) for e in (z0,z0+2.0,zt-.07)]
        elif j=='jendela': kt(f,dind,a,c,-.14,0,z0,zt,dc); jdl(f,(a+c)/2,min(1.5,c-a-.4),1.05,2.25)
        elif j=='pintu': kt(f,dind,a,c,-.14,0,z0,zt,dc); pintu(f,(a+c)/2,.9,z0,2.1,0,x or (.22,.12,.07))
        else: kt(f,dind,a,c,-.14,0,z0,zt,dc)
def buah(f,u0,u1,d0,d1,z=.55):      # lapak buah: peti kayu miring penuh buah
    w=.62
    for i in range(int((u1-u0)/w)):
        a=u0+i*w; c=RS.choice(((.85,.32,.04),(.72,.08,.05),(.35,.50,.08),(.88,.66,.08),(.16,.36,.06),(.55,.12,.05))); kt(f,'kayup',a+.02,a+w-.03,d0,d1,.15,z); 
        for k in range(4):
            for l in range(3): x,y,_=f.P(a+.11+k*.13,d1-.10-l*.17,0); b.cyl('warna',x,y,.066,.035,z+l*.07,z+.10+l*.07,7,tg(c,.18))
def garis(Pj,off,a,c,n=2):      # titik di garis muka bangunan: sejajar jalan Pj (larik N x 2), jarak off ke kanan arah jalan; a,c = posisi sumbu utama
    Q=Pj[:,:2]; t=np.gradient(Q,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; G=Q+np.column_stack([t[:,1],-t[:,0]])*off; k=1 if abs(Q[-1,1]-Q[0,1])>abs(Q[-1,0]-Q[0,0]) else 0; o=np.argsort(G[:,k]); r=[np.array([np.interp(v,G[o,k],G[o,j]) for j in (0,1)]) for v in (a,c)]; return r[0],r[1]
TAPAK=[]      # denah petak: rumah acak & pohon di dalamnya dihapus
def lot(Pj,off,a,c,D,celah=.12):
    p,q=garis(Pj,off,a,c); W=float(np.linalg.norm(q-p)); f=Muka(b,*p,math.atan2(*(q-p)[::-1])); TAPAK.append([f.P(u,d,0)[:2] for u,d in ((-.4,1.6),(W+.4,1.6),(W+.4,-D-.6),(-.4,-D-.6))]); return f,W-celah
JK,JD,JS,JL0,JB=JL[1][0],JL[7][0],JL[2][0],JL[0][0],JL[3][0]; OK_=7.1
# ================= DERET KANAN: seberang masjid, kiri -> kanan dilihat dari jalan (y besar -> kecil) =================
K=lambda a,c,D:lot(JK[:25],OK_,a,c,D)
f,W=K(150,139,9); deret(f,W,9,3.3,[(1,'coklat'),(1.2,'buka'),(1,'papan')],dind='papanc'); pelana_s(f,0,W,-9,0,3.3,1.7,KRT); kanopi(f,0,W,3.0,1.5,2.5,KRT)
f,W=K(138.5,130,8); deret(f,W,8,3.2,[(1.6,'buka','toko'),(1,'papan')],dind='papank'); atap(f,-.3,W+.3,-8.3,4.1,.3,3.3,KRT+PDR); kanopi(f,0,W*.98,3.05,1.7,2.45,KRT+PDR[:1],.6); papan(f,21,.4,3.6,3.2,4.0,.45)
f,W=K(129.5,121,8); deret(f,W,8,3.1,[(2,'buka','toko'),(1,'rol',(.5,.3,.27))],dind='papanp'); atap(f,-.3,W+.3,-8.3,4.0,.3,3.2,KRT); kanopi(f,-.1,W,2.95,1.8,2.35,PDR+KRT,.6); terpal(f,.3,3.4,2.9,2.1,2.3,(.62,.60,.50)); [motor_(f,u,2.0) for u in (1.2,2.4)]
f,W=K(118,112.5,8); deret(f,W,8,3.0,[(1,'buka','gantung'),(.8,'hijauk')],dind='papank'); pelana(f,W,8,3.0,1.9,KRT,.5,'papank'); kanopi(f,-.3,W,2.9,1.6,2.35,PDR+KRT); spanduk(f,3,.3,4.2,2.3,3.1,1.62)
f,W=K(112,105.5,9); deret(f,W,9,3.1,[(1,'lipat',(.42,.07,.055)),(1.2,'buka','makan'),(.6,'papan')],dind='papanp'); pelana(f,W,9,3.1,2.5,KRT,.5,'papank'); kanopi(f,-.2,W,2.95,1.7,2.4,KRT+MRH); spanduk(f,1,.1,4.6,1.95,3.0,1.72); terpal(f,1.2,4.0,2.1,2.2,1.0,(.10,.14,.34)); motor_(f,5.2,2.1); warga(f,'jual1',4.9,.6)
f,W=K(105.3,97,9); deret(f,W,9,3.2,[(.7,'tembok'),(.5,'lipat'),(1.5,'buka','plastik'),(.5,'lipat'),(.7,'tembok')],dind='warna',dc=(.58,.57,.53)); pelana(f,W,9,3.2,2.7,KRT+ABU,.55,'papanp'); kanopi(f,-.2,W,3.0,1.7,2.45,KRT+MRH); spanduk(f,2,1.9,6.3,2.3,3.2,1.72); [motor_(f,u,2.2) for u in (1.,2.1)]; kt(f,'warna',5.6,6.3,.3,.95,.16,.95,(.52,.37,.22)); kt(f,'warna',4.9,5.5,.25,.8,.16,.72,(.48,.34,.20)); warga(f,'tamu2',3.7,1.4,-1)
# rumah berpilar hijau di balik pagar putih, halaman dinaungi kanopi baja lebar
f,W=K(91,70.5,46); kt(f,'betonm',0,W,-46,1.4,0,.14); fr=Muka(b,*f.P(0,-13,0)[:2],math.atan2(f.u[1],f.u[0])); kt(fr,'warna',3,W-3,-26,0,.14,4.3,(.42,.31,.20)); kt(fr,'putih',2.6,W-2.6,-26.4,2.6,4.3,4.75); kt(fr,'limau3',2.5,W-2.5,-26.5,2.75,4.75,5.0); limas(fr,2.4,W-2.4,-26.5,2.6,5.0,4.2,((.55,.55,.52),(.60,.59,.56)),.3,.2)
for u in (3.4,7.3,W-7.3,W-3.4): x,y,_=fr.P(u,2.2,0); b.cyl('limau3',x,y,.24,.21,.5,4.0,14); b.cyl('putih',x,y,.34,.28,.14,.5,14); b.cyl('putih',x,y,.24,.36,4.0,4.3,14)
for c in (5.3,W-5.3): jdl(fr,c,1.7,1.1,2.9,0,bagi=3); kt(fr,'putih',c-1.15,c+1.15,0,.16,3.02,3.2)
pintu(fr,W/2,1.7,.14,2.7,0,(.80,.79,.76))
kz=5.7; atap(f,-1.,W+1,-11.5,kz+.9,.9,kz,PDR,.25)
for d in (.4,-11.): [tiang(f,u,d,.14,kz+(.0 if d>0 else .85),.085,'abu') for u in np.linspace(.3,W-.3,4)]; [cap(b,'abu',f.P(0,d,kz+e+(0 if d>0 else .85)),f.P(W,d,kz+e+(0 if d>0 else .85)),.045,.045,5) for e in (-.1,-.75)]; N=14; [cap(b,'abu',f.P(W*i/N,d,kz+(-.75 if i%2 else -.1)+(0 if d>0 else .85)),f.P(W*(i+1)/N,d,kz+(-.1 if i%2 else -.75)+(0 if d>0 else .85)),.03,.03,4) for i in range(N)]
for i in range(16): u=i*W/16; kt(f,'putih',u+.03,u+W/16-.03,1.0,1.05,.16,.75); [cap(b,'putih',f.P(x,1.02,.75),f.P(x,1.02,1.95),.014,.014,4) for x in np.arange(u+.08,u+W/16,.13)]; cap(b,'putih',f.P(u,1.02,1.95),f.P(u+W/16,1.02,1.95),.025,.025,4); tiang(f,u+.01,1.02,.1,2.0,.035,'putih')
for u,c in ((6,'mpv'),(12.5,'suv')): x,y,_=f.P(u,-5.5,0); put_car(x,y,math.atan2(f.u[1],f.u[0])-math.pi/2,.15,c,(.055,.055,.06) if c=='mpv' else (.10,.14,.22))
# bangunan bata setengah jadi beratap biru
f,W=K(69.5,61.5,12); kt(f,'betonm',0,W,-12,1.3,0,.16); kt(f,'warna',0,W,-12,0,.16,3.7,(.40,.24,.17)); [kt(f,'betonm',u,u+.3,-12.02,.05,.16,3.9) for u in (0,W/2-.15,W-.3)]; kt(f,'betonm',0,W,-12.02,.05,3.5,3.9); rol(f,.4,W/2-.3,.16,2.9,(.05,.10,.36),.03); kt(f,'hitamk',W/2+.3,W-.4,.02,.03,.16,3.0); atap(f,-.4,W+.4,-12.4,4.7,.8,4.05,BRU,.3); kt(f,'merahb',-.4,W+.4,.75,.82,3.95,4.15)
# warung kayu panjang beratap seng karat bertingkat tiga
f,W=K(61,44.5,11); deret(f,W,11,2.75,[(1.1,'buka','makan'),(1.,'buka','toko'),(1.1,'coklat'),(.45,'hijauk'),(.8,'coklat'),(.9,'hijauk'),(1,'papan')],dind='papanc'); atap(f,-.3,W+.3,-7.5,4.55,-3.6,3.75,KRT,.25); atap(f,-.3,W+.3,-3.7,3.65,-.6,3.1,KRT+PDR[:1],.3); atap(f,-.3,W+.3,-.7,3.0,1.5,2.45,KRT+PDR,.55); g_=Muka(b,*f.P(0,0,0)[:2],math.atan2(f.u[1],f.u[0])+math.pi); atap(g_,-W-.3,.3,7.5,4.55,11.3,3.0,KRT,.25); [b.add('papank',[f.P(u,-7.5,4.5),f.P(u,0,2.75),f.P(u,-11,2.75)][::s_],[(0,1,2)],[[(0,2),(7.5,0),(-3.5,0)][::s_]]) for u,s_ in ((0,-1),(W,1))]
[tiang(f,u,1.35,.1,2.42) for u in np.linspace(.1,W-.1,7)]; b.add('terpalb' if 0 else 'warna',[f.P(0,1.56,2.42),f.P(W*.42,1.56,2.42),f.P(W*.42,1.62,1.95),f.P(0,1.62,1.9)],[(3,2,1,0)],None,(.74,.74,.72)); kt(f,'catbiru',.3,2.9,.35,.9,.16,.95); motor_(f,9.2,2.1,0,3); motor_(f,10.4,2.1); warga(f,'ngopi2',2.2,1.35,-1,'bicara'); warga(f,'ngopi1',1.5,-.4)
# rumah kayu dua lantai berdinding hijau + lapak beterpal
f,W=K(44,32,10); deret(f,W,10,2.9,[(1,'buka','makan'),(1,'hijauk'),(1.2,'papan'),(.8,'papan')],dind='papank'); kt(f,'papank',.0,W*.58,-10,-1.2,2.9,5.7); f2=Muka(b,*f.P(0,-1.2,0)[:2],math.atan2(f.u[1],f.u[0])); jdl(f2,2,1.1,3.8,4.9,mr='papang'); jdl(f2,4.8,1.1,3.8,4.9,mr='papang'); kt(f2,'papang',0,W*.58,0,.05,3.0,3.5); pelana_s(f,0,W*.58,-10,-1.2,5.7,1.6,KRT+ABU); atap(f,W*.58,W+.3,-10.3,4.0,.2,3.0,KRT+PDR,.5); atap(f,-.2,W*.6,-1.2,3.4,1.4,2.55,PDR,.4); terpal(f,W*.5,W,2.9,2.0,2.2,(.10,.22,.48)); [tiang(f,u,1.8,.1,2.3) for u in (.3,W*.5,W*.75,W-.1)]; kt(f,'abu',1.,4.4,.4,1.2,.16,.95); motor_(f,7.,2.0)
# Apotek Mitra Medika: muka putih berkaca & gorden kuning, atap depan biru muda
f,W=K(31,12.8,9); deret(f,W,9,3.1,[(.5,'pintu',(.78,.78,.75)),(1.5,'kaca','tirai'),(.9,'kaca','tirai'),(1.1,'kaca','tirai'),(.9,'kaca','tirai'),(1.2,'kaca','tirai'),(.5,'pintu',(.78,.78,.75))],dind='warna',dc=(.72,.72,.69),lt='ubint'); atap(f,-.3,W+.3,-.6,4.3,1.3,2.95,BRU,.06); pelana_s(f,0,W,-9,-.5,3.3,1.7,ABU+KRT[:1],.3); papan(f,5,8.6,12.4,2.35,3.05,.5,.08,(.7,.7,.7))
for u in (3.2,13.6): kt(f,'kayup',u-.95,u+.95,.35,.75,.55,.60); kt(f,'kayup',u-.95,u+.95,.30,.35,.62,1.05); [kt(f,'kayup',u+e-.03,u+e+.03,.35,.72,.16,.55) for e in (-.85,.85)]
warga(f,'tamu1',11.5,1.0,-1); [motor_(f,u,2.1) for u in (5.5,6.6,15.8)]
# toko kayu tua + gerobak es segar
f,W=K(12.3,5.6,5); deret(f,W,5,3.0,[(.9,'rol',(.52,.51,.48)),(1.5,'putihk'),(.5,'pintu',(.25,.07,.05))],dind='papanp',lt='ubint'); atap(f,-.3,W+.3,-2.6,4.6,.9,2.75,PDR+KRT[:2],.5); g_=Muka(b,*f.P(0,0,0)[:2],math.atan2(f.u[1],f.u[0])+math.pi); atap(g_,-W-.3,.3,2.6,4.6,5.3,3.4,PDR+KRT,.4); kt(f,'warna',4.0,5.9,.45,1.05,.16,.95,(.75,.72,.68)); spanduk(f,14,4.02,5.88,.24,.9,1.06,0,2,0); warga(f,'jual2',4.6,.15)
# ruko beton tua dua lantai berbalkon pilar bubut
f,W=K(3.4,-6.2,5.2); deret(f,W,5.2,3.3,[(1,'rol',(.60,.60,.57)),(1,'rol',(.56,.56,.54))],dind='atapbeton',lt='ubinm'); kt(f,'atapbeton',0,W,-5.2,-1.9,3.3,6.5); kt(f,'limau3',-.1,W+.1,-.3,.35,3.1,3.75); kt(f,'atapbeton',-.15,W+.15,-2,.45,3.75,3.9); balus(f,0,W,3.9,.35,'atapbeton'); f2=Muka(b,*f.P(0,-1.9,0)[:2],math.atan2(f.u[1],f.u[0])); [jdl(f2,u,1.3,4.6,5.8,mr='kayup') for u in (1.8,W-1.8)]; pintu(f2,W/2,.9,3.9,2.05); kt(f,'atapbeton',-.2,W+.2,-5.4,-.9,6.5,6.7); atap(f,-.1,W+.1,0,2.95,1.5,2.6,BRU[:1]+PDR,.5)
# ---- Sahabat Fit Club (gym, lantai atas) & Sahabat Pets (lantai bawah): gedung putih berlis cokelat tepat di depan lorong gapura keluar, halaman berkanopi baja ----
CK=(.17,.115,.095); PT=(.74,.73,.70); BG=(.50,.475,.44); BB=(.03,.03,.035)
def treadmill(f,u,d,z): kt(f,'warna',u-.38,u+.38,d-.85,d+.85,z,z+.17,BB); kt(f,'warna',u-.27,u+.27,d-.8,d+.6,z+.17,z+.19,(.09,.09,.1)); [cap(b,'perak',f.P(u+e,d+.65,z+.1),f.P(u+e,d+.85,z+1.3),.035,.035,6) for e in (-.36,.36)]; kt(f,'warna',u-.42,u+.42,d+.72,d+.92,z+1.2,z+1.5,BB); kt(f,'lampuk',u-.16,u+.16,d+.70,d+.72,z+1.28,z+1.44); [cap(b,'hitamk',f.P(u+e,d+.75,z+1.05),f.P(u+e,d+.15,z+1.0),.025,.025,5) for e in (-.36,.36)]
def spin(f,u,d,z,c=(.55,.05,.05)):      # sepeda statis
    [kt(f,'warna',u-.26,u+.26,d+e-.04,d+e+.04,z,z+.07,BB) for e in (-.5,.5)]; cap(b,'hitamk',f.P(u,d-.5,z+.06),f.P(u,d+.5,z+.06),.035,.035,6); P=f.P; C=P(u,d+.34,z+.33); t=np.linspace(0,6.283,19)[:-1]; n=f.P(u+1,0,0); ux,uy=f.u[0],f.u[1]
    for s_ in (-.03,.03): V=[P(u+s_,d+.34+.24*math.cos(a),z+.33+.24*math.sin(a)) for a in t]; b.add('warna',V if s_<0 else V[::-1],[tuple(range(18))],None,c)
    for (d0,z0_),(d1,z1_) in (((.34,.33),(.42,1.02)),((.34,.33),(-.2,.45)),((-.45,.08),(-.22,.85)),((-.2,.45),(.34,.8))): cap(b,'perak',P(u,d+d0,z+z0_),P(u,d+d1,z+z1_),.035,.035,6)
    kt(f,'warna',u-.09,u+.09,d-.36,d-.10,z+.85,z+.92,BB); cap(b,'hitamk',P(u-.22,d+.48,z+1.06),P(u+.22,d+.48,z+1.06),.022,.022,5)
def rakbeban(f,u0,u1,d,z):      # rak dumbel tiga tingkat
    for k in range(3):
        y=z+.25+k*.38; e=d-.10*k; kt(f,'warna',u0,u1,e-.16,e+.16,y-.05,y,BB)
        for u in np.arange(u0+.14,u1-.08,.24): [b.cyl('hitamk',*f.P(u,e+g_,0)[:2],.075,.075,y+.01,y+.15,8) for g_ in (-.10,.10)]; cap(b,'perak',f.P(u,e-.10,y+.08),f.P(u,e+.10,y+.08),.02,.02,5)
    [kt(f,'warna',u-.04,u+.04,d-.35,d+.16,z,z+1.15,BB) for u in (u0,u1)]
def bangku(f,u,d,z):      # bangku bench press + barbel berkeping warna
    kt(f,'warna',u-.15,u+.15,d-.6,d+.6,z+.40,z+.50,(.45,.04,.04)); [kt(f,'warna',u-.2,u+.2,d+e-.04,d+e+.04,z,z+.40,BB) for e in (-.45,.45)]; [cap(b,'hitamk',f.P(u+e,d-.5,z),f.P(u+e,d-.5,z+1.1),.035,.035,6) for e in (-.45,.45)]; cap(b,'perak',f.P(u-.95,d-.46,z+1.08),f.P(u+.95,d-.46,z+1.08),.016,.016,6)
    for e,r_,c in ((-.80,.22,(.5,.04,.04)),(-.72,.17,(.05,.12,.42)),(.80,.22,(.5,.04,.04)),(.72,.17,(.05,.12,.42))): cap(b,'hitamk',f.P(u+e-.025,d-.46,z+1.08),f.P(u+e+.025,d-.46,z+1.08),r_,r_,16)
def gym():
    f=Muka(b,62.6,-11.4,-.11); W,D=11.6,19.; P=f.P; d0=lambda m,*a,**k:kt(f,m,*a,**k); TAPAK.append([P(u,d,0)[:2] for u,d in ((-.3,12.6),(W+.8,12.6),(W+.8,-D-.5),(-.3,-D-.5))]); Z1,Z2,Z3=.55,4.35,7.75; ZA=11.15
    d0('betonm',-.3,W+.7,0,13.2,0,.13); [d0('betonm',0,W,0,.95-.3*k,.13+.14*k,.27+.14*k) for k in range(3)]; d0('betonm',0,W,-D,0,0,Z1)
    # lantai bawah: pintu lipat merah terbuka, gudang pakan & toko
    d0('warna',0,W,-D,-4.2,Z1,Z2,PT); w=(W-1.5)/3; f1=Muka(b,*P(0,0,0)[:2],-.11)
    for k in range(4): d0('warna',k*w-(0 if k==0 else .17),k*w+(.34 if k==0 else .17),-4.2,.03,Z1,Z2,(.055,.048,.048))
    d0('warna',0,W,-4.2,0,3.55,Z2,PT); d0('warna',3*w,W,-4.2,0,Z1,3.6,BG)
    for k in range(3):
        a,c=k*w+.34,(k+1)*w-.17; isi(Muka(b,*P(0,-.1,0)[:2],-.11),a,c,Z1,3.5,3.9,'toko','ubinm')
        for e0,e1 in ((a,a+.55),(c-.55,c)): lipat(f,e0,e1,Z1,3.4,(.62,.05,.03),.02)
        if k==0: d0('kacag',a+.6,c-.6,-.35,-.30,Z1,3.3); [d0('perak',u-.03,u+.03,-.37,-.27,Z1,3.3) for u in (a+.6,(a+c)/2,c-.6)]
        else:
            for i in range(9): u,z=a+.7+RS.random()*(c-a-1.6),Z1+.0; h=RS.uniform(.25,.5); d0('warna',u,u+RS.uniform(.3,.5),-1.7-RS.random(),-1.2,z+(i%3)*.33,z+(i%3)*.33+.32,RS.choice(((.50,.36,.21),(.55,.41,.25),(.75,.72,.65),(.80,.62,.1))))
    # lantai dua: jendela, kisi kayu cokelat di depan tangga
    d0('warna',-.06,W+.06,-D-.05,.35,Z2-.22,Z2+.25,CK,bawah=True); d0('warna',0,W,-D,-1.0,Z2,Z3,PT); f2=Muka(b,*P(0,-1.,0)[:2],-.11); [jdl(f2,u,1.5,Z2+1.05,Z2+2.35,mr='warna',wr=CK,bagi=2) for u in (1.9,4.6)]; [d0('warna',u-.19,u+.19,-.4,.0,Z2,Z3,CK) for u in (.2,3.3,6.4)]
    [d0('warna',u,u+.07,-.16,-.02,Z2+.2,Z3-.1,(.24,.165,.13)) for u in np.arange(6.9,9.9,.19)]; pagarb(f,.3,6.6,Z2+.2,.9,-.05,'abu',.16)
    # menara tangga di kanan: panel putih berukir & perisai Dayak, puncak krem dengan dua lubang angin
    d0('warna',10.,W,-2.6,.12,Z2-.2,9.25,PT); d0('warna',10.,W,-2.6,.12,9.25,ZA+.4,BG); c=(10.+W)/2
    for z in (9.75,10.4): d0('putih',c-.48,c+.48,.10,.17,z-.06,z+.48); d0('warna',c-.39,c+.39,.12,.175,z+.02,z+.40,(.06,.06,.07))
    G=[(c,5.25),(c+.30,5.6),(c+.30,7.65),(c,8.0),(c-.30,7.65),(c-.30,5.6)]; f.poli('warna',G,.16); f.poli('hitamk',G,.165); f.poli('hijau',[(c+(x-c)*.84,6.62+(z-6.62)*.93) for x,z in G],.18); f.poli('warna',[(c-.055,5.5),(c+.055,5.5),(c+.055,7.75),(c-.055,7.75)],.19,) if 0 else d0('merahb',c-.05,c+.05,.17,.20,5.45,7.8)
    for z in (5.95,6.62,7.3):
        for s_ in (-1,1): f.bingkai('emas',[(c+s_*.16+.07*math.cos(a),z+.14*math.sin(a)) for a in np.linspace(0,6.283,13)[:-1]],[(c+s_*.16+.11*math.cos(a),z+.19*math.sin(a)) for a in np.linspace(0,6.283,13)[:-1]],.17,.20)
    d0('emas',c-.24,c+.24,.17,.205,6.56,6.68); [f.poli('abu',[(c+s_*.78,9.2),(c+s_*.35,9.2),(c+s_*.55,8.98),(c+s_*.78,8.7)][::s_],.135) for s_ in (-1,1)]
    # lantai tiga = gym: balkon depan & samping, ruang terang terbuka berisi alat, atap datar berlis cokelat
    d0('warna',-.06,W+.06,-D-.05,.35,Z3-.25,Z3+.02,CK,bawah=True); d0('putih',-.08,W-1.5,-D*.72,.40,Z3+.02,Z3+.34); z=Z3+.34; d0('ubinm',0,W,-D,.3,Z3+.3,z)
    d0('warna',1.3,W-1.3,-D+.2,-9.2,z,ZA,PT); d0('warna',0,W,-D,-D*.72,z,ZA,PT); d0('putih',-.1,W+.1,-D-.1,.45,ZA-.08,ZA,(1,1,1),True); d0('warna',-.16,W+.16,-D-.16,.52,ZA,ZA+.72,CK)
    for u in (1.3,W-1.3): d0('warna',u-.10,u+.10,-9.3,-2.9,z,ZA,PT)      # dinding samping ruang gym
    d0('warna',1.2,W-1.2,-9.25,-9.15,z,ZA,(.62,.61,.58)); d0('kacab',1.7,W-1.7,-9.14,-9.10,z+.3,z+2.3); [d0('lampug',u-.7,u+.7,d-.12,d+.12,ZA-.2,ZA-.12,bawah=True) for u in (3.2,6.0,8.6) for d in (-3.9,-5.6,-7.4)]; d0('merahb',1.45,W-1.45,-9.14,-9.09,z+2.45,z+2.6)
    for k,u in enumerate((1.4,4.2,7.2,W-1.5)): d0('warna',u-.12,u+.12,-3.1,-2.85,z,ZA,CK)
    d0('warna',1.3,W-1.3,-3.05,-2.9,z+2.45,ZA,PT); d0('kacag',7.35,W-1.65,-3.,-2.95,z,z+2.4)
    for u in (.14,3.35,6.6,9.85): d0('warna',u-.16,u+.16,-.1,.24,z-.3,ZA,CK)
    [d0('warna',e,e+.28,d-.14,d+.14,z-.3,ZA,CK) for d in (-4.4,-9.,-13.4) for e in (0,W-.28)]
    for u0,u1 in ((.3,3.2),(3.5,6.45),(6.75,9.7)):
        [cap(b,'hitamk',P(u0,.16,z+h),P(u1,.16,z+h),.02,.02,5) for h in (.08,.25,.42,.59,.76,.95)]; [d0('hitamk',u-.02,u+.02,.14,.18,z,z+.95) for u in np.arange(u0,u1+.1,(u1-u0)/4)]; [d0('hitamk',u0+(u1-u0)*t-.16,u0+(u1-u0)*t+.16,.14,.18,z+.3,z+.34) for t in (.375,.625)]
    for e,sg in ((.10,-1),(W-.10,1)):
        [cap(b,'hitamk',P(e,.1,z+h),P(e,-D*.70,z+h),.02,.02,5) for h in (.08,.3,.52,.74,.95)]; [cap(b,'hitamk',P(e,d,z),P(e,d,z+.95),.018,.018,4) for d in np.arange(-D*.70,.1,.8)]
        fs=Muka(b,*P(1.2 if sg<0 else W-1.2,0,0)[:2],-.11+sg*math.pi/2); [jdl(fs,-sg*q if sg<0 else -q,1.5,z+.75,z+2.2,mr='hitamk',mk='kacab') for q in (-0,)] if 0 else None
        for d in (-4.9,-7.4): d0('hitamk',(1.14 if sg<0 else W-1.24),(1.24 if sg<0 else W-1.14),d-.85,d+.85,z+.7,z+2.35); d0('kacab',(1.11 if sg<0 else W-1.26),(1.26 if sg<0 else W-1.11),d-.77,d+.77,z+.78,z+2.27)
        fw=Muka(b,*P(0 if sg<0 else W,0,0)[:2],-.11+sg*math.pi/2)      # muka samping: u searah (kanan = menjauh dari jalan bila sg>0)
        for d in (-5.5,-9.,-12.6,-16.): u=(-d if sg>0 else d); jdl(fw,u,1.4,Z2+1.,Z2+2.3,mr='warna',wr=CK); (ac(fw,u+1.3,Z2+1.5) if int(d)%2 else pipa(fw,u+1.4,.6,Z3-.3))
    for u in (1.0,2.1,4.3,5.4,7.6,8.7): spin(f,u,-1.35,z,RS.choice(((.55,.05,.05),(.62,.50,.04),(.05,.2,.5))))
    [treadmill(f,u,-4.4,z) for u in (2.1,3.2,4.9,6.)]; rakbeban(f,1.7,5.2,-8.8,z); bangku(f,6.6,-7.2,z); bangku(f,8.8,-7.2,z); bangku(f,3.4,-6.6,z)
    for n_,u,d in (('tamu1',3.9,-5.4),('ngopi1',6.5,-1.2)): warga(f,n_,u,d,1,'bicara',z)
    limas(f,1.6,W-1.6,-D+1.6,-1.6,ZA+.72,1.9,((.60,.60,.58),(.66,.65,.62)),.4,.1); b.cyl('warna',*P(W-2.2,-D+2.2,0)[:2],.55,.55,ZA+.7,ZA+2.3,14,(.62,.27,.18))
    papan(f,24,3.5,7.3,ZA-.35,ZA+.95,.78,.2,(.05,.05,.05))
    # kanopi baja hitam di atas halaman, tiang rangka, papan & spanduk Sahabat Pets
    atap(f,-.2,W+.7,1.0,4.95,12.8,4.35,ABU,.1)
    for d in (4.5,8.6,12.5):
        h=5.0-d*.047; [cap(b,'hitamk',P(-.1,d,h-e),P(W+.6,d,h-e),.05,.05,5) for e in (.22,.72)]; N=16; [cap(b,'hitamk',P(-.1+(W+.7)*i/N,d,h-(.22 if i%2 else .72)),P(-.1+(W+.7)*(i+1)/N,d,h-(.72 if i%2 else .22)),.028,.028,4) for i in range(N)]
    for u in (.1,W*.55,W+.45): [(tiang(f,u+e,d,.1,4.3,.05,'hitamk')) for d in (4.5,12.5) for e in (-.17,.17)]; [cap(b,'hitamk',P(u-.17,12.5,.3+k*.5),P(u+.17,12.5,.3+k*.5),.03,.03,4) for k in range(8)]
    papan(Muka(b,*P(0,9.4,0)[:2],-.11),6,8.4,W+.5,4.95,6.7,0,.18,(.16,.30,.40)); [tiang(f,u,9.2,4.3,5.,.05,'hitamk') for u in (8.8,W+.1)]; spanduk(Muka(b,*P(0,12.72,0)[:2],-.11),26,7.7,W-.3,2.95,4.0,.02)
    d0('warna',W+.55,W+.72,0,12.2,.1,2.35,(.47,.455,.43)); [d0('warna',W+.5,W+.77,d-.1,d+.1,.1,2.45,(.42,.41,.39)) for d in np.arange(.2,12.3,3)]
    for i in range(7): d0('kuningcat' if i%2 else 'hitamk',W-.9+i*.18,W-.9+i*.18+.18,8.,8.05,.25,.95)
    for u,a in ((1.5,.2),(2.6,.1),(3.8,-.1),(6.9,0),(7.9,.15),(9.0,-.1),(10.2,.1)): x,y,_=P(u,5.2+RS.uniform(-.6,1.2),0); k=RS.randrange(7); motor(JM[k][0],x,y,.15,-.11+math.pi/2+a,JM[k][1])
    for n_,u,d,h in (('tamu3',5.2,7.2,-1),('tamu2',4.3,6.9,1)): x,y,_=P(u,d,0); warga(Muka(b,x,y,-.11),n_,0,0,h)
    cap(b,'kayup',P(W+.2,13.,.1),P(W+.9,13.,4.6),.035,.035,5)      # umbul-umbul merah putih
    for k in range(6): a,c=P(W+.25+k*.11,13.02,1.9+k*.45),P(W+.32+k*.11,13.02,2.3+k*.45); q=f.P(W+1.0+k*.05,13.1,2.05+k*.45); b.add('merahb' if k%2==0 else 'putih',[a,q,c],[(0,1,2)]); b.add('merahb' if k%2==0 else 'putih',[c,q,a],[(0,1,2)])
gym()
# ruko tua dua lantai krem-hijau berlisplang putih bermotif merah, atap genteng hitam
f,W=K(-6.9,-14.8,5.6); deret(f,W,5.6,3.3,[(1,'lipat',(.16,.17,.19)),(1,'buka','etalase'),(1,'lipat',(.16,.17,.19))],dind='warna',dc=(.42,.42,.26)); kt(f,'warna',0,W,-5.6,-1.2,3.3,6.4,(.40,.41,.24)); kt(f,'putih',-.3,W+.3,-1.3,1.1,3.2,3.45,(1,1,1),True); kt(f,'putih',-.4,W+.4,-1.3,1.15,6.1,7.25); f2=Muka(b,*f.P(0,-1.2,0)[:2],math.atan2(f.u[1],f.u[0])); [jdl(f2,u,1.7,4.1,5.7,bagi=3,mr='papanc') for u in (1.6,4.1,6.6)]; balus(f,0,W,3.45,.95)
for u in np.arange(.2,W-.2,1.3): f.bingkai('merahb',[(u+.5+.30*math.cos(a),6.68+.16*math.sin(a)) for a in np.linspace(0,6.283,15)[:-1]],[(u+.5+.40*math.cos(a),6.68+.24*math.sin(a)) for a in np.linspace(0,6.283,15)[:-1]],1.15,1.17); f.poli('merahb',[(u+1.0,6.68),(u+1.13,6.5),(u+1.26,6.68),(u+1.13,6.86)],1.17)
for s_,o in ((0,-1),(W,1)): fs=Muka(b,*f.P(s_,0,0)[:2],math.atan2(f.u[1],f.u[0])+o*math.pi/2); [jdl(fs,o*2.9 if 0 else (2.9 if o>0 else -2.9),1.6,4.1,5.7,bagi=3,mr='papanc')]
limas(f,0,W,-5.6,.9,7.1,1.9,((.085,.08,.08),(.11,.10,.10),(.07,.065,.065)),.8,.3); [motor_(f,u,2.1) for u in (2.,3.2)]
# warung kayu pojok: atap pelana seng karat, spanduk lontong sayur
f,W=K(-15.2,-25.,5.8); deret(f,W,5.8,2.9,[(1,'buka','makan'),(.5,'papan'),(1,'buka','toko')],dind='papank'); pelana_s(f,0,W,-5.8,0,3.0,1.9,KRT+MRH[:1],.4,.6); kanopi(f,-.3,W+.3,2.85,1.9,2.3,KRT+PDR[:1],.7); spanduk(f,27,.2,5.4,2.0,2.85,1.95); fs=Muka(b,*f.P(W,0,0)[:2],math.atan2(f.u[1],f.u[0])+math.pi/2); kanopi(fs,.2,5.6,2.7,1.5,2.2,KRT+MRH[:1],.7); spanduk(fs,27,.5,4.6,1.6,2.25,1.55); kt(fs,'seng_r',.3,5.2,.7,.78,.15,1.05,(.45,.45,.44)); warga(f,'jual1',2.2,.4); warga(f,'tamu1',3.1,1.5,-1); x,y,_=fs.P(3.2,2.2,0); gerobak(x-.2,y-.5,0.,'biru','putih') if 0 else None
# ================= JALAN LURUS DI DEPAN GAPURA =================
U=lambda a,c,D:lot(JD[:14],-6.1,a,c,D)      # sisi utara (kiri dari arah kamera): menghadap y negatif
S=lambda a,c,D:lot(JD[:14],6.1,a,c,D)
f,W=U(75.4,81.5,10); kt(f,'betonm',0,W,-10,1.3,0,.14); kt(f,'atapbeton',0,W,-.2,0,.1,2.2); kt(f,'warna',.5,W-.5,-10,-3,.1,3.2,(.52,.49,.44)); pelana_s(f,.5,W-.5,-10,-3,3.2,1.5,PDR); [b.cyl('kuningcat',*f.P(1+i*.34,.5,0)[:2],.14,.14,.14,.55,8) for i in range(0)]
f,W=U(82,95.5,11); deret(f,W,11,3.1,[(1,'rol',(.45,.43,.40)),(1,'coklat'),(1,'rol',(.45,.43,.40)),(1,'coklat'),(1,'buka','toko')],dind='papanc'); pelana_s(f,0,W,-11,0,3.1,2.0,MRH,.5,.2); kanopi(f,-.2,W+.2,3.0,1.8,2.4,MRH+KRT,.25); motor_(f,11,2.1)
f,W=U(96,104.5,10); deret(f,W,10,3.1,[(1,'buka','makan'),(1,'papan')],dind='papanc'); limas(f,0,W,-10,0,3.3,2.3,KRT+MRH,.6); terpal(f,0,4.6,2.9,1.9,2.2,(.76,.75,.71)); spanduk(f,7,4.5,8.,2.1,2.95,1.5); kanopi(f,-.1,W,3.0,1.5,2.5,KRT); warga(f,'jual2',2.2,1.9,-1); motor_(f,6.5,2.2)
f,W=U(105,115,9); deret(f,W,9,3.1,[(.8,'papan'),(.8,'coklat'),(1.2,'buka','toko')],dind='warna',dc=(.62,.52,.20)); pelana(f,W,9,3.1,2.2,KRT); kanopi(f,0,W,2.95,1.7,2.4,PDR+KRT); spanduk(f,12,4.6,9.4,2.25,3.,1.72)
for a,c,i_ in ((116,126,8),(127,138,20),(139,151,13),(152,163,21)): f,W=U(a,c,10); deret(f,W,10,3.2,[(1,RS.choice(('lipat','rol','papan'))),(1.2,'buka'),(1,RS.choice(('coklat','lipat','rol')))],dind=RS.choice(('papank','papanc','papanp'))); (pelana if i_%2 else lambda f,W,D,h,H,p:limas(f,0,W,-D,0,h+.1,H,p))(f,W,10,3.2,2.2,KRT+MRH); kanopi(f,0,W,3.0,1.6,2.4,KRT+PDR); spanduk(f,i_,1,5.4,2.3,3.05,1.62); motor_(f,7,2.1)
# sisi selatan: ruko beton tua merah muda & biru di pojok (sisi jalan masjid = dinding beton polos berbekas air), Garment 21 hitam-krem, kios iPhone, pohon besar
BR=(.085,.18,.38); PK=(.66,.34,.32)
f,W=S(64.6,55.3,15.6); a0=math.atan2(f.u[1],f.u[0]); h=W/2; kt(f,'ubinm',0,W,-15.6,1.3,0,.16); f0=Muka(b,*f.P(0,-1.6,0)[:2],a0)
for u0,u1,c,cl in ((0,h,(.60,.64,.66),BR),(h,W,PK,(.035,.075,.22))):
    kt(f,'warna',u0,u1,-15.6,-.2,2.95,3.7,c); [kt(f,'warna',u,u+.16,-2,.02,.16,3.6,c) for u in (u0,u1-.16)]; kt(f,'atapbeton',u0,u1,-15.6,-.9 if u0==0 else -4.1,.16,3.6); (lipat(f,u0+.18,u1-.18,.16,2.95,cl,-.08) if u0==0 else [lipat(f,x0,x1,.16,2.95,cl,-.06) for x0,x1 in ((u0+.18,u0+.72),(u1-.72,u1-.18))]); (kt(f,'hitamk',u0+.1,u1-.1,-.18,.0,2.9,3.02) if u0 else 0); [kt(f,'hitamk',u-.13,u+.13,-.2,-.19+.02,3.2,3.45) for u in np.arange(u0+.5,u1-.2,.85)]
kt(f,'warna',-.1,h,-1.6,1.2,3.6,3.85,BR,True); kt(f,'putih',-.1,h,-1.6,1.15,3.85,4.1); kt(f,'hijaub',h,W+.1,-1.6,1.2,3.6,4.1); kt(f,'atapbeton',0,W,-15.6,-1.6,3.7,7.6); kt(f0,'warna',0,h,0,.03,4.1,7.3,(.50,.53,.54)); [pintu(f0,u,1.3,4.1,2.15,.03,(.06,.17,.46)) for u in (1.5,3.6)]; pagarb(f,0,h,4.1,.95,1.05,'perak'); kt(f,'putih',-.15,h,-1.6,1.3,7.2,7.45,(1,1,1),True); kt(f,'warna',-.2,h,-1.6,1.4,7.45,7.7,BR); kt(f,'putih',h+.05,W-.05,1.05,1.12,4.3,7.6); kt(f,'hijaub',h,W,.85,1.0,4.1,4.9); [tiang(f,u,1.,3.7,7.7,.04,'hitamk') for u in (h+.1,W-.1)]; kt(f,'atapbeton',-.1,W+.1,-15.7,-1.5,7.6,7.85)
for u in (.3,h,W-.3): [cap(b,'hitamk',f.P(u+e,d,7.8),f.P(u+e*1.3,d,8.7),.014,.014,4) for d in (-3,-9,-15.2) for e in (-.1,.05)]
fs=Muka(b,*f.P(W,0,0)[:2],a0+math.pi/2)      # dinding sisi jalan masjid: rangka kolom-balok, plester putih kusam di bawah, abu di atas
for k in range(3): u=-15.6+k*5.2; kt(fs,'atapbeton',15.6+u+.2,15.6+u+5.0,-.02,.04,.2,3.3) ; kt(fs,'betonm',15.6+u+.2,15.6+u+5.0,-.02,.03,4.0,7.5); kt(fs,'atapbeton',15.6+u-.15,15.6+u+.2,-.02,.10,0,7.7)
kt(fs,'atapbeton',0,15.6,-.02,.10,3.3,4.0)
# toko baju muslim (petak merah muda): pintu lipat terbuka, gamis tergantung, manekin berhijab, papan besar di muka lantai dua
GM=((.27,.075,.11),(.045,.10,.19),(.15,.19,.11),(.34,.23,.13),(.04,.04,.045),(.36,.18,.20),(.46,.43,.37),(.09,.16,.17),(.24,.13,.24)); HJ=((.50,.34,.29),(.40,.45,.50),(.50,.45,.34),(.18,.21,.16),(.56,.53,.49))
def gamis(f,u,d,z,c,l=1.25,w=.24): V=[f.P(u-w*.55,d,z),f.P(u-w*1.3,d+.02,z-.50),f.P(u-w*1.05,d+.02,z-.55),f.P(u-w*.50,d+.03,z-.25),f.P(u-w*1.15,d+.05,z-l),f.P(u+w*1.15,d+.05,z-l),f.P(u+w*.50,d+.03,z-.25),f.P(u+w*1.05,d+.02,z-.55),f.P(u+w*1.3,d+.02,z-.50),f.P(u+w*.55,d,z)]; b.add('warna',V,[(0,1,2,3),(0,3,6,9),(3,4,5,6),(9,6,7,8)],None,tg(c,.08)); cap(b,'perak',f.P(u,d,z),f.P(u,d,z+.12),.008,.008,4)
def manekin(f,u,d,z,c,h):
    x,y,_=f.P(u,d,0); b.cyl('hitamk',x,y,.19,.19,z,z+.03,14)
    for L_,w in (((.26,.05),(.235,.25),(.185,.60),(.135,.96),(.15,1.10),(.165,1.24),(.10,1.34)),c),(((.215,1.04),(.20,1.16),(.165,1.28),(.115,1.38),(.105,1.45),(.118,1.53),(.114,1.61),(.088,1.68),(.045,1.72),(.0,1.73)),h):
        for (r0,z0),(r1,z1) in zip(L_,L_[1:]): b.cyl('warna',x,y,r0,r1,z+z0,z+z1,18,w)
    q=[f.P(u+.060*math.cos(t),d+.118+.004*math.cos(2*t),z+1.55+.085*math.sin(t)) for t in np.linspace(0,6.283,17)[:-1]]; b.add('warna',q,[tuple(range(16))],None,(.55,.40,.31))
    for s_ in (-1,1): x,y,_=f.P(u+s_*.185,d+.02,0); b.cyl('warna',x,y,.050,.045,z+.66,z+1.20,10,tuple(v*.9 for v in c))
fb=Muka(b,*f.P(h,0,0)[:2],a0); wb=W-h; kt(fb,'atapbeton',0,wb,-15.5,-4.3,.16,3.0) if 0 else None
isi(Muka(b,*fb.P(0,-.12,0)[:2],a0),.2,wb-.2,.17,2.95,3.8,'kosong','ubinm'); kt(fb,'lampug',.9,wb-.9,-1.9,-1.75,2.78,2.84,bawah=True)
for d_,z_ in ((-3.5,2.55),(-3.5,1.42),): cap(b,'perak',fb.P(.3,d_,z_+.12),fb.P(wb-.3,d_,z_+.12),.015,.015,5); [gamis(fb,u,d_+.05,z_,RS.choice(GM),1.02) for u in np.arange(.5,wb-.4,.27)]
for u0 in (.45,wb-.45): [gamis(fb,u0+(.02*k if u0<1 else -.02*k),-2.9+k*.33,2.35,RS.choice(GM),1.2,.2) for k in range(7)]
[gamis(fb,u,-.05,2.72,c,1.15,.25) for u,c in ((1.15,GM[0]),(1.72,GM[2]),(wb-1.72,GM[5]),(wb-1.15,GM[1]))]
kt(fb,'kayup',wb/2-.6,wb/2+.6,-2.4,-1.7,.17,.95); [kt(fb,'warna',wb/2-.5+k*.26,wb/2-.28+k*.26,-2.3,-1.9,.95,1.02+.05*(k%3),HJ[k]) for k in range(4)]
for u,d_,c,g_ in ((.75,.62,GM[5],HJ[0]),(1.4,.75,GM[1],HJ[1]),(wb-1.4,.75,GM[2],HJ[2]),(wb-.75,.62,GM[3],HJ[4])): manekin(fb,u,d_,.16,c,g_)
b.add('papanb',[fb.P(.05,1.26,4.2),fb.P(wb-.02,1.26,4.15),fb.P(wb-.02,1.22,7.7),fb.P(.05,1.22,7.7)],[(0,1,2,3)],[[(0,0),(1,0),(1,1),(0,1)]]); warga(fb,'tamu2',wb/2+.2,1.15,-1); warga(fb,'jual1',wb/2+.3,-1.3); motor_(f,1.6,1.2)
# Garment 21: dinding gelombang hitam, balkon krem berpintu merah, kanopi gelap menaungi minibus kuning
f,W=S(75.8,65.,15.); a0=math.atan2(f.u[1],f.u[0]); KR=(.60,.47,.24); kt(f,'betonm',0,W,-15,1.3,0,.13); m=W*.56      # u=0 ada di timur (dekat pohon)
kt(f,'warna',0,W,-15,-4.3,.13,7.4,KR); kt(f,'hitamc',0,W,-4.4,-4.2,.13,3.5); [b.quad('besic',f.P(u,-2.5,3.0),f.P(u+.16,-2.42,3.0),f.P(u+.16,-2.42,7.1),f.P(u,-2.5,7.1),None,(.05,.055,.065)) for u in np.arange(0,m,.16)]; kt(f,'hitamc',0,m,-4.3,-2.5,3.0,7.1)
lipat(f,m+.9,W-.9,.15,2.9,(.10,.30,.42),-4.1); kt(f,'hitamc',m,W,-4.3,.2,2.9,3.1); kt(f,'hitamc',W-1.4,W-.1,-1.6,-1.5,.2,2.9); kt(f,'warna',m,W,-4.3,-1.9,3.2,3.45,KR,True); f2=Muka(b,*f.P(0,-4.2,0)[:2],a0); [pintu(f2,u,1.2,3.45,2.15,0,(.30,.05,.04)) for u in (m+1.1,m+2.6)]; jdl(f2,W-.8,1.0,4.5,5.6,mr='papanc'); [kt(f2,'hitamk',u-.12,u+.12,0,.02,6.2,6.4) for u in np.arange(m+.4,W,.6)]; pagarb(f,m,W-.05,3.45,1.,-2.,'hitamk',.13); kt(f,'warna',m-.1,W+.2,-15.1,-1.6,7.1,7.35,KR,True); kt(f,'atapbeton',-.05,W+.25,-15.1,-1.5,7.35,7.8)
papan(Muka(b,*f.P(0,-2.4,0)[:2],a0),16,1.1,m-.3,4.7,6.1,.1,.06,(.05,.05,.06)); atap(f,0,m+.4,-2.5,3.35,1.3,3.0,ABU,.1); [tiang(f,u,1.1,.1,3.,.05,'hitamk') for u in (.1,m/2,m+.3)]
for u in (m+.2,W-1.2): b.cyl('hitamk',*f.P(u,-1.7,0)[:2],.02,.015,3.4,8.2,5); q=[f.P(u,-1.69,8.1),f.P(u+.55,-1.66,7.3),f.P(u+.5,-1.66,5.),f.P(u,-1.69,4.4)]; b.add('merahb',q,[(0,1,2,3)]); b.add('merahb',q[::-1],[(0,1,2,3)])
for u in (1.7,4.3): x,y,_=f.P(u,-1.6,0); put_car(x,y,a0+math.pi/2,.13,'mpv',(.62,.42,.03))
f,W=S(79.6,76.1,9); kt(f,'betonm',0,W,-9,1.3,0,.13); deret(f,W,9,2.9,[(1,'buka','etalase')],dind='hitamc',pp=.2); atap(f,-.1,W+.2,-9.2,3.6,1.2,2.95,ABU,.1); papan(f,25,.1,W-.1,2.55,3.35,1.35); [tiang(f,u,1.1,.1,2.9,.04,'hitamk') for u in (.05,W)]; motor_(f,1.,.9); warga(f,'ngopi3',2.3,1.,-1)
f,W=S(103.5,92.5,10); deret(f,W,10,3.2,[(1.4,'buka','toko'),(1.4,'buka','toko'),(.6,'rol')],dind='warna',dc=(.55,.52,.47)); pelana_s(f,0,W,-10,0,3.2,1.6,MRH+ABU); kanopi(f,-.2,W,3.0,2.3,2.4,MRH[:1]+PDR,.4,'hitamk'); spanduk(f,12,.3,4.9,2.3,3.15,2.32); spanduk(f,18,5.3,9.6,2.3,3.15,2.32); [motor_(f,u,3.) for u in (1,2.1,3.2,5.,7.4)]; warga(f,'tamu2',4.2,1.6,-1); warga(f,'jual1',6.3,.7); [kt(f,'warna',u,u+.5,.3,.9,.16,RS.uniform(.5,1.1),RS.choice(BRG)) for u in np.arange(.4,9.,.62)]
f,W=S(134,111,14); kt(f,'betonm',0,W,-14,1.2,0,.14); kt(f,'warna',0,W,-14,-3,.14,7.0,(.66,.70,.64)); f2=Muka(b,*f.P(0,-3,0)[:2],math.atan2(f.u[1],f.u[0])); [jdl(f2,u,2.0,z,z+1.3,bagi=3,mr='hijau') for z in (1.3,4.7) for u in np.arange(1.8,W,2.9)]; kt(f2,'hijau',-.05,W+.05,0,1.1,3.5,3.75); pagarb(f2,0,W,3.75,.95,1.05,'hijau'); limas(f,0,W,-14,-2,7.0,3.0,((.42,.13,.10),(.48,.16,.12),(.38,.11,.09)),.9,.2); kt(f,'limau3',0,W,.9,1.0,.1,1.3)
f,W=S(110,104.5,7); deret(f,W,7,2.8,[(1,'buka','makan')],dind='warna',dc=(.68,.56,.12)); atap(f,-.3,W+.3,-7.3,3.6,1.4,2.6,MRH+KRT); warga(f,'ngopi3',2.5,1.3,-1)
# tembok limau berpanel lengkung hijau & rumah kayu di baliknya, lalu Pusat Perbelanjaan Nurul Falah
def tembok_limau(p,q,h=2.15,dua=False):      # tembok keliling milik masjid di seberang jalan: panel lengkung kembar hijau berbingkai putih & bintang
    global _TL; _TL=True
    L=math.dist(p,q); f=Muka(b,*p,math.atan2(q[1]-p[1],q[0]-p[0])); kt(f,'limau',0,L,-.2,0,0,h); kt(f,'putih',-.05,L+.05,-.26,.06,h,h+.10); n=max(1,round(L/5.2)); w=L/n
    for k in range(n):
        c=(k+.5)*w; a=w*.38
        if k%4==3: g=bintang(c,h*.52,.42); kt(f,'hijau',c-.62,c+.62,0,.03,.1,h); [kt(f,'putih',c+s_*.66-.05,c+s_*.66+.05,0,.06,0,h) for s_ in (-1,1)]; f.bingkai('putih',g,bintang(c,h*.52,.56),0,.07); f.poli('limau3',bintang(c,h*.52,.24),.05); continue
        kt(f,'hijau',c-a,c+a,0,.025,.32,.98); f.bingkai('putih',[(c-a,.32),(c+a,.32),(c+a,.98),(c-a,.98)],[(c-a-.08,.24),(c+a+.08,.24),(c+a+.08,1.06),(c-a-.08,1.06)],0,.07)
        for s_ in (-1,1): u=c+s_*(a-.52); g=lancip(u,.44,.98,.72,8); f.poli('hijau',g+[(u-.44,.9),(u+.44,.9)],.034); f.bingkai('putih',g,[(u+(x-u)*1.19,.98+(z-.98)*1.13) for x,z in g],0,.075,False)
    _TL=False; return f,L
p,q=garis(JK[:22],OK_-1.0,-42.,-69.2); tembok_limau(p,q)
f,W=K(-55.6,-68.6,11); kt(f,'papank',.5,W-.8,-11,-1.6,0,3.0); f2=Muka(b,*f.P(.5,-1.6,0)[:2],math.atan2(f.u[1],f.u[0])); pelana(f2,W-1.3,9.4,3.0,2.2,KRT+MRH[:1],.7,'papank')
f,W=K(-69.8,-111.5,11.2); kt(f,'ubint',-.2,W+.2,-11.2,1.1,0,.30); kt(f,'ubint',-.2,W+.2,1.1,1.45,0,.15); kt(f,'limau',0,W,-11.2,-3.2,.3,4.1)      # teras berlengkung sepanjang muka
f2=Muka(b,*f.P(0,-3.2,0)[:2],math.atan2(f.u[1],f.u[0])); n=9; w=W/n
for k in range(n):
    c=(k+.5)*w; md=1 if k==4 else 0; kt(f2,'putih',c-w*.40,c+w*.40,0,.05,.3,3.1); kt(f2,'kacag',c-w*.38,c+w*.38,.02,.07,.85,2.95); [kt(f2,'warna',c-w*.3+i*.24,c-w*.3+i*.24+.17,.06,.10,1.0+RS.uniform(0,.2),2.0,RS.choice(((.10,.10,.13),(.45,.10,.18),(.12,.20,.42),(.50,.42,.32),(.25,.35,.28),(.55,.30,.42)))) for i in range(int(w*.6/.24))]
    g=bulat(c,w*.37,1.75,w*.37*.92,14); f.lubang('limau',c-w/2,c+w/2,1.75,4.1,g,0.,.3,'putih'); f.bingkai('putih',g,[(c+(x-c)*1.09,1.75+(z-1.75)*1.09) for x,z in g],0,.07,False)
    for e in (-w/2,w*.37): kt(f,'limau',c+e,c+e+w*.13,-.3,0,.3,1.75); kt(f,'batuh',c+e-.02,c+e+w*.13+.02,-.32,.05,.3,1.25); kt(f,'putih',c+e-.03,c+e+w*.13+.03,-.32,.07,1.25,1.33)
    kt(f,'hijau',c-w/2-.10,c-w/2+.10,0,.05,1.4,4.1); [f.poli('putih',[(c+s_*w*.36,3.35),(c+s_*w*.36+.2,3.55),(c+s_*w*.36,3.75),(c+s_*w*.36-.2,3.55)],.05) for s_ in (-1,1)]
    m='hijau' if k%2==0 or md else 'limau'; kt(f,m,c-w/2,c+w/2,-.2,.25,4.25,5.75)
    if not md and abs(k-4)>1:
        if k%2==0: f.bingkai('putih',bintang(c,5.0,.40),bintang(c,5.0,.54),.25,.33); f.poli('putih',bintang(c,5.0,.18),.30)
        else: f.poli('putih',[(c,4.75),(c+.25,5.),(c,5.25),(c-.25,5.)],.29)
    kt(f,'putih',c-w/2-.06,c-w/2+.06,-.2,.31,4.25,5.8)
kt(f,'putih',-.15,W+.15,-3.2,.75,4.1,4.25,bawah=True); kt(f,'putih',-.1,W+.1,-.25,.36,5.75,5.9); c=4.5*w; papan(f,4,c-w*1.45,c+w*1.45,4.35,5.65,.42,.14,(.02,.16,.11)); atap(f,-.0,W,-11.5,4.5,-.3,5.1,((.33,.42,.38),(.37,.46,.42)),.1); kt(f,'limau',-.05,.1,-11.2,0,.3,5.5); kt(f,'limau',W-.1,W+.05,-11.2,0,.3,5.5)
warga(f,'tamu2',c+1,.9,-1); warga(f,'tamu1',c+2,.8,-1); [motor_(f,u,2.0) for u in (8,9.1,10.2,26,27.1)]
# ================= TEPI SUNGAI KANAN (menghadap sungai) =================
B=lambda a,c,D:lot(JL0[-60:] if 0 else JL0[(JL0[:,0]>-330)&(JL0[:,0]<330)],-9.7,a,c,D)
f,W=B(69.5,78,13); deret(f,W,13,3.4,[(1,'lipat',(.30,.20,.13)),(1.3,'buka','makan'),(1,'lipat',(.30,.20,.13))],dind='warna',dc=(.66,.48,.30),lt='ubinm'); kt(f,'warna',0,W,-13,-2.6,3.4,6.9,(.68,.52,.34)); kt(f,'warna',-.1,W+.1,-2.6,.5,3.4,3.7,(.62,.44,.27)); f2=Muka(b,*f.P(0,-2.6,0)[:2],math.atan2(f.u[1],f.u[0])); jdl(f2,2.,1.5,4.6,6.,mr='hitamk'); pintu(f2,W/2+.4,1.6,3.7,2.2); [kt(f,'emasu' if 0 else 'warna',a_,c_,.42,.47,3.8,4.65,(.50,.52,.53)) for a_,c_ in ((.3,3.6),(4.,W-.3))]; pagarb(f,.1,W-.1,3.7,1.05,.5,'abu',.10); [tiang(f,u,.45,3.7,7.1,.09,'abu') for u in (.15,W-.15)]; atap(f,-.2,W+.2,-2.6,8.3,.9,7.2,ABU,.1); kanopi(f,-.3,W+.2,3.3,1.8,2.95,ABU+PDR[:1],.3,'abu'); spanduk(f,0,.2,W-.3,1.95,2.95,1.83); motor_(f,3.6,2.); kt(f,'papang',5.4,7.6,.5,1.2,.16,1.8)
f,W=B(79,86.5,11); deret(f,W,11,3.2,[(1.5,'buka','etalase'),(1,'buka','gantung')],dind='warna',dc=(.55,.54,.52)); atap(f,-.3,W+.3,-11.3,4.3,1.3,3.1,PDR+ABU,.3); papan(f,11,.3,5.6,3.35,5.55,1.0,.25,(.05,.18,.45)); spanduk(f,11,.5,2.9,2.45,3.0,1.35); [b.add('merahb',[f.P(u,1.36,3.12),f.P(u+.5,1.36,2.75),f.P(u+1.,1.36,3.12)],[(0,1,2)]) for u in np.arange(.4,5.8,1.05)]; b.cyl('kuningcat',*f.P(4.8,.7,0)[:2],.17,.17,.16,2.1,12)
f,W=B(87,98,11); kt(f,'geladak',0,W,-.2,1.3,.05,.2); deret(f,W,11,3.,[(.9,'buka','gantung'),(.9,'papan'),(1.1,'papanc' if 0 else 'coklat')],dind='papanc',lt='betonm'); atap(f,-.2,W+.2,-11.2,4.1,1.5,2.85,ABU+KRT,.35); terpal(f,4.3,7.8,2.6,2.1,2.2,(.28,.27,.24)); [tiang(f,u,2.0,.1,2.2,.03) for u in (4.4,7.7)]; kt(f,'kacag',4.7,7.4,1.2,1.75,1.0,1.55); kt(f,'catbiru',4.7,7.4,1.2,1.75,.16,1.0); spanduk(f,9,4.5,7.6,1.75,2.3,2.14); warga(f,'jual1',6.,.75); motor_(f,9.5,1.9)
f,W=B(98.4,106,11); deret(f,W,11,3.,[(1.6,'buka','etalase'),(.6,'putihk')],dind='papanp'); atap(f,-.3,W+.3,-11.3,4.0,1.5,2.95,ABU,.2); spanduk(f,10,.1,6.2,2.2,3.0,1.56); motor_(f,1.2,1.9); motor_(f,2.4,1.9)
f,W=B(106.5,118,10); deret(f,W,10,2.9,[(1,'putihk'),(1,'papan'),(1,'papan'),(1,'papan')],dind='papank'); atap(f,-.3,W+.3,-10.3,3.9,1.4,2.85,PDR+ABU,.3); b.add('warna',[f.P(.1,1.46,2.85),f.P(W-.2,1.46,2.85),f.P(W-.2,1.5,2.05),f.P(.1,1.5,2.1)],[(3,2,1,0)],None,(.70,.72,.73))
f,W=B(119,126,11); deret(f,W,11,3.4,[(1,'kaca'),(1,'lipat',(.06,.06,.07))],dind='hitamc'); kt(f,'hitamc',0,W,-11,0,3.4,6.4); papan(f,15,.8,6.,4.1,5.4,.1); atap(f,-.1,W+.1,-11.2,6.9,.3,6.5,ABU,.1)
for a,c in ((133,146),(149,163)): f,W=B(a,c,5); kt(f,'papank',0,W,-5,-4.8,.1,2.6); kt(f,'betonm',0,W,-5,1.4,0,.14); atap(f,-.3,W+.3,-5.3,3.2,1.6,2.35,PDR+BRU[:1],.35); [tiang(f,u,d,.1,2.4) for u in np.linspace(.1,W-.1,5) for d in (1.3,)]; buah(f,.4,W-3,-.2,.75); buah(f,.4,W-4,-1.6,-.8,.85); spanduk(f,19,W-5,W-.5,1.85,2.5,1.64); warga(f,'jual2',W-2.2,-.2); warga(f,'tamu1',W-4,1.4,-1); [motor_(f,u,2.4) for u in (1.5,2.6,3.8)]
# ================= TEPI SUNGAI KIRI =================
f,W=B(-91,-77,12); deret(f,W,12,3.,[(1,'buka','toko'),(1.1,'buka','toko'),(1,'buka','gantung'),(1,'lipat',(.33,.10,.08)),(1,'buka','toko')],dind='papanc'); limas(f,0,W,-12,0,3.3,2.5,MRH+((.16,.10,.08),),.5); kanopi(f,-.3,W+.3,3.1,2.3,2.4,MRH+KRT,.3); spanduk(f,12,1.,5.6,2.3,3.0,2.33); [kt(f,'warna',u,u+.5,1.,1.6,.16,RS.uniform(.4,1.),RS.choice(BRG)) for u in np.arange(.3,8.,.6)]; warga(f,'jual1',5.,.6); warga(f,'tamu2',6.2,1.9,-1); [motor_(f,u,3.) for u in (9.5,10.6,12.)]
def rumah2(f,W,D,u0,u1):      # lantai atas kayu dengan lisplang cokelat merah lebar menjorok & jendela atap kecil
    h=3.3; f2=Muka(b,*f.P(0,-2.,0)[:2],math.atan2(f.u[1],f.u[0])); kt(f,'papanp',u0,u1,-D,-2.,h,6.4); kt(f2,'papanc',(u0+u1)/2-.9,(u0+u1)/2-.1,0,.04,h+1.,6.2); [jdl(f2,u,2.4,4.7,5.9,bagi=3) for u in (u0+1.7,u1-1.7)]; kt(f,'papank',u0,u1,-2.,-.5,h+.3,h+.42); pagarb(f,u0,u1,h+.4,.85,-.55,'kayup',.2); kt(f,'papanc',u0-1.3,u1+1.3,-D-.9,.5,6.5,7.35); [kt(f,'papanc',u,u+.03,.5,.54,6.45,7.4) for u in np.arange(u0-1.3,u1+1.3,.24)]; atap(f,u0-1.2,u1+1.2,-D*.5,8.1,.4,7.35,KRT+ABU,.4); g_=Muka(b,*f.P(0,0,0)[:2],math.atan2(f.u[1],f.u[0])+math.pi); atap(g_,-u1-1.2,-u0+1.2,D*.5,8.1,D+.8,7.35,KRT+ABU,.4)
    for c in (u0+(u1-u0)*.32,u0+(u1-u0)*.74): b.add('papank',[f.P(c-.8,-.3,7.45),f.P(c+.8,-.3,7.45),f.P(c,-.3,8.35)],[(0,1,2)],[[(0,0),(1.6,0),(.8,.9)]]); [b.add('seng_r',[f.P(c,-.1,8.45),f.P(c+s_*.95,-.1,7.42),f.P(c+s_*.95,-3.,7.5),f.P(c,-3.,8.45)][::s_],[(0,1,2,3)],[[(0,0),(0,1.3),(2.9,1.3),(2.9,0)][::s_]],ABU[0]) for s_ in (-1,1)]
f,W=B(-106,-91.6,12); deret(f,W,12,3.3,[(1,'buka','makan'),(.5,'papan'),(1.1,'lipat'),(.7,'buka','etalase'),(1.1,'lipat'),(1.1,'buka','toko')],dind='papank'); rumah2(f,W,12,1.4,W-1.8); atap(f,-.2,W+.2,-2.2,4.0,1.,3.2,PDR,.3); atap(f,-.2,W+.2,1.,3.1,2.4,2.55,MRH+KRT,.35); [tiang(f,u,2.2,.1,2.5) for u in np.linspace(.2,W-.2,6)]; spanduk(f,8,5.2,10.,2.05,2.9,2.3); spanduk(f,7,.2,4.4,1.8,2.6,2.43); b.add('warna',[f.P(W*.55,-.45,5.2),f.P(W-1.9,-.45,5.2),f.P(W-1.9,-.3,4.1),f.P(W*.55,-.3,4.0)],[(3,2,1,0)],None,(.06,.24,.52)); kt(f,'papanp',1.,4.,1.3,1.8,.16,1.1); kt(f,'kacag',1.,4.,1.3,1.8,1.1,1.75); warga(f,'jual2',2.4,.8); motor_(f,8,3.); motor_(f,9.1,3.)
f,W=B(-119,-106.6,12); deret(f,W,12,3.1,[(1,'buka','makan'),(1,'buka','toko'),(.9,'coklat'),(1,'lipat',(.10,.20,.38))],dind='papank'); pelana_s(f,0,W,-12,0,3.2,2.0,KRT+MRH[:1]); kt(f,'papanp',3.,9.,-6.,-1.4,3.2,6.3); f2=Muka(b,*f.P(0,-1.4,0)[:2],math.atan2(f.u[1],f.u[0])); jdl(f2,6.,3.6,4.9,5.9,mr='hitamk',bagi=5); kt(f2,'papanc',3.1,5.2,0,.04,3.9,4.7); kt(f,'papanc',2.4,9.6,-6.7,-.7,6.3,6.9); atap(f,2.4,9.6,-6.8,7.2,-.6,6.95,KRT,.3); atap(f,-.2,W+.2,0,3.3,2.2,2.5,KRT+PDR,.55); [tiang(f,u,2.05,.1,2.5) for u in np.linspace(.2,W-.2,5)]; spanduk(f,1,.3,4.2,2.1,2.8,2.22); [motor_(f,u,3.) for u in (4.,5.1,6.2)]; warga(f,'tamu3',3.4,2.2,-1)
f,W=B(-133,-119.6,12); deret(f,W,12,3.,[(1,'papan'),(1,'buka','toko'),(1,'coklat'),(1,'rol'),(1,'buka','makan')],dind='papanc'); pelana_s(f,0,W,-12,0,3.1,2.3,KRT+ABU); kanopi(f,-.2,W+.2,3.,2.2,2.4,KRT+PDR,.55); spanduk(f,22,7.,11.4,2.2,2.95,2.22); motor_(f,3,2.9); motor_(f,6.6,2.9); warga(f,'ngopi1',8.,1.8,-1)
f,W=B(-147,-133.6,12); deret(f,W,12,3.1,[(1,'rol'),(1,'buka','toko'),(1,'lipat')],dind='papank'); pelana(f,W/2-.1,12,3.1,2.4,KRT); pelana(f,W/2-.1,12,3.1,2.4,ABU+KRT,u0=W/2+.1); kanopi(f,-.2,W+.2,3.,2.,2.4,PDR+KRT,.5)
def ruko2(f,W,D,kk,ls=((.74,.72,.69),)):      # ruko dua lantai putih: kaca lebar, balkon beratap kayu, pintu lipat
    c=ls[0]; deret(f,W,D,3.7,[(1,'lipat'),(1.2,'lipat'),(1,'lipat',(.62,.63,.63)),(1,'lipat',(.62,.63,.63))],dind='warna',dc=c,pp=1.6,lt='ubinm'); kt(f,'warna',0,W,-D,-1.8,3.7,7.2,c); kt(f,'warna',0,W,-1.8,.5,3.4,3.75,c,True); f2=Muka(b,*f.P(0,-1.8,0)[:2],math.atan2(f.u[1],f.u[0])); w=W/4
    for k in range(4):
        u=(k+.5)*w; kt(f,'warna',k*w-.14,k*w+.14,-1.8,.5,3.7,7.2,c)
        if k%2: kt(f,'kacab',u-w*.42,u+w*.42,.2,.28,4.1,6.8); [kt(f,'kayup',x-.03,x+.03,.2,.34,4.05,6.85) for x in np.linspace(u-w*.42,u+w*.42,5)]; [kt(f,'kayup',u-w*.42,u+w*.42,.2,.34,z,z+.06) for z in (4.05,5.9,6.8)]
        else: pagarb(f,k*w+.1,(k+1)*w-.1,3.75,.95,.45); jdl(f2,u-.6,1.1,4.7,6.1,mr='kayup'); pintu(f2,u+.8,.85,3.75)
    kt(f,'warna',W-.14,W+.14,-1.8,.5,3.7,7.2,c); kt(f,'papanc',-.3,W+.3,-1.8,1.2,7.2,7.32,(1,1,1),True); atap(f,-.3,W+.3,-D*.45,9.2,1.3,7.35,KRT+MRH,.3); g_=Muka(b,*f.P(0,0,0)[:2],math.atan2(f.u[1],f.u[0])+math.pi); atap(g_,-W-.3,.3,D*.45,9.2,D+.5,7.35,KRT+MRH,.3); atap(f,.1,W*.55,.5,3.9,2.2,3.3,ABU,.2); spanduk(f,kk[0],W*.27,W*.5,2.9,3.6,.1); spanduk(f,kk[1],W*.52,W*.95,2.9,3.6,.1)
f,W=B(-163,-147.8,12); ruko2(f,W,12,(17,18)); [motor_(f,u,2.9) for u in (2,3.1,9,10.2)]
f,W=B(-178,-163.6,12); ruko2(f,W,12,(23,21),((.62,.68,.63),))
f,W=B(-193,-178.6,12); deret(f,W,12,3.3,[(1,'rol'),(1,'buka','toko'),(1,'lipat'),(1,'rol')],dind='warna',dc=(.60,.55,.45)); limas(f,0,W,-12,0,3.4,2.6,KRT+MRH); kanopi(f,-.2,W+.2,3.1,2.,2.5,MRH,.3)
# ================= SISI KIRI MASJID: tembok limau, rumah genteng, rumah kayu 2 lantai, gedung walet, hotel putih, bengkel =================
OL=-5.4; E=lambda a,c,D,o=0.:lot(JS,OL-o,a,c,D)
p,q=garis(JS,OL,-97.5,-36.); tembok_limau(p,q)
f,W=E(-96,-80,13,1.2); kt(f,'papanc',.5,W-.5,-12.5,-.8,0,2.9); limas(f,.5,W-.5,-12.5,-.8,2.9,3.4,((.10,.062,.045),(.13,.08,.055),(.085,.055,.042)),.9,.5); atap(f,2,W-4,-.6,2.6,.6,2.2,PDR)
f,W=E(-79.5,-70,11,1.2); kt(f,'papanp',0,W,-11,0,0,6.2); kt(f,'papanc',0,W*.28,-.02,.03,2.9,6.2); kt(f,'putih',0,W,-.02,.04,0,2.9); [jdl(f,u,.9,4.,5.4,mr='papanc') for u in (1.4,4.6,7.6)]; limas(f,0,W,-11,0,6.2,2.5,((.19,.085,.06),(.22,.10,.07)),.9,.4)
f,W=E(-69.5,-62.5,13,1.); kt(f,'atapbeton',0,W,-13,0,0,12.6); [kt(f,'gelapm',u-.07,u+.07,0,.02,z,z+.14) for u in np.arange(.8,W,1.15) for z in np.arange(2.,12.3,1.7)]; kt(f,'putih',W*.3,W*.75,-9,-4,12.6,14.6); atap(f,W*.25,W*.8,-9.4,15.,-3.6,14.7,PDR)
f,W=E(-62.2,-44.5,14,1.); kt(f,'atapbeton',0,W,-14,0,0,4.2); kt(f,'betonm',-.3,W+.3,-14,.75,4.2,4.6,(1,1,1),True); kt(f,'putih',0,W,-14,-.3,4.6,12.2); f2=Muka(b,*f.P(0,-.3,0)[:2],math.atan2(f.u[1],f.u[0]))
for z in (4.6,8.4):
    for a_,c_ in ((1.,2.4),(5.2,6.4),(W-3.2,W-1.8)): [jdl(f2,u,.62,z+1.,z+2.9,mr='hitamk',bagi=1,mk='kacab') for u in (a_,c_)]; kt(f2,'putih',a_-.6,c_+.6,0,.75,z+3.25,z+3.35,(1,1,1),True)
    kt(f2,'gelapm',8.,W-4.6,.0,.03,z+.1,z+3.); [pintu(f2,u,1.5,z+.1,2.3,.02,(.05,.06,.08)) for u in (9.4,W-6.2)]; [jdl(f2,u,.8,z+1.,z+2.5,.02,mk='kacab') for u in (8.3,10.8,W-4.9)]; kt(f2,'putih',7.7,W-4.3,0,1.1,z-.05,z+.08,(1,1,1),True); pagarb(f2,7.7,W-4.3,z+.05,1.,1.05); [ac(f2,u,z+1.9) for u in (3.7,7.2,W-3.9)]
[pipa(f,u,.3,4.2) for u in (2.9,3.4,6.1,6.5,W-2.,W-1.5)]; [pipa(f2,u,4.6,12.) for u in (4.4,7.6)]; kt(f,'putih',-.3,W+.3,-14.3,.4,12.2,12.45); atap(f,-.3,W+.3,-14.3,13.9,.2,12.5,ABU,.1); [b.add('putih',[f.P(u,0,12.45),f.P(u,-14.2,12.45),f.P(u,-14.2,13.85)][::s_],[(0,1,2)]) for u,s_ in ((-.2,-1),(W+.2,1))]; fs=Muka(b,*f.P(W,0,0)[:2],math.atan2(f.u[1],f.u[0])+math.pi/2); [jdl(fs,u,1.1,z,z+1.5,mr='hitamk',mk='kacab') for z in (1.3,5.6,9.4) for u in np.arange(2,13.5,2.9)]
# bengkel di sudut: dinding seng merah, papan ungu
f,W=lot(JB[:20],-6.9,-76.5,-90.5,8); deret(f,W,8,3.3,[(1,'buka','etalase'),(1,'buka','toko'),(1.2,'lipat',(.07,.08,.10))],dind='seng_r',dc=(.30,.05,.05)); atap(f,-.2,W+.2,-8.2,4.1,1.6,3.0,MRH+ABU,.3); spanduk(f,13,.2,8.4,2.35,3.25,1.63); papan(f,13,2.,7.6,3.9,5.1,.4); [motor_(f,u,1.9) for u in (1.5,2.7,4.,6.2)]; warga(f,'jual1',3.3,1.2); warga(f,'tamu3',5.1,1.7,-1)
f,W=lot(JB[:20],-6.9,-91.2,-104,9); kt(f,'betonm',0,W,-9,1.4,0,.13); kt(f,'warna',1.,W-1,-9,-2.5,.1,3.2,(.66,.58,.42)); f2=Muka(b,*f.P(0,-2.5,0)[:2],math.atan2(f.u[1],f.u[0])); jdl(f2,3.2,1.4,1.1,2.4); pintu(f2,W/2+.6,.9,.13); jdl(f2,W-3,1.4,1.1,2.4); pelana(Muka(b,*f2.P(1,0,0)[:2],math.atan2(f.u[1],f.u[0])),W-2,6.5,3.2,2.1,ABU+KRT); [b.quad('seng_r',f.P(u,.4,.1),f.P(u+.8,.4,.1),f.P(u+.8,.4,1.7),f.P(u,.4,1.7),None,tg(RS.choice(PDR+BRU[:1]))) for u in np.arange(0,W*.7,.82)]
for a,c in ((-104.6,-116),(-116.6,-129),(-129.6,-143)): f,W=lot(JB[:20],-6.9,a,c,10); deret(f,W,10,3.1,[(1,'lipat'),(1,'buka','toko'),(1,RS.choice(('papan','rol')))],dind=RS.choice(('papank','papanc'))); pelana_s(f,0,W,-10,0,3.2,2.,KRT+ABU); kanopi(f,0,W,3.,1.6,2.5,KRT+PDR)
# seberang: warung merah, ruko hias krem-merah, bank biru, gedung tinggi
N=lambda a,c,D:lot(JB[:24],6.9,a,c,D)
f,W=N(-88.5,-77.5,16); deret(f,W,16,3.2,[(1,'buka','makan'),(1,'buka','toko'),(1,'lipat',(.33,.10,.08))],dind='warna',dc=(.60,.50,.36)); pelana_s(f,0,W,-16,0,3.3,2.5,MRH); kanopi(f,0,W,3.1,1.7,2.6,MRH); spanduk(f,18,.6,4.8,2.4,3.1,1.72)
f,W=N(-101,-89.2,17); kt(f,'betonm',0,W,-17,1.4,0,.14); kt(f,'warna',0,W,-17,-1.,.14,9.8,(.72,.66,.58)); f2=Muka(b,*f.P(0,-1.,0)[:2],math.atan2(f.u[1],f.u[0]))
for k in range(3): u=(k+.5)*W/3; lipat(f2,u-1.5,u+1.5,.14,3.1,(.34,.05,.05),.06); jdl(f2,u,2.4,4.5,6.3,bagi=3,mr='papanc'); kt(f2,'warna',u-1.6,u+1.6,0,.5,6.6,6.85,(.55,.20,.12)); jdl(f2,u,2.,7.3,8.8,bagi=2,mr='papanc'); kt(f2,'warna',u-1.5,u+1.5,-.3,.25,9.8,10.9 if k==1 else 10.4,(.55,.20,.12) if k==1 else (.72,.66,.58))
kt(f2,'warna',-.1,W+.1,0,1.2,3.5,3.9,(.74,.72,.68),True); kt(f2,'hijau',W/2-1.6,W/2+1.6,.25,.3,10.1,10.7); papan(f2,20,1.,5.,4.0,4.5,1.25)
f,W=N(-115,-102,18); kt(f,'betonm',0,W,-18,1.4,0,.14); kt(f,'putih',0,W,-18,-4,.14,4.2); kt(f,'kacab',0,W,-18,-3.6,4.2,10.2); [kt(f,'hitamk',-.01,W+.01,-3.62,-3.55,z,z+.05) for z in (5.7,7.2,8.7)]; [kt(f,'hitamk',u-.025,u+.025,-3.62,-3.55,4.2,10.2) for u in np.arange(0,W,1.5)]; kt(f,'warna',-.3,W*.34,-18,-3.1,3.6,11.2,(.015,.045,.13)); kt(f,'warna',-.9,-.3,-9,-2.6,0,11.8,(.80,.40,.04)); papan(Muka(b,*f.P(0,-3.5,0)[:2],math.atan2(f.u[1],f.u[0])),15,W*.42,W*.96,8.2,9.7,.2,.15,(.02,.05,.14)); kt(f,'atapbeton',0,W,-18,-3.6,10.2,10.5)
f,W=N(-131,-116,20); kt(f,'atapbeton',0,W,-20,-2,0,11.4); f2=Muka(b,*f.P(0,-2,0)[:2],math.atan2(f.u[1],f.u[0])); [jdl(f2,u,1.6,z,z+1.5,mr='hitamk') for z in (1.4,4.9,8.3) for u in np.arange(1.8,W,2.9)]; kt(f,'hitamc',W*.1,W*.35,-8,-3,11.4,16.); kt(f,'putih',-.2,W+.2,-20.2,-1.7,11.4,11.9)
# pohon besar di jalan lurus (kanan) dan jalan gapura kiri bertaman tengah
for x,y,s in ((81,-39.2,1.05),(87.5,-38.6,.95),(128,-34.4,.9),(147,-35.8,1.05)): TANAM_=inst(MANGGA if s>1 else RB[int(x)%len(RB)],(x,y,0),x,(s,s,s))
b.build('sekitar',True,('perak','abu','papang','warna'))
# buang rumah acak lama & pohon yang jatuh di dalam denah petak
def didalam(x,y,P):
    r=False
    for (a,c),(d,e) in zip(P,P[1:]+P[:1]):
        if (c>y)!=(e>y) and x<(d-a)*(y-c)/((e-c) or 1e-9)+a: r=not r
    return r
_KT=[(P,min(q[0] for q in P),max(q[0] for q in P),min(q[1] for q in P),max(q[1] for q in P)) for P in TAPAK]
def di_tapak(x,y): return any(a<=x<=c and e<=y<=g and didalam(x,y,P) for P,a,c,e,g in _KT)
_ph={o.data.name for o in (*RB,*PALMS,*PISANG,MANGGA,KETAPANG)}; n_=0
for o in list(COL.objects):
    if o.type=='MESH' and o.data.name in _ph and o.location.z>-50 and not (abs(o.location.y+38)<4.8 and 78<o.location.x<90) and di_tapak(o.location.x,o.location.y): o.location.z=-500; n_+=1
json.dump([[[round(float(v),2) for v in q] for q in P] for P in TAPAK],open(HG+'/tapak.json','w')); print('petak',len(TAPAK),'pohon dipindah',n_,flush=True); R.setstate(_R0)
