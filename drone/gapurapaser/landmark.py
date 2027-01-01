# Gapura Tana Paser, Tugu Jam (cat kuning-putih 2026), stadion. Dijalankan di dalam scene.py.
GP='../gapurapaser/tex/'
MT.update(mukad=mat('mukad',(.97,.97,.96),.55,tex=GP+'muka_datang'),mukaj=mat('mukaj',(.97,.97,.96),.55,tex=GP+'muka_jalan'),gputih=halus_mat('gputih',(.84,.84,.82),(.78,.78,.765),.5,.55,.15,120),gkrem=mat('gkrem',(.80,.72,.56),.55),gcokelat=mat('gcokelat',(.055,.032,.026),.5),
 ukir=mat('ukir',(1,1,1),.45,tex=GP+'ukir'),kubah=mat('kubah',(1,1,1),.16,tex=GP+'kubah',spec=.8,coat=.6),emas=mat('emas',(.78,.47,.07),.24,metal=.75),gemas=mat('gemas',(.76,.43,.035),.30,coat=.5),jamm=mat('jamm',(1,1,1),.35,tex=GP+'jam',coat=.3),
 acp=mat('acp',(.86,.875,.89),.22,coat=.5),celah=mat('celah',(.30,.31,.33),.6),kremt=halus_mat('kremt',(.80,.70,.48),(.75,.65,.44),.4,.55,.1,90),kolom=mat('kolom',(.075,.032,.026),.4),pintut=mat('pintut',(.27,.065,.035),.4,coat=.2),ubinab=halus_mat('ubinab',(.25,.28,.27),(.20,.23,.225),.6,.35),ubinkr=halus_mat('ubinkr',(.80,.78,.71),(.74,.72,.65),.8,.4),
 kursib=mat('kursib',(.02,.16,.50),.45),kursim=mat('kursim',(.50,.05,.05),.5),atapm=mat('atapm',(.13,.035,.045),.45),lintas=mat('lintas',(.42,.10,.06),.85),betonp=halus_mat('betonp',(.60,.59,.56),(.50,.49,.46),.3,.7,.2,60))
def prisma(b,P,z0,z1,m,mt=None):
    n=len(P); b.add(m,[(x,y,z0) for x,y in P]+[(x,y,z1) for x,y in P],[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]); c=np.mean(P,0); b.add(mt or m,[(x,y,z1) for x,y in P]+[(c[0],c[1],z1)],[(i,(i+1)%n,n) for i in range(n)])
def bola(b,m,x,y,z,r,nu=40,nv=20,v0=-.35,kz=1.,uk=1.,lancip=0.):
    V=[];U=[]
    for j in range(nv+1):
        e=v0*math.pi/2+(1-v0)*math.pi/2*j/nv
        for i in range(nu+1): a=2*math.pi*i/nu; V.append((x+r*math.cos(e)*math.cos(a),y+r*math.cos(e)*math.sin(a),z+r*kz*math.sin(e)+lancip*r*max(0,math.sin(e))**9)); U.append((i/nu*uk,j/nv*uk*.55))
    F=[(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)]; b.add(m,V,F,[[U[k] for k in f] for f in F])
def tabung(b,m,P,r,n=8): [cap(b,m,p,q,r,r,n) for p,q in zip(P,P[1:])]
# ---------- gapura: u = timur sepanjang muka, v = utara (arah datang), 27 m x 11 m, tebal 3,6 m ----------
def g_bawah(u):
    d=abs(abs(u)-5.4)
    if d>=4.: return 0.
    if d>3.55: return 5.3
    if d>3.1: return 5.3+.55*(1-math.sqrt(max(0,1-((3.55-d)/.45)**2)))
    R_=4.04; return 6.15+math.sqrt(R_*R_-d*d)-(R_-1.45)
def g_atas(u):
    a=abs(u)
    if a<=9.8: return 11.
    if a<=10.8: return 9.9
    if a<=12.5: q=(a-10.8)/1.7; return 9.9-1.3*(1-math.sqrt(max(0,1-q*q))) if 0 else 8.6+1.3*(1-math.sqrt(max(0,1-(1-q)**2)))
    return 8.6
B=Batch(); e_=1e-4; TB=1.8
U_=sorted({round(v,5) for v in [*np.linspace(-13.5,13.5,55),*[s*(5.4+k) for s in (-1,1) for k in np.linspace(-4,4,81)],*[s*k for s in (-1,1) for k in (1.4-e_,1.4+e_,9.4-e_,9.4+e_,9.8-e_,9.8+e_,10.8-e_,10.8+e_,12.5)],*[s*k for s in (-1,1) for k in np.linspace(10.8,12.5,14)],*[s*(5.4+q*k) for s in (-1,1) for q in (-1,1) for k in (3.55-e_,3.55+e_,3.1-e_,3.1+e_)]]})
for a,c in zip(U_,U_[1:]):
    za,zc,ta,tc_=g_bawah(a),g_bawah(c),g_atas(a),g_atas(c); uv=lambda u,z,k:((.5-u/27 if k else .5+u/27),z/11)
    if c-a>5e-4:
        B.add('mukad',[(c,TB,zc),(a,TB,za),(a,TB,ta),(c,TB,tc_)],[(0,1,2,3)],[[uv(c,zc,1),uv(a,za,1),uv(a,ta,1),uv(c,tc_,1)]]); B.add('mukaj',[(a,-TB,za),(c,-TB,zc),(c,-TB,tc_),(a,-TB,ta)],[(0,1,2,3)],[[uv(a,za,0),uv(c,zc,0),uv(c,tc_,0),uv(a,ta,0)]])
    if abs((a+c)/2)<9.55 and c-a>5e-4: [B.quad('gputih',(a,v0,11),(c,v0,11),(c,v1,11),(a,v1,11)) for v0,v1 in ((-TB,-TB+.28),(TB-.28,TB))]; B.quad('gcokelat',(a,-TB+.28,10.1),(c,-TB+.28,10.1),(c,TB-.28,10.1),(a,TB-.28,10.1)); B.quad('gputih',(c,-TB+.28,10.1),(a,-TB+.28,10.1),(a,-TB+.28,11),(c,-TB+.28,11)); B.quad('gputih',(a,TB-.28,10.1),(c,TB-.28,10.1),(c,TB-.28,11),(a,TB-.28,11))
    else: B.quad('gputih',(a,-TB,ta),(c,-TB,tc_),(c,TB,tc_),(a,TB,ta))
    if za>0 or zc>0 or c-a<5e-4:      # perut lengkung: belang krem & cokelat tua
        d=abs(abs((a+c)/2)-5.4); m='gkrem' if d>3.1 else ('gcokelat' if int((d+.15)/.3)%2==0 else 'gkrem'); B.quad(m if c-a>5e-4 or d<3.6 else 'gputih',(a,TB,za),(c,TB,zc),(c,-TB,zc),(a,-TB,za))
for s in (-1,1): B.quad('gputih',(s*13.5,-s*TB,0),(s*13.5,s*TB,0),(s*13.5,s*TB,8.6),(s*13.5,-s*TB,8.6))
for u in (-7.6,-3.9,0,3.9,7.6): B.box('gputih',u-.13,u+.13,-TB+.28,TB-.28,10.3,10.95)
for u,r in ((0,2.0),(-5.6,1.55),(5.6,1.55)):
    z=10.15+.9*r; bola(B,'kubah',u,0,z,r,48,24,-.55,1.02,1.,.10); B.cyl('emas',u,0,r*.30,r*.16,z+r*1.02,z+r*1.16,20); B.cyl('emas',u,0,r*.07,r*.05,z+r*1.14,z+r*1.32,10); bola(B,'emas',u,0,z+r*1.36,r*.075,12,8,-1); cap(B,'emas',(u,0,z+r*1.4),(u,0,z+r*1.78),.02,.006,6)
for sv,mk in ((1,'ukir'),(-1,'ukir')):      # panel ukiran Paser di pilar tengah
    v=sv*(TB+.05); hx=[(0,4.95),(.55,4.5),(.55,1.55),(0,1.1),(-.55,1.55),(-.55,4.5)]; B.add(mk,[(-sv*x,v,z) for x,z in hx],[tuple(range(6)) if sv>0 else tuple(range(6))[::1]],[[(.5+x/1.15,(z-1.05)/3.95) for x,z in hx]]); [B.quad('gcokelat',(-sv*p[0],v,p[1]),(-sv*q[0],v,q[1]),(-sv*q[0],sv*TB,q[1]),(-sv*p[0],sv*TB,p[1])) for p,q in zip(hx,hx[1:]+hx[:1])]
def gulir(b,x,z,s,y):      # hiasan besi melingkar di bahu gapura
    for cx,cz,r,tr in ((0,.55,.55,2.1),(.95,.42,.40,1.8),(1.65,.33,.30,1.7),(2.2,.27,.22,1.5)):
        P=[(x-s*(cx+r*(1-k/34*.82)*math.cos(k/34*tr*6.28)),y,z+cz+r*(1-k/34*.82)*math.sin(k/34*tr*6.28)) for k in range(35)]; tabung(b,'rangkab',P,.035,6)
    tabung(b,'rangkab',[(x-s*(-.4+k*.3),y,z+.04) for k in range(11)],.03,6)
MT['rangkab']=mat('rangkab',(.42,.43,.45),.35,metal=.6)
for s in (-1,1): gulir(B,s*9.45,11.0,s,1.2); gulir(B,s*9.45,11.0,s,-1.2)
for sv in (1,-1):      # lampu sorot kecil
    for u,z in ((-12.9,8.35),(-8.9,10.6),(-3,10.7),(3,10.7),(8.9,10.6),(12.9,8.35)): B.box('rangkab',u-.12,u+.12,*sorted((sv*TB,sv*(TB+.06))),z-.45,z); cap(B,'rangkab',(u,sv*TB,z-.05),(u,sv*(TB+.5),z+.05),.03,.03,6); B.box('gputih',u-.16,u+.16,*sorted((sv*(TB+.35),sv*(TB+.72))),z-.02,z+.10)
for c0 in (-5.4,5.4):      # untaian bola hias di kaki lengkung
    for d in (-3.3,3.3):
        cap(B,'besi',(c0+d,.9,5.3),(c0+d,.9,3.6),.008,.008,4); [bola(B,'gputih',c0+d,.9,z,r,16,10,-1) for z,r in ((5.0,.20),(4.55,.19),(4.18,.13),(3.6,.14))]
tx_,ty_=float(JX[S0+6]-JX[S0-6]),float(JY[S0+6]-JY[S0-6]); AG=math.atan2(tx_,-ty_)
GAP=B.build('gapura',True,('kubah','emas','rangkab','besi')); GAP.location=(0,0,0); GAP.rotation_euler=(0,0,AG)
# ---------- Tugu Jam ----------
B=Batch(); bint=lambda R_,rot=0.:[((R_ if k%2==0 else R_*.765)*math.cos(k*math.pi/8+rot),(R_ if k%2==0 else R_*.765)*math.sin(k*math.pi/8+rot)) for k in range(16)]; psg=lambda h:[(-h,-h),(h,-h),(h,h),(-h,h)]
for k,R_ in enumerate((16.,15.3,14.6,13.9)): prisma(B,bint(R_),k*.22-(.4 if k==0 else 0),(k+1)*.22,'ubinkr','ubinkr'); 
prisma(B,bint(13.3),.88,.885,'ubinab'); prisma(B,psg(9.1),.88,1.10,'ubinkr','ubinkr'); prisma(B,psg(8.75),1.10,1.105,'ubinab')
for k in range(-4,5): [B.box('celah',*q,1.105,1.108) for q in ((k*1.95-.008,k*1.95+.008,-8.7,8.7),(-8.7,8.7,k*1.95-.008,k*1.95+.008))]
Z0=1.1; prisma(B,psg(3.95),Z0,7.5,'kremt')
def putar(k): c,s=((1,0),(0,1),(-1,0),(0,-1))[k]; return lambda x,y,z:(x*c-y*s,x*s+y*c,z)
def kbox(f,m,x0,x1,y0,y1,z0,z1):
    V=[f(*p) for p in ((x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1))]; B.add(m,V,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(3,2,1,0)],[[(0,0),(1,0),(1,1),(0,1)]]*6)
for k in range(4):
    f=putar(k); kbox(f,'kremt',-3.4,3.4,-6.1,-3.9,Z0,4.75)
    for x in (-3.4,3.4): kbox(f,'kolom',x-.13,x+.13,-6.2,-5.95,Z0,4.8); kbox(f,'kolom',x-.13,x+.13,-4.1,-3.85,Z0,7.5)
    kbox(f,'kolom',3.84,4.06,-4.06,-3.84,Z0,7.5); kbox(f,'kolom',-4.3,4.3,-7.1,-3.9,4.72,4.82); kbox(f,'ubinab',-4.3,4.3,-7.1,-3.9,4.82,5.0)      # kanopi sekaligus balkon
    for x in np.arange(-4.2,4.3,1.05): kbox(f,'putihcat',x-.025,x+.025,-7.05,-7.0,5.0,5.95)
    for z in (5.45,5.92): kbox(f,'putihcat',-4.25,4.25,-7.05,-7.0,z,z+.045); [kbox(f,'putihcat',x-.025,x+.025,-7.05,-3.95,z,z+.045) for x in (-4.22,4.22)]
    for x0 in (-1.85,.1): kbox(f,'kolom',x0-.07,x0+1.82,-6.15,-6.08,Z0,3.95); kbox(f,'pintut',x0,x0+.84,-6.19,-6.1,Z0+.05,3.45); kbox(f,'pintut',x0+.91,x0+1.75,-6.19,-6.1,Z0+.05,3.45); kbox(f,'kaca2',x0,x0+1.75,-6.18,-6.1,3.52,3.88); [kbox(f,'kolom',x0+x+.10,x0+x+.74,-6.20,-6.185,z,z+.72) for x in (0,.91) for z in (1.35,2.45)]
    kbox(f,'kolom',-.95,.95,-4.02,-3.9,5.0,7.1); kbox(f,'pintut',-.87,-.03,-4.06,-3.95,5.02,6.95); kbox(f,'pintut',.03,.87,-4.06,-3.95,5.02,6.95)
    for x in (-5.9,5.9): kbox(f,'kolom',x/5.9*3.4-.05,x/5.9*3.4+.05,-6.3,-6.2,4.1,4.72)
def cincin(h0,z0,h1,z1,m):      # kulit persegi miring
    a,c=psg(h0),psg(h1); B.add(m,[(*p,z0) for p in a]+[(*p,z1) for p in c],[(i,(i+1)%4,4+(i+1)%4,4+i) for i in range(4)])
    for k in range(4):      # garis sambungan panel
        f=putar(k); n=max(3,int(h0/.95)); [B.add('celah',[f(x*h0/n-.010,-h0-.004,z0),f(x*h0/n+.010,-h0-.004,z0),f(x*h1/n+.010,-h1-.004,z1),f(x*h1/n-.010,-h1-.004,z1)],[(0,1,2,3)]) for x in range(-n+1,n)]
def datar(h0,h1,z,m): a,c=psg(h0),psg(h1); B.add(m,[(*p,z) for p in a]+[(*p,z) for p in c],[(i,(i+1)%4,4+(i+1)%4,4+i) for i in range(4)])
cincin(4.0,6.9,5.3,7.65,'acp'); W_=(5.3,4.75,4.25,3.85,3.5); z=7.65
for i,h in enumerate(W_):
    cincin(h,z,h,z+.50,'acp'); nx=W_[i+1] if i<4 else 3.3; datar(h,nx-.30,z+.50,'acp'); cincin(nx-.30,z+.50,nx-.02,z+1.02,'gemas'); z+=1.02
ZS0=z; ZS1=21.2; prof=lambda t:2.62+.66*(1-t)**2.3; datar(3.5,3.2,ZS0,'acp'); NS=10
for k in range(4):
    f=putar(k)
    for i in range(NS):
        t0,t1=i/NS,(i+1)/NS; a,c=prof(t0),prof(t1); z0,z1=ZS0+(ZS1-ZS0)*t0,ZS0+(ZS1-ZS0)*t1
        for u0,u1,m,dd in ((-1,-.64,'gemas',.10),(-.64,.64,'acp',0),(.64,1,'gemas',.10)): B.add(m,[f(u0*a*1.0 if abs(u0)<1 else u0*(a+dd),-a-dd,z0),f(u1*a if abs(u1)<1 else u1*(a+dd),-a-dd,z0),f(u1*c if abs(u1)<1 else u1*(c+dd),-c-dd,z1),f(u0*c if abs(u0)<1 else u0*(c+dd),-c-dd,z1)],[(0,1,2,3)])
        for u in (-.64,.64): B.add('gemas',[f(u*a,-a,z0),f(u*a,-a-.1,z0),f(u*c,-c-.1,z1),f(u*c,-c,z1)],[(0,1,2,3)])
        if i%2==0: B.add('celah',[f(-.64*a,-a-.005,z0),f(.64*a,-a-.005,z0),f(.64*a,-a-.005,z0+.022),f(-.64*a,-a-.005,z0+.022)],[(0,1,2,3)])
        for u in (-.32,0,.32): B.add('celah',[f(u*a-.011,-a-.005,z0),f(u*a+.011,-a-.005,z0),f(u*c+.011,-c-.005,z1),f(u*c-.011,-c-.005,z1)],[(0,1,2,3)])
    yj=-prof(.72)-.16; zj=18.9; kbox(f,'gemas',-1.52,1.52,yj,-2.5,zj-1.52,zj+1.52); kbox(f,'acp',-1.34,1.34,yj-.02,-2.5,zj-1.34,zj+1.34); N=64
    ring=lambda r,y:[f(r*math.cos(2*math.pi*i/N),y,zj+r*math.sin(2*math.pi*i/N)) for i in range(N)]
    for (r0,y0),(r1,y1) in (((1.24,yj-.02),(1.24,yj-.20)),((1.24,yj-.20),(1.08,yj-.20)),((1.08,yj-.20),(1.08,yj-.05))): B.add('gemas',ring(r0,y0)+ring(r1,y1),[(i,(i+1)%N,N+(i+1)%N,N+i) for i in range(N)])
    B.add('jamm',ring(1.085,yj-.05),[tuple(range(N))],[[(.5+.46*math.cos(2*math.pi*i/N),.5+.46*math.sin(2*math.pi*i/N)) for i in range(N)]])
    for a_,l,w in ((math.radians(90-305),.56,.055),(math.radians(90-60),.86,.038)):      # jarum: 10.10
        d=(math.cos(a_),math.sin(a_)); n_=(-d[1],d[0]); B.add('besi',[f(d[0]*q+n_[0]*o,yj-.09,zj+d[1]*q+n_[1]*o) for q,o in ((-.16,-w),(l*.8,-w*1.1),(l,0),(l*.8,w*1.1),(-.16,w))],[(0,1,2,3,4)])
    B.add('besi',[f(.075*math.cos(i*.524),yj-.10,zj+.075*math.sin(i*.524)) for i in range(12)],[tuple(range(12))])
z=ZS1; V_=(2.85,3.12,3.42,3.74,4.1); pr_=2.62
for h in V_: cincin(pr_,z,h-.05,z+.62,'gemas'); datar(h-.05,h,z+.62,'acp'); cincin(h,z+.62,h,z+.94,'acp'); datar(h,h-.35,z+.94,'acp'); pr_=h-.35; z+=.94
prisma(B,psg(4.05),z-.02,z,'acp'); prisma(B,psg(1.9),z,z+.9,'acp'); [B.box('kaca2',-1.7,1.7,-1.7,1.7,z+.9,z+1.5)]; prisma(B,psg(1.85),z+1.5,z+1.6,'acp'); ZT=z+1.6
for p in psg(1.75): cap(B,'emas',(*p,ZT),(0,0,ZT+2.5),.05,.03,6)
for p,q in zip(psg(1.75),psg(1.75)[1:]+psg(1.75)[:1]): cap(B,'emas',(*p,ZT),(*q,ZT),.05,.05,6)
cap(B,'emas',(0,0,ZT),(0,0,ZT+3.9),.045,.015,8); TG=B.build('tugujam'); TG.location=(*TUGU,ZP); print('tinggi tugu',round(ZT+3.9,1))
# ---------- stadion (tribun barat, lintasan) ----------
B=Batch(); sx,sy=STAD; ov=lambda a,b_,n=72:[((a*math.cos(t)),b_*math.sin(t)+(1 if math.sin(t)>0 else -1)*40) for t in np.linspace(0,2*math.pi,n,endpoint=False)]
prisma(B,ov(56,56),.02,.06,'lintas'); prisma(B,ov(46,46),.06,.08,'soil'); P=ov(64,64); [B.quad('gputih',(*p,0),(*q,0),(*q,2.2),(*p,2.2)) for p,q in zip(P,P[1:]+P[:1])]
for r in (47.5,49,50.5,52,53.5): P=ov(r,r,96); Q=ov(r+.1,r+.1,96); B.add('putihcat',[(*p,.075) for p in P]+[(*q,.075) for q in Q],[(i,(i+1)%96,96+(i+1)%96,96+i) for i in range(96)])
NY=44; off=lambda y:-66-34*(1-(y/128)**2); Y_=np.linspace(-126,126,NY+1)
for a,c in zip(Y_,Y_[1:]):
    A_,C_=off(a),off(c)
    for k in range(22):      # undakan kursi, dua tingkat
        x0,x1=-k*.95-(3 if k>=11 else 0),-(k+1)*.95-(3 if k>=11 else 0); h=2.2+k*.62+(2.4 if k>=11 else 0); m='kursib' if k>2 and int(a//28)%3!=1 else ('kursim' if k<=2 else 'kursib'); m=m if (a%21)>1.4 else 'betonp'; B.quad(m,(A_+x0,a,h),(C_+x0,c,h),(C_+x1,c,h),(A_+x1,a,h)); B.quad(m,(A_+x0,a,h-.62),(C_+x0,c,h-.62),(C_+x0,c,h),(A_+x0,a,h))
    B.quad('gputih',(A_,a,0),(C_,c,0),(C_,c,2.0),(A_,a,2.0)); B.quad('gputih',(A_-10.45,a,8.2),(C_-10.45,c,8.2),(C_-13.4,c,11),(A_-13.4,a,11)); B.quad('kremt',(C_-25,c,0),(A_-25,a,0),(A_-25,a,20),(C_-25,c,20))
    R_=[(-26,19.5),(-22,23),(-15,25.6),(-7,26.8),(1,26.6)]
    for (x0,z0),(x1,z1) in zip(R_,R_[1:]): B.quad('atapm',(A_+x0,a,z0),(C_+x0,c,z0),(C_+x1,c,z1),(A_+x1,a,z1)); B.quad('rangkab',(C_+x0,c,z0-.5),(A_+x0,a,z0-.5),(A_+x1,a,z1-.5),(C_+x1,c,z1-.5))
for a in (-126,126): A_=off(a); B.add('gputih',[(A_,a,0),(A_-25,a,0),(A_-25,a,20),(A_,a,2.2)],[(0,1,2,3)])
ST=B.build('stadion'); ST.location=(sx,sy,ZS)
