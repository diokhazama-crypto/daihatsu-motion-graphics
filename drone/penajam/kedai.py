# SATU warkop sederhana (kopi + mie) TANPA nama di kanan dealer: kios hitam berjeruji seperti di Street View, meja bilah kayu, bangku kayu panjang MENEMPEL di meja saji (posisi bangku dari foto pengguna)
def _m(n,*a,**k): MT[n]=mat(n,*a,**k)
_m('kbilah',(.36,.20,.095),.45,coat=.25); _m('kgelap',(.12,.062,.032),.5,coat=.2); _m('krangka',(.028,.028,.031),.45); _m('kapur',(.030,.036,.034),.85)
_m('kemas1',(.72,.10,.03),.35,coat=.4); _m('kemas2',(.82,.52,.03),.35,coat=.4); _m('kemas3',(.05,.30,.10),.35,coat=.4); _m('kopi',(.045,.016,.007),.12,coat=1); _m('mie',(.85,.52,.12),.5); _m('kuah',(.42,.15,.03),.15,coat=1); _m('daunb',(.06,.28,.04),.5); _m('telur',(.90,.62,.10),.3); _m('keramikc',(.82,.80,.76),.12,coat=1); _m('gelasb',(.55,.66,.68),.03,spec=1,coat=1)
for n_,c_,d_ in (('awp',(.84,.82,.78),(.76,.74,.70)),): MT[n_]=halus_mat(n_,c_,d_,50,.85)
KD=Batch(); kr=random.Random(17); zk=.56; kx0,kx1,ky0,ky1,kz=14.9,18.3,7.3,9.9,2.95
KD.box('beton',16.72,18.9,5.75,ky1,.10,zk); KD.box('beton',kx0,16.72,ky0-.02,ky1,.40,zk); KD.box('beton',17.0,18.6,5.40,5.75,.10,.34)
KD.box('krangka',kx0,kx1,ky1-.06,ky1,zk,kz); KD.box('kgelap',kx0+.06,kx1-.06,ky1-.075,ky1-.06,zk,kz-.02)
for x in (kx0,kx1-.06): KD.box('krangka',x,x+.06,ky0,ky1,zk,kz)
KD.box('krangka',kx0-.22,kx1+.22,ky0-.30,ky1+.2,kz,kz+.10); KD.box('besi',kx0-.24,kx1+.24,ky0-.32,ky0-.30,kz-.01,kz+.12)
for k in range(13):
    y=ky0+.05+k*.2; KD.box('hitamk',kx0-.05,kx0,y,y+.12,zk,kz-.03); KD.box('hitamk',kx1,kx1+.05,y,y+.12,zk,kz-.03)
for z in (1.62,): KD.box('krangka',kx0-.08,kx0-.05,ky0,ky1,z,z+.07); KD.box('krangka',kx1+.05,kx1+.08,ky0,ky1,z,z+.07)
for x in (kx0,kx1): KD.box('krangka',x-.06,x+.06,ky0-.06,ky0+.04,zk,kz)
KD.box('krangka',kx0,kx1,ky0-.05,ky0+.02,kz-.20,kz)
zc=zk+.90; KD.box('krangka',kx0+.06,kx1-.06,ky0+.03,ky0+.50,zk,zc-.045); KD.box('kbilah',kx0+.07,kx1-.07,ky0-.16,ky0+.56,zc-.045,zc)
for k in range(31): x=kx0+.08+k*.105; KD.box('kbilah' if k%3 else 'kgelap',x,x+.075,ky0,ky0+.03,zk+.05,zc-.06)
# bangku panjang menempel di sepanjang meja
def bangkup(x0,x1,y0,y1):
    KD.box('kbilah',x0,x1,y0,y1,zk+.42,zk+.46); mx=x1-x0>y1-y0; n=3
    for i in range(n):
        u=.12+(1-.0)*i/(n-1)*((x1-x0 if mx else y1-y0)-.24)
        for s_ in (0,1): q=(x0+u,(y0+.04,y1-.04)[s_]) if mx else ((x0+.04,x1-.04)[s_],y0+u); KD.box('krangka',q[0]-.025,q[0]+.025,q[1]-.025,q[1]+.025,zk,zk+.42)
        KD.box('krangka',*((x0+u-.02,x0+u+.02,y0+.04,y1-.04) if mx else (x0+.04,x1-.04,y0+u-.02,y0+u+.02)),zk+.14,zk+.18)
    KD.box('krangka',*((x0+.12,x1-.12,(y0+y1)/2-.02,(y0+y1)/2+.02) if mx else ((x0+x1)/2-.02,(x0+x1)/2+.02,y0+.12,y1-.12)),zk+.14,zk+.18)
bangkup(15.0,18.2,6.60,6.94)
LK=[(15.8,8.0),(17.4,8.0)]
MT['bohlam']=mat('bohlam',(1,.75,.45),.5,ealways=5,ecol=(1,.70,.36))
for x,y in LK: cap(KD,'krangka',(x,y,kz-.5),(x,y,zk+1.72),.006,.006,6); KD.cyl('krangka',x,y,.022,.03,zk+1.66,zk+1.73,12); V=[(x+.048*math.sin(math.pi*i/8)*math.cos(math.pi*k/6),y+.048*math.sin(math.pi*i/8)*math.sin(math.pi*k/6),zk+1.61+.06*math.cos(math.pi*i/8)) for i in range(9) for k in range(12)]; KD.add('bohlam',V,[(i*12+k,i*12+12+k,i*12+12+(k+1)%12,i*12+(k+1)%12) for i in range(8) for k in range(12)])
yw=ky1-.08; ey=ky0+.34; KD.box('krangka',kx0+.1,kx1-.1,yw-.55,yw-.01,zk,zk+.86); KD.box('kbilah',kx0+.08,kx1-.08,yw-.58,yw-.01,zk+.86,zk+.90)
# kopi: teko, stoples kopi & gula, susunan gelas
KD.cyl('krm',15.20,ey,.10,.075,zc,zc+.19,22); KD.cyl('krm',15.20,ey,.075,.02,zc+.19,zc+.225,22); KD.cyl('hitamk2',15.20,ey,.016,.016,zc+.22,zc+.25,10); cap(KD,'krm',(15.12,ey,zc+.07),(15.04,ey,zc+.18),.016,.010,8); [cap(KD,'hitamk2',(15.29+.05*math.sin(math.pi*k/5),ey,zc+.04+.026*k),(15.29+.05*math.sin(math.pi*(k+1)/5),ey,zc+.066+.026*k),.009,.009,6) for k in range(5)]
for k,(m_,h_) in enumerate((('kopi',.13),('awp',.11),('kbilah',.15))): x=15.46+k*.16; KD.cyl('gelasb',x,ey+.06,.062,.062,zc,zc+.19,18); KD.cyl(m_,x,ey+.06,.0625,.0625,zc+.005,zc+h_,18); KD.cyl('lis',x,ey+.06,.066,.066,zc+.19,zc+.215,18)
[KD.cyl('keramikc',16.36+(k%3)*.10,ey-.02+(k//3)*.11,.028,.040,zc,zc+.07,14) for k in range(6)]
# mie: kompor & panci, mangkuk, mie instan di rak belakang
KD.box('krm',17.52,18.18,ey-.16,ey+.26,zc,zc+.10); cx_,cy_=17.85,ey+.05
for r0,r1,z0,z1,m_ in ((.17,.17,.12,.36,'krm'),(.176,.176,.34,.36,'krm')): KD.cyl(m_,cx_,cy_,r0,r1,zc+z0,zc+z1,28)
KD.cyl('kuah',cx_,cy_,.155,.155,zc+.345,zc+.363,28); [cap(KD,'krm',(cx_+q*.17,cy_-.05,zc+.29),(cx_+q*.21,cy_+.05,zc+.29),.012,.012,8) for q in (-1,1)]; KD.cyl('biru',cx_,cy_,.09,.11,zc+.10,zc+.12,20)
for k in range(6): KD.cyl('keramikc',17.22,ey+.02,.05,.085,zc+k*.022,zc+.055+k*.022,20); KD.cyl('keramikc',17.40,ey+.06,.05,.085,zc+k*.020*(k<4),zc+.055+k*.020*(k<4),20)
[KD.box('kbilah',15.1,18.1,yw-.24,yw-.01,zk+z,zk+z+.03) for z in (1.30,1.72)]
for r_ in range(2):
    for k in range(18): x=15.16+k*.160; h_=.20+.012*(k%2); [KD.obox(('kemas1','kemas2','kemas3','lis','telur')[(k//3+r_*2)%5],x+.06,yw-.09-q*.05,.135,.030,zk+(1.33,1.75)[r_],zk+(1.33,1.75)[r_]+h_-.02*q,kr.uniform(-.07,.07)) for q in range(2)]; KD.obox('putihcat',x+.06,yw-.158,.085,.004,zk+(1.33,1.75)[r_]+.06,zk+(1.33,1.75)[r_]+.11,0)
def cangkir(b,x,y,z): b.cyl('keramikc',x,y,.028,.042,z,z+.062,18); b.cyl('kopi',x,y,.037,.0385,z+.050,z+.054,18); [cap(b,'keramikc',(x+.036+.020*math.sin(math.pi*k/5),y,z+.012+.036*k/5),(x+.036+.020*math.sin(math.pi*(k+1)/5),y,z+.012+.036*(k+1)/5),.005,.005,6) for k in range(5)]
def mangkuk(x,y): z=zc; KD.cyl('keramikc',x,y,.045,.088,z,z+.062,24); KD.cyl('kuah',x,y,.080,.082,z+.052,z+.056,24); [cap(KD,'mie',(x+.055*math.cos(q),y+.055*math.sin(q),z+.058),(x+.055*math.cos(q+2.2),y+.055*math.sin(q+2.2),z+.066),.007,.007,6) for q in [k*.7 for k in range(9)]]; cap(KD,'telur',(x+.02,y+.02,z+.066),(x+.045,y+.025,z+.066),.024,.02,10); cap(KD,'daunb',(x-.03,y-.03,z+.066),(x-.05,y+.01,z+.070),.012,.008,6)
# hidangan di meja, di depan tiap orang: mie, kopi, telur, botol saus
mangkuk(16.60,7.24); mangkuk(17.55,7.24); mangkuk(15.98,7.26); cangkir(KD,16.86,7.27,zc); cangkir(KD,17.86,7.26,zc); cangkir(KD,16.20,7.36,zc)
KD.cyl('keramikc',15.50,7.24,.07,.075,zc,zc+.012,20); KD.cyl('keramikc',15.28,7.27,.085,.10,zc,zc+.014,22); [cap(KD,'telur',(15.25+q*.05,7.25,zc+.035),(15.27+q*.05,7.29,zc+.035),.024,.022,10) for q in (0,1)]
for x,m_ in ((17.08,'kemas1'),(17.16,'kopi'),(17.24,'kemas3')): KD.cyl(m_,x,7.38,.026,.026,zc,zc+.13,12); KD.cyl(m_,x,7.38,.026,.010,zc+.13,zc+.17,12); KD.cyl('putihcat',x,7.38,.012,.012,zc+.17,zc+.19,10)
KD.build('kedai',True,('keramikc','krm','bohlam','kbilah'))
for x,y,e_ in ((15.8,8.5,75),(17.4,8.5,75),(16.6,6.5,30)):
    d=bpy.data.lights.new('kd','POINT'); d.energy=e_; d.shadow_soft_size=.18; d.color=(1,.84,.62); q=bpy.data.objects.new('kd',d); q.location=(x,y,zk+2.05); q.visible_camera=False; q.visible_glossy=False; COL.objects.link(q)
# penjual (baju biasa) & pengunjung duduk di bangku menghadap meja
hidup('jual1',16.02,8.28,zk,.10,'meracik'); hidup('jual2',17.15,8.28,zk,-.10,'masak')
for n_,x,y,a_,j_ in (('ngopi1',15.55,6.78,math.pi-.06,'ngopi'),('ngopi2',16.60,6.78,math.pi+.06,'makan'),('ngopi3',17.55,6.78,math.pi-.04,'makan')):
    r_=hidup(n_,x,y,zk,a_,j_)
    if r_:
        r_['mj']=.935; CB=Batch()
        if j_=='ngopi': cangkir(CB,0,0,0)
        else: cap(CB,'krm',(0,.05,0),(0,-.10,.012),.004,.004,6); [cap(CB,'mie',(.012*q,-.10,.014),(.014*q,-.108,-.05-.012*(q%2)),.006,.005,6) for q in (-1,0,1)]      # garpu berisi mie
        c_=CB.build('pegang_'+n_,True,('keramikc',)); r_['cup']=c_.name
