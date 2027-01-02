# Sisi kiri & belakang kompleks masjid sesuai citra satelit + Street View Okt 2025: bangunan serambi panjang berlengkung lancip, ruang wudu, tempat parkir beratap di belakang, tembok keliling pemisah dari rumah warga
b=Batch()
def tembok_batas(P0,P1,h=2.9):      # dinding plester limau, tiang, lis putih & kepala hijau tua, kaki batu
    L=math.dist(P0,P1); n=max(1,round(L/4.4)); f=Muka(b,*P0,math.atan2(P1[1]-P0[1],P1[0]-P0[0])); w=L/n
    f.kotak('batuh',-.1,L+.1,-.17,.17,0,.5); f.kotak('limau',0,L,-.11,.11,.5,h-.22); f.kotak('putih',0,L,-.15,.15,h-.5,h-.38); f.kotak('hijaub',-.05,L+.05,-.19,.19,h-.22,h)
    for k in range(n+1): u=k*w; f.kotak('limau3',u-.2,u+.2,-.22,.22,.0,h+.02); f.kotak('hijaub',u-.27,u+.27,-.29,.29,h+.02,h+.16); f.kotak('putih',u-.13,u+.13,-.15,.15,h+.16,h+.30)
for p,q in zip(BATAS,BATAS[1:]): tembok_batas(p,q)
# ---- bangunan serambi kiri (x -75.4..-67.6), 8 lengkung lancip menghadap halaman masjid
X1,X0,YA,YB=-67.6,-75.4,-9.8,22.2; f=Muka(b,X1,0,math.pi/2); W=(YB-YA)/8
b.box('ubint',X0,X1+.5,YA,YB,.05,.28); b.box('kanstin',X1+.5,X1+.8,YA,YB,.05,.18)
for k in range(8):
    c=YA+(k+.5)*W; g=lancip(c,1.55,2.0,2.05,12); f.lubang('limau',c-W/2,c+W/2,2.0,4.35,g,0,.34,'putih'); g2=[(c+(u-c)*1.11,2.0+(z-2.0)*1.10) for u,z in g]; f.bingkai('putih',g,g2,0,.07,False); f.bingkai('putih',g,g2,-.41,-.34,False)
for k in range(9): c=YA+k*W; a_,b_=max(YA,c-.45),min(YB,c+.45); f.kotak('limau',a_,b_,-.34,0,.28,2.0); f.kotak('putih',a_,b_,-.38,.07,1.9,2.02); f.kotak('hijaub',a_-.03,b_+.03,-.40,.07,.28,.62); f.kotak('putih',max(YA,c-.16),min(YB,c+.16),0,.08,2.02,4.3)
f.kotak('hijaub',YA-.1,YB+.1,-.2,.16,4.35,4.55); f.kotak('limau3',YA-.2,YB+.2,-.2,.30,4.55,4.82); f.kotak('limau',YA-.3,YB+.3,-.2,.44,4.82,5.10); f.kotak('hijaub',YA-.35,YB+.35,-.2,.50,5.10,5.24)
b.box('limau',X0,X0+.2,YA,YB,0,5.2); b.box('limau',X0,X1,YA,YA+.2,0,5.2); b.box('limau',X0,X1,YB-.2,YB,0,5.2); b.box('putih',X0+.2,X1-.2,YA+.2,YB-.2,4.30,4.50,top='atapbeton')
for p in ((X0,X0+.25,YA,YB),(X0,X1,YA,YA+.25),(X0,X1,YB-.25,YB)): b.box('putih',*p,5.2,5.32)
fd=Muka(b,X1-4.6,0,math.pi/2); y2=YA+5*W; fd.kotak('mint',y2,YB-.2,-.15,0,.28,4.3); b.box('mint',X0,X1-4.6,y2-.15,y2,.28,4.3)      # tiga ruang kantor di ujung belakang
for k in range(3): c=y2+(k+.5)*W; fd.kotak('hijaub',c-1.3,c-.4,0,.05,.28,2.4); fd.kotak('putih',c-1.38,c-.32,0,.03,.28,2.5); jendela(fd,c+.75,.55,1.2,2.2,.5)
fb_=Muka(b,X0+.2,0,math.pi/2); [jendela(fb_,YA+(k+.5)*W,.6,1.2,2.3,.55) for k in range(5)]
for k in range(4): x,y=X1-5.4+(k%2)*1.6,YA+2.3+k*4.1; b.box('kayu' if 'kayu' in MT else 'geladak',x-.2,x+.2,y-.95,y+.95,.66,.72); [b.box('hitamk',x-.17,x+.17,y+s_*.75-.03,y+s_*.75+.03,.28,.66) for s_ in (-1,1)]; b.box('kayu' if 'kayu' in MT else 'geladak',x-.24,x-.19,y-.95,y+.95,.85,1.12)
for k in (1,4,6): b.box('putih',-73.8,-72.9,YA+k*W-.3,YA+k*W+.3,4.5,5.1)
for k in range(11): motor(JM[(k*3+1)%7][0],X1+2.0+R.uniform(-.1,.1),YA+2.4+k*1.02,.11,R.uniform(-.1,.1),JM[(k*3+1)%7][1])
# ---- ruang wudu & gudang menempel di kiri masjid, berpagar dinding rendah
fw=Muka(b,-36.4,0,-math.pi/2); b.box('limau',-36.4,-25.6,31.2,38.4,0,3.9,top='atapbeton'); b.box('hijaub',-36.6,-25.6,31.0,38.6,3.9,4.1); b.box('atapbeton',-36.1,-25.6,31.5,38.1,4.02,4.13)
b.box('limau2',-36.4,-25.6,38.4,50.2,0,3.4,top='hijau'); b.box('putih',-36.55,-25.6,38.4,50.35,3.4,3.55); b.box('hijau',-36.2,-25.6,38.6,50.0,3.5,3.60)
for y in (33.2,36.4): jendela(fw,-y,.5,1.3,2.5,.5)
for y in (40.4,43.0,45.6,48.2): g=lancip(-y,.8,1.9,.9,8)+[(-y-.8,.25),(-y+.8,.25)]; fw.poli('gelapm',g,.04); fw.bingkai('putih',g,[(-y+(u+y)*1.16,z if z<.3 else 1.9+(z-1.9)*1.13) for u,z in g],0,.10)
def atap_miring(P,Q,l,z0,z1,c,tiang=4.2,mt='hijaut'):      # atap seng satu kemiringan bertiang; P->Q sisi belakang, l = lebar ke depan
    L=math.dist(P,Q); f=Muka(b,*P,math.atan2(Q[1]-P[1],Q[0]-P[0])+math.pi) if 0 else Muka(b,*P,math.atan2(Q[1]-P[1],Q[0]-P[0])); V=[f.P(-.3,.1,z1),f.P(L+.3,.1,z1),f.P(L+.3,l+.35,z0),f.P(-.3,l+.35,z0)]; b.add('seng_r',V,[(0,1,2,3)],[[(0,0),(L,0),(L,l),(0,l)]],c); b.add('seng_r',[(x,y,z-.06) for x,y,z in V],[(3,2,1,0)],[[(0,l),(L,l),(L,0),(0,0)]],c); n=max(1,round(L/tiang))
    f.kotak('putih',-.3,L+.3,l+.33,l+.38,z0-.22,z0+.03)
    for k in range(n+1): u=min(L-.06,max(.06,k*L/n)); f.kotak(mt,u-.06,u+.06,l-.08,l+.04,.1,z0); f.kotak(mt,u-.05,u+.05,.15,.25,.1,z1-.08); cap(b,mt,f.P(u,.2,z1-.14),f.P(u,l,z0-.08),.045,.045,6)
    return f,L
HJT=(.055,.165,.135); BRM=(.40,.47,.54); atap_miring((-19.,59.4),(-40.4,61.9),6.4,3.0,3.9,HJT)
atap_miring((49.,61.6),(23.6,64.6),4.3,2.75,3.5,BRM); f,L=atap_miring((23.,64.7),(-42.,72.4),4.3,2.75,3.5,HJT)      # parkir motor beratap sepanjang tembok belakang
for k in range(47):
    u=3+k*1.28
    if (k*7)%11<8: x,y,_=f.P(u,1.9,0); motor(JM[(k*5+2)%7][0],x,y,.12,math.pi/2+(0 if k%3 else math.pi)-.118+R.uniform(-.08,.08),JM[(k*5+2)%7][1])
# ---- jalur hijau di tengah parkir kiri & lampu taman berbola putih
b.box('kanstin',-55.5,-53.7,-6,58,.08,.27); b.box('rumputt',-55.3,-53.9,-5.8,57.8,.2,.29)
for k,y in enumerate((-4,5,15,25.5,35,46,55)): tanam((KETAPANG,MANGGA)[k%2],-54.6,y,.52,.25)
for k in range(60): inst(R.choice(RINDANG),(-54.6+R.uniform(-.5,.5),-5+k*1.04,.25),R.random()*6.28,(R.uniform(.07,.10),)*3)
for x,y in ((-60,-11.5),(-46,-11.5),(-52.5,10),(-52.5,40),(44,20),(47,40)):
    z=ZP if x>30 else .1; b.cyl('hijaut',x,y,.06,.045,z,z+3.4,10); cap(b,'hijaut',(x-.38,y,z+3.3),(x+.38,y,z+3.3),.03,.03,6)
    for s_ in (-1,1): b.cyl('lampup',x+s_*.38,y,.10,.20,z+3.34,z+3.48,12); b.cyl('lampup',x+s_*.38,y,.20,.20,z+3.48,z+3.62,12); b.cyl('lampup',x+s_*.38,y,.20,.08,z+3.62,z+3.76,12)
for y,m_ in ((-2.,1),(9.6,0),(17.,1),(33.,0),(50.5,1)): put_car(-51.4,y,0 if m_ else math.pi,.11)
# ---- belakang masjid: palem, garis parkir putus-putus, mobil jamaah; sarang walet beton di seberang sungai
for x in (-16,-8.5,7,14,20): tanam(R.choice(PALMS),x,55.6,.62,.1)
b.box('kanstin',-19.,28.,54.5,56.9,.08,.25); b.box('rumputt',-18.8,27.8,54.7,56.7,.2,.27)
for k in range(26): k!=14 and inst(R.choice(RINDANG),(-18+k*1.8,56.1,.25),R.random()*6.28,(R.uniform(.09,.13),)*3)
for k in range(44): x=-24+k*1.2; b.quad('marka',(x,58.0,.112),(x+.7,58.0,.112),(x+.7,58.14,.112),(x,58.14,.112))
for x,m_ in ((31.,1),(36.2,0),(44.5,1),(-3.,0),(-12.5,1)): put_car(x,56.4 if x>28 else 59.9,0 if m_ else math.pi,.11)
for x,y,w_,d_,h_ in ((-8,-262,15,11,15),(6,-266,10,10,10),(88,-258,9,12,14),(-96,-262,9,9,11)):
    b.box('atapbeton',x-w_/2,x+w_/2,y-d_/2,y+d_/2,0,h_); b.box('atapbeton',x-w_/2+1,x-w_/2+4,y-2,y+2,h_,h_+2.4)
    for k in range(int(h_/2.6)):
        for q in range(int(w_/2.4)): b.box('hitamk',x-w_/2+1.1+q*2.4,x-w_/2+1.35+q*2.4,y+d_/2,y+d_/2+.02,1.4+k*2.6,1.65+k*2.6)
b.build('kompleks',True,('perak','emas'))
