# kedai kopi Arsakha + warung mie di kanan dealer: kios hitam berjeruji (sesuai Street View), depannya terbuka, teras kayu, meja, payung, penjual & pengunjung
def _m(n,*a,**k): MT[n]=mat(n,*a,**k)
_m('kbilah',(.36,.20,.095),.45,coat=.25); _m('kgelap',(.12,.062,.032),.5,coat=.2); _m('krangka',(.028,.028,.031),.45); _m('kapur',(.030,.036,.034),.85)
_m('kemas1',(.72,.10,.03),.35,coat=.4); _m('kemas2',(.82,.52,.03),.35,coat=.4); _m('kemas3',(.05,.30,.10),.35,coat=.4); _m('kopi',(.045,.016,.007),.12,coat=1); _m('mie',(.85,.52,.12),.5); _m('kuah',(.42,.15,.03),.15,coat=1); _m('daunb',(.06,.28,.04),.5); _m('telur',(.90,.62,.10),.3); _m('keramikc',(.82,.80,.76),.12,coat=1); _m('gelasb',(.55,.66,.68),.03,spec=1,coat=1)
for n_,c_,d_ in (('payungk',(.80,.74,.62),(.70,.64,.52)),('awm',(.62,.03,.02),(.52,.022,.016)),('awp',(.84,.82,.78),(.76,.74,.70))): MT[n_]=halus_mat(n_,c_,d_,50,.85)
KD=Batch(); kr=random.Random(17); zk=.56; kx0,km,kx1,ky0,ky1,kz=14.9,18.0,21.1,7.3,9.9,3.05
# teras papan kayu: tiap papan beda sedikit, bertangga ke jalan
tx0_,tx1_,ty0_=16.72,24.8,4.75
KD.box('krangka',tx0_,tx1_,ty0_+.02,ky1,.12,zk-.032); KD.box('krangka',kx0,tx0_,ky0-.02,ky1,.40,zk-.004)
n_=int((ky1-ty0_)/.145)
for i in range(n_): y=ty0_+i*.145; g=kr.uniform(0,.8); [KD.box('kbilah' if kr.random()<.7 else 'kgelap',a_,b_,y+.004,y+.141,zk-.032,zk-kr.uniform(0,.0025)) for a_,b_ in ((tx0_,18.6+g),(18.606+g,21.4+g),(21.406+g,tx1_))]
KD.box('kgelap',18.4,20.6,4.47,4.75,.12,.34); KD.box('kbilah',18.38,20.62,4.45,4.75,.34,.372)
# kios: lantai, dinding, atap, jeruji hitam di sisi & belakang, sekat tengah
KD.box('kbilah',kx0,kx1,ky0,ky1,zk-.003,zk+.004); KD.box('krangka',kx0,kx1,ky1-.06,ky1,zk,kz); KD.box('kgelap',kx0+.06,kx1-.06,ky1-.075,ky1-.06,zk,kz-.02)
for x in (kx0,km-.03,kx1-.06): KD.box('krangka',x,x+.06,ky0,ky1,zk,kz)
KD.box('krangka',kx0-.22,kx1+.22,ky0-.30,ky1+.2,kz,kz+.10); KD.box('besi',kx0-.24,kx1+.24,ky0-.32,ky0-.30,kz-.01,kz+.12)
for k in range(13):
    y=ky0+.05+k*.2; KD.box('hitamk',kx0-.05,kx0,y,y+.12,zk,kz-.03); KD.box('hitamk',kx1,kx1+.05,y,y+.12,zk,kz-.03)
for z in (1.62,): KD.box('krangka',kx0-.08,kx0-.05,ky0,ky1,z,z+.07); KD.box('krangka',kx1+.05,kx1+.08,ky0,ky1,z,z+.07)
for x in (kx0,km,kx1): KD.box('krangka',x-.06,x+.06,ky0-.06,ky0+.04,zk,kz)
# meja saji: panel bilah kayu (kopi) & ubin putih merah (mie)
zc=zk+1.0; KD.box('krangka',kx0+.06,kx1-.06,ky0+.03,ky0+.50,zk,zc-.045); KD.box('kbilah',kx0+.02,km-.06,ky0-.14,ky0+.56,zc-.045,zc); KD.box('keramikc',km+.06,kx1-.02,ky0-.14,ky0+.56,zc-.045,zc)
for k in range(28): x=kx0+.08+k*.105; KD.box('kbilah' if k%3 else 'kgelap',x,x+.075,ky0,ky0+.03,zk+.05,zc-.06)
for i in range(19):
    for j in range(6): x=km+.08+i*.156; KD.box('lis' if (i+j)%2 and j in(1,4) else 'keramikc',x,x+.150,ky0+.012,ky0+.03,zk+.05+j*.150,zk+.05+j*.150+.144)
# papan nama + lampu sorot kecil
KD.box('krangka',kx0-.02,kx1+.02,ky0-.12,ky0-.05,kz-.52,kz-.02); KD.box('lis',km+.06,kx1-.04,ky0-.128,ky0-.12,kz-.49,kz-.05)
huruf('ARSAKHA COFFEE',(kx0+km)/2,ky0-.135,kz-.26,.27,'putihcat',0,TG_,.008); huruf('WARUNG MIE',(km+kx1)/2+.02,ky0-.140,kz-.26,.30,'kuningx',0,TG_,.008)
for x in (15.5,16.45,17.4,18.6,19.55,20.5): cap(KD,'krangka',(x,ky0-.10,kz-.02),(x,ky0-.42,kz+.06),.012,.012,8); cap(KD,'krangka',(x,ky0-.42,kz+.08),(x,ky0-.36,kz-.02),.05,.07,12)
# tenda lipat bergaris di atas warung mie, kanopi kayu di atas kopi
for i in range(12):
    a_,b_=km+.08+i*.2475,km+.08+(i+1)*.2475; m_='awm' if i%2==0 else 'awp'; zt_,zb_=kz-.54,kz-.86; yb_=ky0-1.0
    KD.quad(m_,(a_,ky0-.06,zt_),(b_,ky0-.06,zt_),(b_,yb_,zb_),(a_,yb_,zb_)); V=[(a_,yb_,zb_),(b_,yb_,zb_)]+[(b_-(b_-a_)*k/8,yb_-.004,zb_-.10-.05*math.sin(math.pi*k/8)) for k in range(9)]; KD.add(m_,V,[tuple(range(len(V)))])
for x in (km+.10,kx1-.10): cap(KD,'krangka',(x,ky0-.05,kz-1.05),(x,yb_,zb_),.012,.012,6)
for i in range(9): KD.box('kbilah',kx0+.02,km-.06,ky0-.98+i*.105,ky0-.98+i*.105+.055,kz-.60,kz-.565)
for x in (kx0+.10,km-.18): KD.box('krangka',x,x+.05,ky0-1.0,ky0-.05,kz-.565,kz-.52)
# lampu gantung bohlam hangat
LK=[(15.45,7.2),(16.4,7.2),(17.35,7.2),(18.7,8.0),(20.3,8.0)]
MT['bohlam']=mat('bohlam',(1,.75,.45),.5,ealways=5,ecol=(1,.70,.36))
for x,y in LK: cap(KD,'krangka',(x,y,kz-.5),(x,y,zk+1.72),.006,.006,6); KD.cyl('krangka',x,y,.022,.03,zk+1.66,zk+1.73,12); V=[(x+.048*math.sin(math.pi*i/8)*math.cos(math.pi*k/6),y+.048*math.sin(math.pi*i/8)*math.sin(math.pi*k/6),zk+1.61+.06*math.cos(math.pi*i/8)) for i in range(9) for k in range(12)]; KD.add('bohlam',V,[(i*12+k,i*12+12+k,i*12+12+(k+1)%12,i*12+(k+1)%12) for i in range(8) for k in range(12)])
# ---- sisi kopi: mesin espresso, penggiling, cangkir, stoples, etalase roti, papan menu
yw=ky1-.08; KD.box('kapur',15.05,17.0,yw-.03,yw-.01,zk+1.25,zk+2.15); KD.box('kbilah',15.02,17.03,yw-.02,yw,zk+1.22,zk+2.18)
huruf('MENU KOPI',16.02,yw-.036,zk+2.02,.12,'putihcat',0,TG_)
for i,t in enumerate(('Kopi Hitam','Kopi Susu','Cappuccino','Es Kopi Aren','Teh Tarik')): huruf(t,15.14,yw-.036,zk+1.84-i*.12,.085,'putihcat',0,TG_,0,'LEFT'); [KD.box('abu',16.15+q*.05,16.17+q*.05,yw-.036,yw-.031,zk+1.825-i*.12,zk+1.832-i*.12) for q in range(9)]; cakram(KD,'kopi',16.80,yw-.04,zk+1.84-i*.12,.033,.004,14)
for z in (zk+1.35,zk+1.75): KD.box('kbilah',17.1,17.9,yw-.24,yw-.01,z-.03,z); [(KD.cyl('gelasb' if k%2 else 'keramikc',17.18+k*.13,yw-.13,.042,.042,z,z+.13+.03*(k%3),14),KD.cyl('kopi' if k%2 else 'kbilah',17.18+k*.13,yw-.13,.044,.044,z+.13+.03*(k%3),z+.155+.03*(k%3),14)) for k in range(6)]
KD.box('krangka',kx0+.1,km-.1,yw-.55,yw-.01,zk,zk+.86); KD.box('kbilah',kx0+.08,km-.08,yw-.58,yw-.01,zk+.86,zk+.90)
ex,ey=15.45,ky0+.24; KD.box('krm',ex-.33,ex+.33,ey-.20,ey+.22,zc+.05,zc+.10); KD.box('krm',ex-.33,ex+.33,ey+.02,ey+.22,zc+.10,zc+.44); KD.box('krm',ex-.35,ex+.35,ey-.20,ey+.24,zc+.40,zc+.52); KD.box('lis',ex-.35,ex+.35,ey-.208,ey-.20,zc+.42,zc+.50); [KD.cyl('hitamk2',ex+q*.27,ey+w_*.15,.025,.025,zc,zc+.05,10) for q in (-1,1) for w_ in (-1,1)]
for q in (-.15,.15): KD.cyl('krm',ex+q,ey-.08,.035,.035,zc+.33,zc+.40,14); cap(KD,'hitamk2',(ex+q,ey-.08,zc+.33),(ex+q,ey+.06,zc+.33),.012,.016,8); KD.cyl('keramikc',ex+q,ey-.08,.026,.038,zc+.10,zc+.165,14)
[KD.cyl('keramikc',ex-.27+(k%5)*.13,ey-.06+(k//5)*.14,.026,.038,zc+.52,zc+.585,12) for k in range(10)]
KD.cyl('hitamk2',16.02,ey,.085,.075,zc,zc+.30,18); KD.cyl('gelasb',16.02,ey,.05,.10,zc+.30,zc+.52,18); KD.cyl('kopi',16.02,ey,.048,.085,zc+.31,zc+.45,18); KD.cyl('hitamk2',16.02,ey,.10,.10,zc+.52,zc+.54,18)
KD.box('krangka',16.95,17.75,ey-.20,ey+.22,zc,zc+.03); KD.box('kbilah',16.95,17.75,ey-.20,ey+.22,zc+.20,zc+.212); [KD.box('krangka',x-.008,x+.008,y-.008,y+.008,zc+.03,zc+.42) for x in (16.96,17.74) for y in (ey-.19,ey+.21)]; KD.box('krangka',16.94,17.76,ey-.21,ey+.23,zc+.42,zc+.44)
for k in range(8): x,y,z=17.05+(k%4)*.19,ey-.08+(k%2)*.02,zc+(.03 if k<4 else .212); [KD.cyl(('telur','kbilah','mie')[k%3],x,y,.065-.02*q,.06-.022*q,z+q*.022,z+(q+1)*.022,14) for q in range(3)]
for k in range(4): KD.cyl('awp',16.35+k*.10,ey+.05,.030,.040,zc,zc+.10+.02*(k%2),14); KD.cyl('hitamk2',16.35+k*.10,ey+.05,.042,.040,zc+.10+.02*(k%2),zc+.112+.02*(k%2),14)
# ---- sisi mie: kompor & panci, lemari kaca, mangkuk, rak mie instan, botol saus
KD.box('krm',18.35,19.05,ey-.16,ey+.26,zc,zc+.10); cx_,cy_=18.70,ey+.05
for r0,r1,z0,z1,m_ in ((.17,.17,.12,.36,'krm'),(.176,.176,.34,.36,'krm')): KD.cyl(m_,cx_,cy_,r0,r1,zc+z0,zc+z1,28)
KD.cyl('kuah',cx_,cy_,.155,.155,zc+.345,zc+.363,28); [cap(KD,'krm',(cx_+q*.17,cy_-.05,zc+.29),(cx_+q*.21,cy_+.05,zc+.29),.012,.012,8) for q in (-1,1)]; KD.cyl('biru',cx_,cy_,.09,.11,zc+.10,zc+.12,20)
KD.box('krangka',20.1,20.95,ey-.18,ey+.22,zc,zc+.03); [KD.box('krm',x-.008,x+.008,y-.008,y+.008,zc+.03,zc+.55) for x in (20.11,20.94) for y in (ey-.17,ey+.21)]; KD.box('krm',20.09,20.96,ey-.19,ey+.23,zc+.55,zc+.57); KD.box('gelasb',20.12,20.93,ey-.16,ey+.20,zc+.28,zc+.285)
for k in range(5):      # gumpalan mie kuning & sawi & telur di lemari
    x=20.2+k*.16; [KD.cyl('mie',x+.006*q,ey+.01*(q%2),.062-.012*q,.056-.014*q,zc+.03+q*.018,zc+.048+q*.018,12) for q in range(4)]; [cap(KD,'daunb' if k<3 else 'telur',(x-.03+q*.02,ey-.05,zc+.31),(x-.03+q*.02+.01,ey+.07,zc+.33+.01*(q%2)),.016 if k<3 else .032,.012 if k<3 else .032,8) for q in range(3)]
for k in range(6): KD.cyl('keramikc',19.40,ey+.02,.05,.085,zc+k*.022,zc+.055+k*.022,20); KD.cyl('keramikc',19.62,ey+.06,.05,.085,zc+k*.020*(k<4),zc+.055+k*.020*(k<4),20)
for x,m_ in ((19.80,'kemas1'),(19.88,'kopi'),(19.96,'kemas3')): KD.cyl(m_,x,ey-.02,.026,.026,zc,zc+.13,12); KD.cyl(m_,x,ey-.02,.026,.010,zc+.13,zc+.17,12); KD.cyl('putihcat',x,ey-.02,.012,.012,zc+.17,zc+.19,10)
KD.box('kbilah',18.2,20.95,yw-.24,yw-.01,zk+1.30,zk+1.33); KD.box('kbilah',18.2,20.95,yw-.24,yw-.01,zk+1.72,zk+1.75)
for r_ in range(2):
    for k in range(17): x=18.27+k*.157; h_=.20+.012*(k%2); [KD.obox(('kemas1','kemas2','kemas3','lis','telur')[(k//3+r_*2)%5],x+.06,yw-.09-q*.05,.135,.030,zk+(1.33,1.75)[r_],zk+(1.33,1.75)[r_]+h_-.02*q,kr.uniform(-.07,.07)) for q in range(2)]; KD.obox('putihcat',x+.06,yw-.158,.085,.004,zk+(1.33,1.75)[r_]+.06,zk+(1.33,1.75)[r_]+.11,0)
KD.box('krangka',km+.1,kx1-.1,yw-.55,yw-.01,zk,zk+.86); KD.box('keramikc',km+.08,kx1-.08,yw-.58,yw-.01,zk+.86,zk+.90)
KD.box('kapur',18.25,18.95,ky0-.165,ky0-.145,zk+.22,zk+.90); KD.box('kbilah',18.22,18.98,ky0-.15,ky0-.02,zk+.19,zk+.93); [huruf(t,18.60,ky0-.170,zk+.78-i*.145,.085,m_,0,TG_) for i,(t,m_) in enumerate((('MIE GORENG','kuningx'),('MIE KUAH','putihcat'),('MIE AYAM','putihcat'),('ES TEH','kuningx')))]
# ---- meja, bangku, payung
def mejab2(x,y,r=.42): KD.cyl('kbilah',x,y,r,r,zk+.705,zk+.74,36); KD.cyl('krangka',x,y,r+.004,r+.004,zk+.700,zk+.712,36); KD.cyl('krangka',x,y,.035,.035,zk+.03,zk+.70,14); KD.cyl('krangka',x,y,.24,.22,zk,zk+.03,28)
def bangku(x,y): KD.cyl('kbilah',x,y,.175,.175,zk+.42,zk+.46,24); [cap(KD,'krangka',(x+.12*math.cos(q),y+.12*math.sin(q),zk+.42),(x+.18*math.cos(q),y+.18*math.sin(q),zk+.01),.012,.012,8) for q in (.8,2.37,3.94,5.5)]; KD.cyl('krangka',x,y,.165,.165,zk+.17,zk+.185,20)
def payung(x,y,m1,m2,z1=2.42,r=1.35):
    KD.cyl('beton2',x,y,.26,.24,zk,zk+.07,24); cap(KD,'kbilah',(x,y,zk+.07),(x,y,zk+z1),.022,.022,12); n=8; P=[(x+r*math.cos(2*math.pi*k/n+.2),y+r*math.sin(2*math.pi*k/n+.2),zk+z1-.42) for k in range(n)]; M=[(x+r*.55*math.cos(2*math.pi*k/n+.2),y+r*.55*math.sin(2*math.pi*k/n+.2),zk+z1-.17) for k in range(n)]; T=(x,y,zk+z1)
    for k in range(n):
        a_,b_=P[k],P[(k+1)%n]; c_,d_=M[k],M[(k+1)%n]; m_=m1 if k%2 else m2; KD.add(m_,[T,c_,d_],[(0,1,2)]); KD.quad(m_,c_,a_,b_,d_); KD.quad(m_,a_,(a_[0],a_[1],a_[2]-.12),(b_[0],b_[1],b_[2]-.12),b_); cap(KD,'krangka',(a_[0],a_[1],a_[2]-.012),(T[0],T[1],T[2]-.03),.008,.008,5)
def cangkir(b,x,y,z): b.cyl('keramikc',x,y,.028,.042,z,z+.062,18); b.cyl('kopi',x,y,.037,.0385,z+.050,z+.054,18); [cap(b,'keramikc',(x+.036+.020*math.sin(math.pi*k/5),y,z+.012+.036*k/5),(x+.036+.020*math.sin(math.pi*(k+1)/5),y,z+.012+.036*(k+1)/5),.005,.005,6) for k in range(5)]
def mangkuk(x,y): z=zk+.74; KD.cyl('keramikc',x,y,.045,.088,z,z+.062,24); KD.cyl('kuah',x,y,.080,.082,z+.052,z+.056,24); [cap(KD,'mie',(x+.055*math.cos(q),y+.055*math.sin(q),z+.058),(x+.055*math.cos(q+2.2),y+.055*math.sin(q+2.2),z+.066),.007,.007,6) for q in [k*.7 for k in range(9)]]; cap(KD,'telur',(x+.02,y+.02,z+.066),(x+.045,y+.025,z+.066),.024,.02,10); cap(KD,'daunb',(x-.03,y-.03,z+.066),(x-.05,y+.01,z+.070),.012,.008,6)
MJ=[(17.75,5.75),(20.05,5.85),(22.6,6.35)]
for k,(x,y) in enumerate(MJ): mejab2(x,y,.44); [bangku(x+q*.68,y) for q in (-1,1)]
bangku(22.6,7.05); payung(22.6+.0,5.55,'awp','awm'); payung(18.90,5.15,'payungk','kgelap',2.30,1.15)
KD.box('kemas1',19.98,20.05,5.98,6.05,zk+.74,zk+.86); KD.cyl('krm',20.14,5.98,.03,.03,zk+.74,zk+.84,12); mangkuk(20.05-.22,5.80); mangkuk(22.45,6.42); cangkir(KD,20.24,5.72,zk+.74); KD.cyl('keramikc',17.70,5.95,.07,.075,zk+.74,zk+.752,20); [KD.cyl('kbilah',17.68+q*.035,5.95,.022,.02,zk+.752,zk+.775,10) for q in (0,1)]
# pot tanaman & papan berdiri
for x,y,h_ in ((16.95,5.05,.55),(24.45,5.1,.7),(24.4,9.4,.8),(21.5,7.6,.6)):
    KD.cyl('krangka',x,y,.15,.20,zk,zk+.34,20); KD.cyl('kopi',x,y,.185,.185,zk+.32,zk+.33,20)
    for k in range(26): q=kr.uniform(0,6.28); r_=kr.uniform(.05,.24); z0=zk+.33; z1=z0+h_*kr.uniform(.45,1); dx,dy=r_*math.cos(q),r_*math.sin(q); w_=.035; px,py=-math.sin(q)*w_,math.cos(q)*w_; KD.add('daunb',[(x,y,z0),(x+dx*.6+px,y+dy*.6+py,(z0+z1)/2),(x+dx,y+dy,z1),(x+dx*.6-px,y+dy*.6-py,(z0+z1)/2)],[(0,1,2,3)])
KD.build('kedai',True,('keramikc','krm','payungk','bohlam','kbilah'))
for x,y,e_ in ((15.8,8.5,75),(17.2,8.5,75),(18.8,8.5,75),(20.3,8.5,75),(16.4,6.75,40),(19.5,6.9,40)):
    d=bpy.data.lights.new('kd','POINT'); d.energy=e_; d.shadow_soft_size=.18; d.color=(1,.84,.62); q=bpy.data.objects.new('kd',d); q.location=(x,y,zk+2.05); q.visible_camera=False; q.visible_glossy=False; COL.objects.link(q)
# penjual (baju biasa) & pengunjung
hidup('jual1',16.55,8.28,zk,.10,'meracik'); hidup('jual2',19.15,8.28,zk,-.05,'masak')
for n_,x,y,a_,j_ in (('ngopi1',17.75-.68,5.75,math.pi/2,'ngopi'),('ngopi2',17.75+.68,5.75,-math.pi/2,'ngopi'),('ngopi3',22.6,7.05,0,'makan')):
    r_=hidup(n_,x,y,zk,a_,j_)
    if r_ and j_=='ngopi': CB=Batch(); cangkir(CB,0,0,0); c_=CB.build('cangkir_'+n_,True,('keramikc',)); r_['cup']=c_.name
