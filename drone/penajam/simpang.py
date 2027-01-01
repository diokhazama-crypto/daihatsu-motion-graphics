# Pembuka video: simpang Silkar (Petung) menurut Street View. Jalan dari arah Petung menurun ke simpang; kanan: Optik Semesta, Sonic Chicken, Indomaret, Trubus Steel;
# kiri: baliho, Qhyla Cell, warung, MFC. u = jarak dari titik foto Street View ke arah dealer (x = SPX-u). Semua bersih tanpa noda.
def sm(n,**k): MT[n]=mat(n,(1,1,1),k.pop('r',.45),tex='smp_'+n,etex='smp_'+n,ealways=k.pop('e',.10),**k)
for n_ in ('sonic','sonic2','indo','indo2','indo3','jotun','trubus','optik','optik2','laundry','qhyla','mfc','gate','vivo','baliho'): sm(n_,coat=.35)
for n_ in ('steak','super','hati','simpang','ubin'): sm(n_,e=.06)
sm('rak',e=.35); sm('menu',e=.7)
MT.update(merahs=mat('merahs',(.60,.020,.028),.42,coat=.2), abubiru=halus_mat('abubiru',(.42,.53,.60),(.38,.49,.56),.5,.6), krems=halus_mat('krems',(.80,.72,.56),(.75,.67,.51),.5,.6), kusen=mat('kusen',(.80,.81,.80),.4), ruang=mat('ruang',(.58,.50,.40),.6), ruangp=mat('ruangp',(.82,.82,.80),.5,ealways=.25), ubinl=mat('ubinl',(.62,.60,.56),.12,spec=.7), kacat=mat('kacat',(.10,.14,.17),.03,spec=1,coat=1), pinks=halus_mat('pinks',(.84,.40,.42),(.79,.36,.38),.5,.55), kayus=mat('kayus',(.16,.085,.050),.55), hijaul=mat('hijaul',(.36,.60,.08),.5), lampus=mat('lampus',(1,1,1),.4,ealways=2.2,ecol=(1,.97,.92)), oranyer=halus_mat('oranyer',(.84,.46,.17),(.78,.41,.14),.5,.6), birus=halus_mat('birus',(.10,.34,.62),(.08,.29,.55),.5,.5), batako=halus_mat('batako',(.50,.30,.22),(.45,.26,.19),.7,.7), payb=mat('payb',(.05,.22,.62),.6), payk=mat('payk',(.90,.62,.08),.6), rumputs=MT['soil'])
MT['gmr2']=genteng_mat('gmr2',(.30,.045,.035),(.58,.12,.08)); MT['sengp2']=genteng_mat('sengp2',(.42,.44,.45),(.66,.68,.69),True); MT['sengm']=genteng_mat('sengm',(.34,.07,.05),(.62,.16,.12),True); MT['sengbi']=genteng_mat('sengbi',(.20,.36,.50),(.36,.55,.70),True)
W_=Batch(); N0=N; N=W_; rs=random.Random(31)
def px(m,x0,x1,y,z0,z1,s_=-1,tb=.10,rangka='besi',b=W_):      # papan bertekstur; s_=-1 menghadap -y (sisi kanan), +1 menghadap +y (sisi kiri)
    b.box(rangka,x0-.05,x1+.05,*sorted((y,y-s_*tb)),z0-.05,z1+.05); f=y+s_*.012; q=[(x0,f,z0),(x1,f,z0),(x1,f,z1),(x0,f,z1)]
    b.quad(m,*q,UVF) if s_<0 else b.quad(m,q[1],q[0],q[3],q[2],UVF)
def py(m,x,y0,y1,z0,z1,b=W_,tb=.16,rangka='besi'):      # papan dua muka menghadap sepanjang jalan
    b.box(rangka,x-tb/2,x+tb/2,y0-.05,y1+.05,z0-.05,z1+.05); e=tb/2+.008; b.quad(m,(x+e,y0,z0),(x+e,y1,z0),(x+e,y1,z1),(x+e,y0,z1),UVF); b.quad(m,(x-e,y1,z0),(x-e,y0,z0),(x-e,y0,z1),(x-e,y1,z1),UVF)
def atapm(m,x0,x1,ya,za,yb,zb,t=.05,b=W_):      # atap miring seng (a = depan)
    L=math.hypot(yb-ya,zb-za); q=[(x0,ya,za),(x1,ya,za),(x1,yb,zb),(x0,yb,zb)]; q=q if yb>ya else [q[1],q[0],q[3],q[2]]; b.add(m,q,[(0,1,2,3)],[[(0,0),(x1-x0,0),(x1-x0,L),(0,L)]]); b.add('krangkas',[(x,y,z-t) for x,y,z in q],[(3,2,1,0)]); b.quad('krangkas',(x0,ya,za-.12),(x1,ya,za-.12),(x1,ya,za+.01),(x0,ya,za+.01))
MT['krangkas']=mat('krangkas',(.045,.045,.05),.5)
def pagarb(x0,x1,y,z,h,b=W_,jl=.13,m='abu'):      # pagar balkon besi
    b.box(m,x0,x1,y-.025,y+.025,z+h-.05,z+h); b.box(m,x0,x1,y-.02,y+.02,z+.08,z+.12)
    for k in range(int((x1-x0)/jl)+1): b.box(m,x0+k*jl-.008,x0+k*jl+.008,y-.008,y+.008,z+.1,z+h-.03)
def mejak(x,y,z,b=W_,c='kusen',k='merahs'):      # meja makan + 4 kursi
    b.box(c,x-.55,x+.55,y-.35,y+.35,z+.72,z+.75); [cap(b,'abu',(x+p*.45,y+q*.27,z),(x+p*.45,y+q*.27,z+.72),.018,.018,6) for p in (-1,1) for q in (-1,1)]
    for p in (-1,1):
        for q in (-1,1): u,v=x+p*.28,y+q*.62; b.box(k,u-.19,u+.19,v-.19,v+.19,z+.43,z+.46); b.box(k,u-.19,u+.19,*sorted((v+q*.17,v+q*.20)),z+.55,z+.88); [cap(b,'abu',(u+a*.16,v+c_*.16,z),(u+a*.16,v+c_*.16,z+.43),.012,.012,5) for a in (-1,1) for c_ in (-1,1)]
# ---------- jalan menurun dari arah Petung, Jl. Silkar, tanah & trotoar ----------
J=Batch(); xs_=[205+3.0*k for k in range(99)]
for a,b_ in zip(xs_,xs_[1:]):
    za,zb_=tz(a),tz(b_); J.quad('aspal2',(a,-5.4,za+.02),(b_,-5.4,zb_+.02),(b_,3.6,zb_+.02),(a,3.6,za+.02))
    for y0,y1 in ((3.6,3.85),(-5.65,-5.4)): J.quad('beton',(a,y0,za+.045),(b_,y0,zb_+.045),(b_,y1,zb_+.045),(a,y1,za+.045))
    for y0 in (3.30,-5.10): J.quad('putihcat',(a+.3,y0-.05,tz(a+.3)+.026),(a+2.2,y0-.05,tz(a+2.2)+.026),(a+2.2,y0+.05,tz(a+2.2)+.026),(a+.3,y0+.05,tz(a+.3)+.026))
for k in range(44): a=206+k*6.5; J.quad('kuningcat',(a,-.965,tz(a)+.032),(a+3.2,-.965,tz(a+3.2)+.032),(a+3.2,-.835,tz(a+3.2)+.032),(a,-.835,tz(a)+.032))
for i in range(50):                # bukit di kedua sisi
    a,b_=200+i*8.0,208+i*8.0
    for y0,y1 in ((3.85,24),(24,70),(70,300),(-24,-5.65),(-70,-24),(-300,-70)): J.quad('soil',(a,y0,tz(a)-.05),(b_,y0,tz(b_)-.05),(b_,y1,tz(b_)-.05),(a,y1,tz(a)-.05))
# mulut & badan Jl. Silkar
M_=[(JSX-11,-5.4),(JSX+11,-5.4)]; kl=[(JSX-3.4-7.6*(1-math.sin(t_))**1.0,-5.4-7.6*(1-math.cos(t_))) for t_ in np.linspace(0,math.pi/2,10)]; kr_=[(2*JSX-x,y) for x,y in kl]
for p,q,r_,s_ in zip(kl,kl[1:],kr_[1:],kr_): J.quad('aspal2',(p[0],p[1],.02),(q[0],q[1],.02),(r_[0],r_[1],.02),(s_[0],s_[1],.02))
J.quad('aspal2',(JSX-3.4,-300,.02),(JSX+3.4,-300,.02),(JSX+3.4,-13,.02),(JSX-3.4,-13,.02))
for K_ in (kl,kr_):
    sg=-1 if K_ is kl else 1
    for p,q in zip(K_,K_[1:]): J.quad('beton',*( [(p[0]+sg*.25,p[1],.045),(p[0],p[1],.045),(q[0],q[1],.045),(q[0]+sg*.25,q[1],.045)]))
    J.box('beton',*sorted((JSX+sg*3.4,JSX+sg*3.65)),-300,-13,-.05,.045)
for k in range(30): J.quad('putihcat',(JSX-.05,-16-k*6,.026),(JSX+.05,-16-k*6,.026),(JSX+.05,-13.4-k*6,.026),(JSX-.05,-13.4-k*6,.026))
J.quad('putihcat',(JSX-3.1,-9.2,.027),(JSX-.1,-9.2,.027),(JSX-.1,-8.85,.027),(JSX-3.1,-8.85,.027))      # garis henti
J.box('beton',131.5,176,3.85,13.0,-.1,.09); J.box('beton',96,131.5,10.5,26.5,-.1,.62,top='paving'); J.box('beton',150,176,13,22,-.1,.16); J.box('beton',131.5,146.4,13,18,-.1,.10)
for x in np.arange(134,176,3.0): J.box('abu',x-.006,x+.006,3.9,13,.09,.0915)
J.box('abu',131.5,176,8.4,8.412,.09,.0915)
J.box('beton',84,176,-14.2,-5.65,-.1,.07); J.box('beton',84,131.5,3.85,6.2,-.1,.07)
J.add('beton',[(109,3.9,.075),(119,3.9,.075),(119,10.6,.622),(109,10.6,.622)],[(0,1,2,3)]); [J.add('beton',[(x_,3.9,-.05),(x_,10.6,-.05),(x_,10.6,.622),(x_,3.9,.075)],[(0,1,2,3)]) for x_ in (109,119)]           # landaian Indomaret
for a,b_ in ((97,108.6),(119.4,131)): J.box('batako',a,b_,10.35,10.6,0,1.05); J.box('beton2',a-.05,b_+.05,10.3,10.65,1.05,1.12)
J.build('jalansimpang')
# ---------- Sonic Chicken: dua lantai abu-biru, kanopi baja hitam, kusen putih, tiang merah ----------
def sonic(x0,x1):
    b=W_; yf=18.0; z=.34; zt=3.95; b.box('batako',x0,x1,yf-1.1,yf+.1,0,z); b.box('ubinl',x0+.2,x1-.2,yf-.1,yf+9,.2,z)
    b.box('ruang',x0,x1,yf+8.9,yf+9.1,z,zt); b.box('krems',x1-.35,x1,yf,yf+9,0,zt); b.box('ruang',x1-.36,x1-.35,yf,yf+8.9,z,zt); b.box('krems',x0,x0+.18,yf+1.6,yf+9,0,zt); b.box('ruangp',x0,x1,yf,yf+9,zt-.06,zt)
    for x,w in ((x0+.05,.38),(x0+6.9,.42),(x1-.45,.52)): b.box('merahs',x,x+w,yf-.18,yf+.30,z,zt)
    b.box('merahs',x0,x1,yf-.05,yf+.25,zt-.42,zt); xk0,xk1=x0+7.32,x1-.45                              # kaca lima lajur berkusen putih
    b.box('kacat',xk0,xk1,yf+.10,yf+.13,z+.05,zt-.42)
    for k in range(6): x=xk0+(xk1-xk0)*k/5; b.box('kusen',x-.035,x+.035,yf+.05,yf+.16,z,zt-.42)
    for h in (z+.03,z+.95,z+2.35,zt-.45): b.box('kusen',xk0,xk1,yf+.05,yf+.16,h-.03,h+.03)
    px('menu',x0+1.0,x0+4.2,yf+8.86,2.2,3.45,-1,.04); b.box('merahs',x0+.8,x0+5.2,yf+6.2,yf+6.9,z,z+1.0); b.box('kusen',x0+.7,x0+5.3,yf+6.1,yf+7.0,z+1.0,z+1.06); b.box('kacab',x0+1.0,x0+3.0,yf+6.3,yf+6.8,z+1.06,z+1.55); [b.cyl('oranyetua',x0+1.2+k*.22,yf+6.55,.09,.07,z+1.08,z+1.2,8) for k in range(8)]
    b.box('kusen',x0+5.5,x0+6.5,yf+8.2,yf+8.9,z,z+1.9); b.box('kacat',x0+5.58,x0+6.42,yf+8.18,yf+8.2,z+.2,z+1.8)
    for X,Y in ((x0+1.6,yf+1.5),(x0+3.9,yf+1.6),(x0+2.5,yf+3.9),(x0+5.3,yf+3.7),(x0+8.8,yf+1.7),(x0+11.3,yf+1.9),(x0+9.9,yf+4.0)): mejak(X,Y,z)
    q=24; V=[(x0+9.9+.62*math.cos(k*math.tau/q),yf+.085,z+1.66+.62*math.sin(k*math.tau/q)) for k in range(q)]; b.add('sonic2',V,[tuple(range(q))],[[(.5+.46*math.cos(k*math.tau/q),.5+.46*math.sin(k*math.tau/q)) for k in range(q)]])
    # kanopi: tiang, kuda-kuda, lampu neon
    yc=11.7; atapm('sengp2',x0-1.0,x1+.1,yc,3.62,yf+.1,4.18); xs=[x0-.6,x0+3.0,x0+6.6,x0+10.2,x1-.3]
    for x in xs:
        for Y,h in ((yc+.5,3.55),(yf-2.6,3.85)): b.box('krangkas',x-.055,x+.055,Y-.055,Y+.055,0,h); b.box('beton2',x-.14,x+.14,Y-.14,Y+.14,0,.12)
        b.box('krangkas',x-.035,x+.035,yc+.1,yf,3.42,3.52); [cap(b,'krangkas',(x+s*.75,yc+.5,3.45),(x,yc+.5,2.7),.03,.03,6) for s in (-1,1)]; cap(b,'krangkas',(x,yc+1.35,3.45),(x,yc+.5,2.7),.03,.03,6)
    b.box('krangkas',x0-1.0,x1+.1,yc+.42,yc+.52,3.40,3.50); b.box('krangkas',x0-1.0,x1+.1,yf-2.65,yf-2.55,3.68,3.78)
    for k in range(5): x=x0+.4+k*2.6; b.box('putihcat',x,x+1.25,yc+.02,yc+.08,3.36,3.43); b.box('lampus',x+.04,x+1.21,yc+.03,yc+.07,3.33,3.36)
    px('steak',x0+6.3,x0+11.9,yc+.36,1.92,3.36,-1,.02,'putihcat'); px('super',x0-.9,x0+3.0,yc+.36,2.0,3.38,-1,.02,'putihcat'); px('sonic',x0-1.0,x0+5.2,yc+.05,3.78,5.02,-1,.16); [cap(b,'krangkas',(x,yc+.2,3.6),(x,yc+1.4,4.9),.03,.03,6) for x in (x0-.4,x0+2.2,x0+4.8)]
    # lantai dua + balkon
    z2=4.3; b.box('beton2',x0-.1,x1+.1,yf-.2,yf+9.2,zt,z2); y2=yf+2.0; b.box('abubiru',x0+.4,x1,y2,yf+9,z2,7.5); pagarb(x0-.05,x1+.05,yf-.12,z2,1.12); b.box('kacab',x0,x1,yf-.07,yf-.06,z2+.05,z2+.55)
    for k in range(6):
        x=x0+1.1+k*2.02; lebar=1.1 if k==2 else .62; b.box('kusen',x-.1,x+lebar+.1,y2-.05,y2,z2+(0 if k==2 else .75),z2+2.38); b.box('birus' if k%2 else 'kacat',x,x+lebar,y2-.07,y2-.04,z2+(.05 if k==2 else .85),z2+1.85); b.box('kacat',x,x+lebar,y2-.07,y2-.04,z2+1.98,z2+2.28); b.box('kusen',x-.16,x+lebar+.16,y2-.10,y2,z2+2.38,z2+2.46)
    b.box('kusen',x0+.3,x0+.72,y2-.12,y2+.3,z2,7.5); b.box('kusen',x1-.35,x1+.07,y2-.12,y2+.3,z2,7.5)
    atapm('sengp2',x0-.5,x1+.7,yf-1.3,7.35,yf+1.0,7.75); atapm('sengp2',x0-.5,x1+.7,yf+1.0,7.75,yf+4.5,8.0); [cap(b,'krangkas',(x,yf-.1,z2),(x,yf-.1,7.45),.04,.04,8) for x in (x0+.1,x0+4.6,x0+9.1,x1)]
    for x in np.arange(x0-.3,x1+.6,1.15): b.box('krangkas',x-.02,x+.02,yf-1.25,yf+1.0,7.28,7.33)
    pel(b,'gmr2',(x0+x1)/2,yf+5.6,x1-x0+.2,7.2,7.5,2.1,'x',.6,'abubiru'); b.box('putihcat',x1-.1,x1+.35,yf-.35,yf+.1,0,zt+.1)
    for k in range(7):
        kk=('scoopy','vario','nmax','vario','stylo','scoopy','nmax')[k]; motor(kk,x0+1.0+k*1.75+rs.uniform(-.15,.15),15.0+rs.uniform(-.25,.25),.10,math.pi/2+rs.uniform(-.13,.13),'b' if k%2 and kk!='stylo' else '')
SX0=132.4; sonic(SX0,SX0+13.6)
W_.box('krangkas',130.3,130.5,6.9,7.1,0,5.3); py('sonic2',130.4,5.9,8.1,3.05,5.25); [cap(W_,'kayutua',(132.0,10.4,0),(132.0,10.4,8.6),.12,.09,10)]
# ---------- jalan masuk menanjak + rumah oranye ----------
W_.add('beton',[(146.4,12.6,.10),(151.0,12.6,.10),(151.0,31,1.9),(146.4,31,1.9)],[(0,1,2,3)]); W_.box('krems',151.0,151.2,13.5,31,0,2.9); W_.box('beton2',146.2,146.4,18,31,0,1.3)
W_.box('oranyer',143.5,153.5,34,43,0,5.0); lim(W_,'gmr2',148.5,38.5,10,9,5.0,2.3,.8); W_.box('oranyer',145.4,145.75,31.3,31.65,1.9,4.5); W_.box('oranyer',151.2,151.55,31.3,31.65,1.9,4.5); W_.box('beton2',143.5,153.5,31,34,0,1.9); pel(W_,'gmr2',148.5,32.6,6.4,3.0,4.5,1.5,'y',.5,'kayus'); jdl(W_,145.2,147.4,34,2.5,4.1,-1,'kusen',3); jdl(W_,149.7,151.9,34,2.5,4.1,-1,'kusen',3); W_.box('kayus',148.0,149.0,33.9,34,1.9,4.1)
# ---------- Smith Laundry + Optik Semesta: bawah putih-merah muda, atas kayu ----------
def optik(x0,x1):
    b=W_; y=13.2; z=.34; b.box('beton2',x0,x1,y-.5,y+10,0,z); b.box('cat',x0,x1,y+2.0,y+11,z,3.3); b.box('pinks',x0-.05,x1+.05,y-.25,y+2.2,3.3,4.05); b.box('kayus',x0,x1,y-.2,y+2.1,3.24,3.3)
    for k in range(5): x=x0+6.3+k*(x1-x0-6.8)/4; b.box('cat',x-.19,x+.19,y-.15,y+.23,z,3.3)
    b.box('cat',x0,x0+.3,y-.15,y+.2,z,3.3); b.box('kusen',x0+.3,x0+5.9,y+.5,y+.58,z,3.3); b.box('rak',x0+.5,x0+5.7,y+1.9,y+1.95,z,2.9)
    for k in range(4): a=x0+.42+k*1.36; b.box('kacat',a,a+1.24,y+.46,y+.5,z+.12,2.55); b.box('kacat',a,a+1.24,y+.46,y+.5,2.65,3.2)
    for k in range(4):
        a=x0+6.9+k*(x1-x0-6.8)/4; b.box('merahs',a,a+.28,y+1.93,y+2.0,z,2.75); b.box('merahs',a+1.95,a+2.23,y+1.93,y+2.0,z,2.75); b.box('merahs',a,a+2.23,y+1.93,y+2.0,2.75,2.95); b.box('kacat',a+.28,a+1.95,y+1.95,y+2.0,z,2.75); b.box('ruangp',a+.4,a+1.8,y+1.94,y+1.95,1.2,1.24); b.box('ruangp',a+.4,a+1.8,y+1.94,y+1.95,1.8,1.84)
    px('laundry',x0+.1,x0+5.9,y-.42,3.15,4.5,-1); px('optik',x0+8.2,x0+14.6,y-.42,3.05,4.55,-1)
    zb=4.05; b.box('kayus',x0+2,x1-.6,y+2.6,y+11,zb,6.9); 
    for k in range(int((x1-x0)/.17)): x=x0+k*.17; b.box('kayutua',x,x+.11,y-.15,y-.09,zb+.1,zb+1.02)
    b.box('kayus',x0,x1,y-.19,y-.05,zb+1.0,zb+1.08); b.box('kayus',x0,x1,y-.17,y-.07,zb+.12,zb+.2)
    for k in range(7): x=x0+.1+k*(x1-x0-.3)/6; b.box('kayus',x-.08,x+.08,y-.2,y-.02,zb,6.9)
    for k in range(3): jdl(b,x0+4+k*4.6,x0+5.6+k*4.6,y+2.6,zb+.8,zb+2.2,-1,'kayutua',2)
    b.box('kusen',x0+9.0,x0+9.9,y+2.25,y+2.6,zb+1.9,zb+2.5); pel(b,'gmr2',(x0+x1)/2,y+5.3,x1-x0,11,6.9,2.5,'x',.8,'kayus'); pel(b,'gmr2',x1-5.2,y+2.3,6.0,5.6,6.9,2.7,'y',.7,'kayus')
    for k in range(3): cap(b,'kayutua',(x1-5.2,y-1.1,9.35),(x1-5.2+(-2.4,0,2.4)[k],y-1.1,7.1),.07,.07,6)
    for k in range(3): motor(('vario','scoopy','nmax')[k],x0+(1.3,9.4,16.0)[k],y-1.35,.16,math.pi/2+.2*(k-1),'b' if k==1 else '')
optik(151.9,171.6); W_.box('merahs',172.8,172.95,6.9,7.05,0,4.7); W_.box('merahs',172.8,172.95,9.5,9.65,0,4.7); py('optik2',172.87,7.0,9.6,2.7,4.65,rangka='putihcat'); [W_.box('besi',174.3,174.4,y_,y_+.08,0,2.6) for y_ in (5.9,7.1)]; py('hati',174.35,5.6,7.4,1.2,2.55,tb=.05)
for y_ in (6.7,7.3,7.9): W_.cyl('kuning',170.2+(y_-6.7)*.9,y_,.07,.07,.09,1.1,10); [W_.cyl('hitamk2',170.2+(y_-6.7)*.9,y_,.073,.073,.25+k*.3,.40+k*.3,10) for k in range(3)]
cap(W_,'besi',(169.0,6.1,0),(169.0,6.1,6.3),.07,.06,10); W_.box('hitamk2',168.85,169.15,5.7,6.0,4.5,5.5); [W_.cyl('hitamk',169.0,5.68,.10,.10,z_,z_+.02,10) for z_ in ()]
for k,c_ in enumerate((('tail'),('amber'),('hijaur'))): cakram(W_,c_,169.0,5.69,5.3-k*.32,.10,.012,16)
cap(W_,'besi',(177.5,5.0,0),(177.5,5.0,2.9),.035,.035,8); W_.add('simpang',[(177.56,5.0,2.0),(177.56,5.62,2.62),(177.56,5.0,3.24),(177.56,4.38,2.62)],[(0,1,2,3)],[UVF]); W_.add('besi',[(177.5,5.0,2.0),(177.5,4.38,2.62),(177.5,5.0,3.24),(177.5,5.62,2.62)],[(0,1,2,3)])
# ---------- Indomaret + papan tiang ----------
def indomaret(x0,x1,y):
    b=W_; z=.62; b.box('cat',x0,x1,y,y+12,z,5.6,top='beton'); b.box('kusen',x0+.3,x1-.3,y-.06,y+.02,z,3.35)
    n=7
    for k in range(n):
        a=x0+.42+k*(x1-x0-.84)/n; c=a+(x1-x0-.84)/n-.08; b.box('kacat',a,c,y-.085,y-.06,z+.08,2.6) if k!=3 else b.box('kacat',a+.04,c-.04,y-.11,y-.08,z+.03,2.6); b.box('kacat',a,c,y-.085,y-.06,2.7,3.25)
        if k!=3: b.quad('rak',(a+.05,y-.092,z+.25),(c-.05,y-.092,z+.25),(c-.05,y-.092,2.0),(a+.05,y-.092,2.0),[(k/7,0),(k/7+.14,0),(k/7+.14,.8),(k/7,.8)])
    b.box('kusen',x0-.15,x1+.15,y-1.7,y,3.38,3.5); [b.box('lampus',x0+.9+k*2.5,x0+2.0+k*2.5,y-1.1,y-.95,3.365,3.38) for k in range(int((x1-x0)/2.5))]
    px('indo2',x0-.1,x1+.1,y-1.72,3.5,4.72,-1,.25,'kusen'); px('indo',x1+.5,x1+2.3,y-1.0,2.6,3.2,-1) if 0 else None
    [b.box('birus',x0-.02,x0+.32,y-.14,y+.1,z,3.4),b.box('birus',x1-.32,x1+.02,y-.14,y+.1,z,3.4)]
    for k in range(3): X=x0+1.5+k*3.9; b.quad('putihcat',(X-.05,y-6.5,z+.004),(X+.05,y-6.5,z+.004),(X+.05,y-2.2,z+.004),(X-.05,y-2.2,z+.004))
    for X,Y,m1,m2 in ((x1+1.9,y-3.6,'payb','payk'),(x1+4.5,y-2.6,'payk','payb')):              # payung meja kedai depan toko
        cap(b,'kusen',(X,Y,z),(X,Y,z+2.35),.025,.025,8); b.cyl('kusen',X,Y,.45,.45,z+.70,z+.74,18)
        for k in range(8): a,c=k*math.tau/8,(k+1)*math.tau/8; b.add(m1 if k%2 else m2,[(X,Y,z+2.45),(X+1.35*math.cos(a),Y+1.35*math.sin(a),z+2.0),(X+1.35*math.cos(c),Y+1.35*math.sin(c),z+2.0)],[(0,1,2)]); k%2 or b.box('merahs',X+.85*math.cos(a)-.18,X+.85*math.cos(a)+.18,Y+.85*math.sin(a)-.18,Y+.85*math.sin(a)+.18,z+.42,z+.46)
indomaret(114.5,127.0,24.0)
for q in (7.3,11.9): cap(W_,'krems',(121.5,q,0),(121.5,q,9.2),.13,.11,12)
py('indo',121.5,7.45,11.75,7.0,8.75,tb=.30,rangka='krems'); py('indo3',121.5,7.45,11.75,5.55,6.85,tb=.26,rangka='krems'); W_.box('krems',121.44,121.56,7.2,12.0,9.1,9.25)
put_car(117.2,19.4,math.pi/2,.63,'sigra',(.86,.87,.88)); put_car(121.3,19.2,math.pi/2,.63,'ayla',(.90,.55,.02)); [motor(a_,x_,20.6,.62,math.pi/2+.1,v_) for a_,x_,v_ in (('scoopy',123.9,''),('vario',124.8,'b'),('nmax',125.8,''))]
# ---------- Trubus Steel 2 / Jotun: pita hijau + dinding ubin warna-warni ----------
W_.box('batako',98.5,113.2,25.0,36,0,5.4,top='beton'); W_.quad('ubin',(98.7,24.97,.62),(104.6,24.97,.62),(104.6,24.97,3.6),(98.7,24.97,3.6),[(0,0),(1,0),(1,.5),(0,.5)]); px('trubus',98.5,113.2,24.8,3.75,5.35,-1,.2,'hijaul'); W_.box('kacat',105.3,112.6,24.9,25.0,.7,3.5); [W_.box('kusen',x-.05,x+.05,24.86,25.0,.62,3.6) for x in np.arange(105.3,112.9,1.46)]; W_.quad('rak',(105.5,24.89,.9),(112.5,24.89,.9),(112.5,24.89,2.9),(105.5,24.89,2.9),[(0,0),(.6,0),(.6,1),(0,1)])
cap(W_,'birus',(107.5,6.9,0),(107.5,6.9,5.3),.07,.07,10); py('jotun',107.5,5.5,8.3,3.7,5.2); put_car(103.4,15.6,-math.pi/2+.1,.62,'granmax',(.86,.87,.88))
# kios kecil beratap seng + rumah atap hijau di ujung
W_.box('krems',87,95,13,18,0,3.0); atapm('sengbi',86.5,95.5,11.2,2.75,18.3,3.7); W_.box('rak',87.6,94.4,12.93,12.99,1.1,2.35); W_.box('krangkas',87.5,94.5,12.9,12.95,1.0,1.1); [W_.box('krangkas',x-.03,x+.03,12.88,12.95,1.0,2.4) for x in np.linspace(87.5,94.5,6)]; rumah(91,25,10,8,3.4,(.72,.80,.86),(.28,.42,.20),-1)
# gerobak hijau & Gran Max putih parkir di depan Sonic seperti di foto
W_.box('hijaur',126.4,128.0,5.6,6.5,.45,1.0); W_.box('kacab',126.5,127.9,5.65,6.45,1.0,1.7); W_.box('kusen',126.3,128.1,5.5,6.6,1.7,1.78); [cakram(W_,'tyre',x_,y_,.30,.28,.05) for x_ in (126.8,127.6) for y_ in (5.55,6.55)]
put_car(140.6,6.6,.12,.09,'granmax',(.86,.87,.88)); put_car(162.4,8.3,-math.pi/2+.06,.09,'sigra',(.50,.51,.53)); put_car(165.6,8.5,-math.pi/2-.03,.09,'ayla',(.62,.02,.03)); [motor(a_,x_,9.9,.09,math.pi/2+r_,v_) for a_,x_,r_,v_ in (('vario',152.8,.1,''),('scoopy',153.8,-.1,'b'),('nmax',154.9,.05,'b'))]
# ---------- sisi kiri: Qhyla Cell, kios biru, pangkas rambut, MFC Fried Chicken, rumah merah, Gate & Gole, vivo ----------
def kios(x0,x1,y,h,m,atap,papan_=None,ph=1.05,isi='rak',gul=False,ov=2.2,tb=7):
    b=W_; b.box(m,x0,x1,y-tb,y-tb+.15,0,h); [b.box(m,a,a+.16,y-tb,y,0,h) for a in (x0,x1-.16)]; b.box('ubinl',x0,x1,y-tb,y+.3,0,.12); atapm(atap,x0-.3,x1+.3,y+ov,h-.35,y-tb-.3,h+.95)
    if gul: b.box('kusen',x0+.3,x1-.3,y-.06,y,.12,h-.6); [b.box('abu',x0+.3,x1-.3,y,y+.012,z,z+.02) for z in np.arange(.2,h-.6,.13)]; b.box(m,x0,x1,y-.1,y,h-.6,h)
    else:
        b.quad(isi,(x1-.2,y-tb+.17,.5),(x0+.2,y-tb+.17,.5),(x0+.2,y-tb+.17,h-.5),(x1-.2,y-tb+.17,h-.5),UVF); b.box('kacab',x0+.5,x1-1.4,y-.75,y-.15,.12,1.05); b.box('merahs',x0+.45,x1-1.35,y-.14,y-.10,.12,.55); b.box('kusen',x0+.45,x1-1.35,y-.8,y-.1,1.05,1.1)
    if papan_: px(papan_,x0+.1,x1-.1,y+ov+.05,h-.45,h-.45+ph,1,.08)
    [cap(b,'krangkas',(x,y+ov-.15,0),(x,y+ov-.15,h-.4),.04,.04,6) for x in np.linspace(x0,x1,3)]
kios(158.5,169.0,-14.5,3.5,'birus','sengbi',None,gul=True); kios(151.0,158.0,-13.6,3.3,'merahs','sengm','qhyla',1.35); kios(144.6,150.6,-13.6,3.2,'krems','sengm',None,isi='ubin'); kios(140.2,144.2,-13.2,3.0,'birus','sengbi',None,gul=True); kios(135.6,139.8,-13.4,3.3,'cat','sengp2',None,gul=True)
W_.box('sengp2',123.6,135.2,-15.2,-15.0,3.2,5.4); kios(123.6,135.2,-13.6,3.3,'krangkas','sengbi',None,isi='ruang',ov=3.0); px('mfc',124.6,128.9,-10.2,3.65,6.2,1); [cap(W_,'kuning',(x_,-10.35,0),(x_,-10.35,6.1),.06,.06,8) for x_ in (124.5,129.0)]
for X,Y in ((126,-15),(129,-15.4),(132,-15),(127.5,-12.6),(131.2,-12.5)): mejak(X,Y,.12,c='abu',k='birus')
[motor(a_,x_,-9.7,.07,-math.pi/2+r_,v_) for a_,x_,r_,v_ in (('vario',133.4,.1,'b'),('nmax',132.4,-.1,'b'),('scoopy',131.4,.05,''),('stylo',146.2,.2,''),('vario',153.2,-.1,''))]
rumah(116.5,-18,11,9,3.5,(.86,.78,.58),(.56,.10,.06),1); cap(W_,'besi',(111.5,-9,0),(111.5,-9,4.3),.05,.05,8); py('gate',111.5,-10.4,-9.0,2.6,4.2); kios(100.5,110.0,-14.2,3.4,'krems','sengm',None); kios(89.5,99.5,-14.0,3.6,'birus','sengp2','vivo',1.3)
# baliho di sudut simpang + lampu jalan + gerumbul
for x_ in (176.2,176.9): [cap(W_,'besi',(x_,y_,0),(x_,y_,13.2),.09,.08,8) for y_ in (-15.3,-11.3)]
for z_ in np.arange(1.0,5.6,1.1): [cap(W_,'besi',(x_,-15.3,z_),(x_,-11.3,z_+1.1),.03,.03,5) for x_ in (176.2,176.9)]
py('baliho',176.55,-15.7,-10.9,6.0,13.2,tb=.5)
for x_,y_,d_ in ((178.2,-8.2,1),(199.5,-7.6,1),(128.8,-7.0,1)): z_=tz(x_); cap(W_,'kusen',(x_,y_,z_),(x_,y_,z_+7.6),.08,.05,10); cap(W_,'kusen',(x_,y_,z_+7.6),(x_,y_+2.0*d_,z_+8.3),.04,.035,8); W_.box('abu',x_-.14,x_+.14,y_+1.7*d_,y_+2.5*d_,z_+8.24,z_+8.34)
# ---------- sela jalan antara simpang dan dealer: rumah & ruko kecil yang berbeda-beda ----------
for k,(x,sg,jn) in enumerate(((80,-1,'r'),(68,1,'k'),(56,1,'r'),(80,1,'k'))):
    if jn=='r': rumah(x,sg*17,9.5,8,3.3,rs.choice(((.88,.82,.60),(.72,.84,.78),(.84,.68,.48))),rs.choice(((.58,.10,.05),(.32,.35,.38),(.20,.30,.42))),-sg)
    else:
        W_.box('krems' if k%2 else 'cat',x-5,x+5,14,22,0,6.6,top='beton'); W_.box('beton2',x-5.2,x+5.2,12.6,14.1,3.25,3.5); [W_.box('birus' if k%2 else 'rolbiru',x-4.6+j*3.15,x-1.8+j*3.15,13.94,14.0,.1,2.9) for j in range(3)]; [jdl(W_,x-4.2+j*3.1,x-2.5+j*3.1,14,4.2,5.7,-1,'kusen',2) for j in range(3)]
# rumah & kebun di lereng atas (arah Petung)
for x,y,c,r_ in ((222,17,(.86,.80,.62),(.56,.12,.06)),(243,18,(.74,.84,.80),(.30,.33,.36)),(226,-19,(.88,.86,.80),(.20,.32,.44)),(250,-18,(.84,.66,.46),(.56,.12,.06)),(207,16,(.86,.72,.60),(.34,.36,.38)),(208,-22,(.72,.82,.84),(.56,.14,.07))):
    i0_={m:len(d[0]) for m,d in W_.d.items()}; rumah(x,y,10.5,8.5,3.4,c,r_,-1 if y>0 else 1)
    for m,d in W_.d.items():
        for i in range(i0_.get(m,0),len(d[0])): a,b_,c_=d[0][i]; d[0][i]=(a,b_,c_+tz(x)-.1)
W_.build('simpang',True,('krems','besi','kusen')); N=N0
# ---------- listrik, pohon, orang ----------
E_=Batch(); XQ=[217.4+34*k for k in range(-3,3)]
for x in XQ[4:]: z_=tz(x); cap(E_,'beton',(x,-7.6,z_),(x,-7.6,z_+10.4),.17,.11,10); E_.box('besi',x-.05,x+.05,-8.7,-6.5,z_+9.6,z_+9.72); [cap(E_,'putihcat',(x,-7.6+d,z_+9.72),(x,-7.6+d,z_+9.92),.05,.035,8) for d in (-1,0,1)]
for a,c in zip(XQ[3:],XQ[4:]):
    for d,z in ((-1,9.92),(0,9.92),(1,9.92),(.15,8.3)): kabel((a,-7.6+d,z+tz(a)*(a!=217.4)),(c,-7.6+d,z+tz(c)),.45)
E_.build('listriksimpang',True,('beton',))
for x,y,s_ in ((203.5,7.4,1.15),(86.5,7.6,1.05),(84.8,8.3,.95),(181.5,6.9,.75)): inst(GD,(x,y,tz(x)-.1),rs.random()*6,s_)
for x,y,s_,k in ((182.5,13,.8,2),(186,20,1.,0),(196,16,1.,1),(209,20,1.1,0),(233,15,1.,1),(257,16,1.,0),(173.5,-20,1.1,1),(170,-27,1.2,0),(160,-28,1.2,1),(149,-27,1.1,2),(139,-27,1.1,0),(128,-28,1.2,1),(106,-27,1.1,0),(94,-26,1.1,2),(199,-15,1.1,1),(206,-20,1.1,0),(214,-14,1.,2),(238,-16,1.,1),(262,-17,1.1,0),(154,48,1.3,1),(140,46,1.3,0),(130,47,1.2,1),(118,45,1.3,0),(105,43,1.2,1),(165,40,1.3,0),(176,34,1.2,1),(73,13,.8,2),(62,-15,.9,1),(70,-17,.9,0)): inst(DEKAT[k],(x,y,tz(x)),rs.random()*6,s_)
for k in range(26): x=rs.uniform(126,176); inst(PALMS[k%3],(x,-rs.uniform(25,46),0),rs.random()*6,rs.uniform(1.0,1.35))
for k in range(170):
    x,y=rs.uniform(178,275),rs.choice((-1,1))*rs.uniform(25,44); (abs(x-JSX)<11 and y<0) or inst(rs.choice((MANGGA,KETAPANG,JATI,NANGKA)),(x,y,tz(x)-.2),rs.random()*6,rs.uniform(.7,1.15)) if k%3 else None
for k in range(2400):
    x,y=rs.uniform(178,262),rs.choice((rs.uniform(4.2,9),rs.uniform(-10,-5.9))); (abs(x-JSX)<12 and y<0) or inst(RP[k%4],(x,y,tz(x)-.06),rs.random()*6,rs.uniform(1.0,1.9))
for k in range(3800):
    x,y=rs.uniform(178,275),rs.choice((rs.uniform(9,25),-rs.uniform(10,25))); (abs(x-JSX)<12 and y<0) or inst(RP[k%4],(x,y,tz(x)-.06),rs.random()*6,rs.uniform(1.6,2.8))
for k in range(600): x=rs.uniform(86,131); 108.5<x<119.5 or inst(RP[k%4],(x,rs.uniform(6.3,10.2),-.06),rs.random()*6,rs.uniform(.9,1.6))
for x in np.arange(97.5,108,1.1): inst(PD[int(x)%3],(x,9.8,-.05),x,.8)
if PENUH:
    for n_,x_,y_,z_,a_,j_,jl_ in (('tamu1',136.0,13.7,.10,.5,'bicara',None),('tamu2',136.9,13.1,.10,-1.0,'dengar',None),('tamu3',147.9,9.4,.10,.3,'diam',[(-12,152,8.2),(-2,140,8.0)]),('ngopi3',118.5,21.6,.62,0,'dengar',[(-12,118.9,15),(-5,118.4,21.5)]),('ngopi2',154.6,-10.2,.07,2.6,'bicara',None),('jual2',154.9,-11.4,.07,-.3,'dengar',None),('ngopi1',131.0,-8.2,.07,0,'diam',[(-12,138,-7.4),(-2,127,-7.6)]),('jual1',157.0,11.4,.16,.2,'dengar',None)):
        r_=hidup(n_,x_,y_,z_,a_,j_,jl_)
        if r_: r_['tampil']=(-99.0,.5)
# cahaya di dalam kedai Sonic & Indomaret
for p_,sx_,sy_,en_ in (((SX0+6.8,21.5,3.85),11,5,260),((SX0+6.5,14.8,3.3),12,3,150),((154.5,-15.5,3.0),6,3,90),((129.4,-15.5,3.0),10,4,120)):
    d=bpy.data.lights.new('ls','AREA'); d.shape='RECTANGLE'; d.size,d.size_y=sx_,sy_; d.energy=en_; d.color=(1,.95,.87); q=bpy.data.objects.new('ls',d); q.location=p_; q.visible_camera=False; q.visible_glossy=False; COL.objects.link(q)
for k in range(2600):      # rumput di tepi jalan antara simpang dan dealer
    x,y=rs.uniform(49,86),rs.choice((rs.uniform(4.0,13),rs.uniform(4.0,8),-rs.uniform(5.9,13))); inst(RP[k%4],(x,y,-.06),rs.random()*6,rs.uniform(1.0,2.1))
