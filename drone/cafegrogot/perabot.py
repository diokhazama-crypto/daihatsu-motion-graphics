# perabot & bagian bangunan tambahan yang dipakai banyak kafe
MT.update(merahk=mat('merahk',(.20,.045,.028),.38,coat=.4), mint=mat('mint',(.42,.60,.50),.45), putihk=mat('putihk',(.82,.82,.80),.4), coklatd=halus_mat('coklatd',(.36,.21,.12),(.31,.175,.10),.6,.6), pinkd=halus_mat('pinkd',(.80,.62,.53),(.75,.57,.48),.6,.6), rumputs=halus_mat('rumputs',(.040,.105,.030),(.070,.155,.040),14,.95,1.,90), papank=halus_mat('papank',(.34,.15,.065),(.24,.095,.04),3,.5,.3,30), ubinkr=mat('ubinkr',(.62,.52,.36),.18,spec=.7), semeng=halus_mat('semeng',(.13,.125,.125),(.08,.08,.082),1.2,.22,.1,20), batuan=halus_mat('batuan',(.50,.42,.34),(.33,.28,.23),4,.75,.6,30),
 kn1=mat('kn1',(.30,.05,.07),.85), kn2=mat('kn2',(.20,.12,.42),.85), kn3=mat('kn3',(.05,.28,.30),.85), kn4=mat('kn4',(.25,.25,.27),.85), merahl=mat('merahl',(.35,.015,.03),.4), kacabiru=mat('kacabiru',(.03,.10,.20),.05,spec=1,coat=1), sofac=mat('sofac',(.40,.22,.10),.6)); MT['kuningny']=mat('kuningny',(.9,.45,.0),.4,ealways=.42,ecol=(1,.50,.0)); MT['merahny']=mat('merahny',(.35,.01,.02),.4,ealways=.16,ecol=(.8,.01,.03)); pend('bohl',(1,.62,.26),22)
def jalan(y0,y1,kx=0,x0=-60,x1=60):      # aspal selebar y0..y1 + bahu beton & garis putus
    b=Batch(); b.quad('aspalm',(x0,y0,0),(x1,y0,0),(x1,y1,0),(x0,y1,0)); m=(y0+y1)/2; [b.quad('putihcat',(x,m-.06,.006),(x+2,m-.06,.006),(x+2,m+.06,.006),(x,m+.06,.006)) for x in range(int(x0),int(x1),5)]
    b.box('semen',x0,x1,y0-1.2,y0,-.2,.10); b.quad('soil',(-90,-90,-.03),(90,-90,-.03),(90,90,-.03),(-90,90,-.03)); b.build('jalan')
    for x in (-12+kx,14+kx): lampu_((x,y1+.5,7.3),1300,(1,.78,.50),.15,(x+1,m+1,0),122)
def seng(b,m,p0,p1,z0,z1,jr=.16,t=.035):      # dinding seng bergelombang tegak dari p0 ke p1 (x,y)
    L=math.hypot(p1[0]-p0[0],p1[1]-p0[1]); u=((p1[0]-p0[0])/L,(p1[1]-p0[1])/L); nn=(u[1],-u[0]); n=int(L/jr); pr=None
    for k in range(n):
        for f,o in ((0,0),(.35,0),(.5,1),(.85,1)):
            s=(k+f)*L/n; q=(p0[0]+u[0]*s+nn[0]*t*o,p0[1]+u[1]*s+nn[1]*t*o)
            if pr: b.quad(m,(*pr,z0),(*q,z0),(*q,z1),(*pr,z1))
            pr=q
    b.quad(m,(*pr,z0),(*p1,z0),(*p1,z1),(*pr,z1))
def untai(b,p0,p1,n,tur=.35,cahaya=0,en=9):      # untaian bohlam
    P=[tuple(p0[i]+(p1[i]-p0[i])*k/n-(tur*4*(k/n)*(1-k/n) if i==2 else 0) for i in range(3)) for k in range(n+1)]
    for k in range(n): cap(b,'hitam',P[k],P[k+1],.006,.006,5)
    for k in range(1,n):
        x,y,z=P[k]; b.cyl('hitam',x,y,.016,.016,z-.07,z,8); [b.cyl('bohl',x,y,.034*math.sin(pi*(j+.15)/5.3),.034*math.sin(pi*(j+1.15)/5.3),z-.145+.016*j,z-.129+.016*j,10) for j in range(5)]
        if cahaya and k%cahaya==cahaya//2: lampu_((x,y,z-.2),en,(1,.70,.38),.06)
def _picnic(b):      # meja kayu panjang merah tua + dua bangku
    b.box('merahk',-.95,.95,-.36,.36,.72,.77); [b.box('hitam',-.95,.95,y-.003,y+.003,.77,.772) for y in (-.18,0,.18)]
    for y in (-.66,.66): b.box('merahk',-.90,.90,y-.15,y+.15,.42,.46); [b.box('merahk',x-.04,x+.04,y-.13,y+.13,0,.42) for x in (-.72,.72)]
    for x in (-.78,.78): b.box('merahk',x-.04,x+.04,-.30,.30,0,.72)
    b.box('merahk',-.78,.78,-.03,.03,.25,.33)
def _kawat(m):       # kursi kawat/plastik modern
    def f(b):
        for x in (-.19,.19): cap(b,'putihk',(x,-.19,0),(x*.8,-.13,.44),.010,.010,6); cap(b,'putihk',(x,.21,0),(x*.8,.15,.44),.010,.010,6)
        b.box(m,-.22,.22,-.21,.19,.435,.455); N=11
        for k in range(N+1): a=-.12*pi+k/N*1.24*pi; c,s=math.cos(a),math.sin(a); q=.18+.26*max(0,s)**1.2; b.obox(m,.235*c,.02+.20*s,.030,.012,.45,.45+q,a+pi/2); k<N and cap(b,m,(.235*c,.02+.20*s,.45+q),(.235*math.cos(a+1.24*pi/N),.02+.20*math.sin(a+1.24*pi/N),.45+.18+.26*max(0,math.sin(a+1.24*pi/N))**1.2),.012,.012,5)
    return f
def _bulatkaca(b): b.cyl('putihk',0,0,.40,.40,.70,.715,32); b.cyl('kacat',0,0,.385,.385,.715,.722,32); [cap(b,'putihk',(.30*math.cos(a),.30*math.sin(a),.70),(.26*math.cos(a+.5),.26*math.sin(a+.5),0),.011,.011,6) for a in (0,pi/2,pi,1.5*pi)]
def _putihl(b): b.box('putihk',-.62,.62,-.34,.34,.70,.735); [cap(b,'putihk',(x,y,.70),(x*1.02,-y,.02),.014,.014,6) for x in (-.50,.50) for y in (-.27,.27)]
def _rendah(b): b.box('merahk',-.75,.75,-.38,.38,.30,.35); [b.box('merahk',x-.035,x+.035,y-.035,y+.035,0,.30) for x in (-.66,.66) for y in (-.30,.30)]; b.obox('kayum',.45,.05,.10,.06,.35,.37); b.obox('kayum',.45,.05,.09,.015,.37,.50)
def _bantal(m):      # beanbag: gundukan berujung lancip ke belakang
    def f(b):
        N,K=22,12; V=[]
        for j in range(K+1):
            u=j/K; z=.78*u; r=.46*(1-u**2.1)**.62*(1+.10*math.sin(pi*u)); yy=.36*u**2.2
            V+=[(r*math.cos(2*pi*i/N)*(1+.035*math.sin(5*2*pi*i/N)),yy+r*.95*math.sin(2*pi*i/N),z) for i in range(N)]
        b.add(m,V,[(j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i) for j in range(K) for i in range(N)])
    return f
P_.update(pn=jadi(_picnic,'pn'),km=jadi(_kawat('mint'),'km'),kw=jadi(_kawat('putihk'),'kw'),bw=jadi(_bulatkaca,'bw'),ml=jadi(_putihl,'ml'),rd=jadi(_rendah,'rd'),**{f'b{k}':jadi(_bantal(f'kn{k}'),f'b{k}',(f'kn{k}',)) for k in (1,2,3,4)})
exec(compile(open(D0+'/penajam/pohon.py').read().split("MANGGA=")[0],'pohon','exec'))
def setapak(b,x0,x1,y0,y1,z,g,r=.19):      # jalan setapak batu alam pecah, rapat, tidak saling menumpuk
    ny=round((y1-y0)/(r*1.62)); nx=round((x1-x0)/(r*1.86))
    for j in range(ny):
        for i in range(nx): cx=x0+(i+.5+(.25 if j%2 else -.25))*(x1-x0)/nx+g.uniform(-.015,.015); cy=y0+(j+.5)*(y1-y0)/ny+g.uniform(-.012,.012); V=[(cx+r*g.uniform(.92,1.03)*math.cos(pi/6+q*pi/3),cy+r*g.uniform(.92,1.03)*math.sin(pi/6+q*pi/3),z) for q in range(6)]; b.add('batuan',V,[tuple(range(6))])
def rimbun(seed,H=6.,lebar=1.1): return pohon(seed,H,(5,4,3,3),56,.17,.040,.46,.35,.75,[(.045,.15,.018),(.07,.21,.025),(.11,.28,.03)],lebar,.15)
def mesin(b,x,y,z):      # mesin espresso + penggiling
    b.box('logam',x-.36,x+.36,y-.24,y+.24,z+.06,z+.48); b.box('hitam',x-.38,x+.38,y-.26,y+.26,z+.44,z+.50); b.box('hitam',x-.34,x+.34,y-.30,y-.10,z,z+.06); [cap(b,'hitam',(x+s,y-.25,z+.28),(x+s,y-.42,z+.25),.018,.022,8) for s in (-.17,.17)]; [b.cyl('putihd',x-.25+k*.12,y,.03,.042,z+.50,z+.56,14) for k in range(5)]; b.box('hitam',x+.50,x+.66,y-.1,y+.1,z,z+.34); b.cyl('kacab',x+.58,y,.05,.10,z+.34,z+.52,16); b.cyl('kayug',x+.58,y,.05,.08,z+.35,z+.45,16)
def botol(b,x0,x1,y,z,n,g): [(lambda x,h,m:(b.cyl(m,x,y,.032,.032,z,z+h,12),b.cyl(m,x,y,.032,.012,z+h,z+h+.05,12),b.cyl('hitam',x,y,.013,.013,z+h+.05,z+h+.08,8)))(x0+(x1-x0)*k/(n-1),g.uniform(.14,.20),g.choice(('marun','kayug','hijaub','kertas','kuningl','gelapb'))) for k in range(n)]
MT['gelapb']=mat('gelapb',(.02,.02,.03),.15,coat=1); 'logam' in MT or MT.update(logam=mat('logam',(.6,.61,.63),.22,1))
