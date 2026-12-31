# parkiran belakang: pelat cor beda warna, saluran air, pembatas roda, nomor slot, tiang lampu, tanaman, mobil acak
PB=Batch(); px0,px1,py0,py1=-12.4,17.4,31,41.2; zb=H0-.02; PB.box('beton',px0,px1,py0,py1,-.3,zb)
for x in np.arange(px0+3.72,px1-1,3.725): PB.box('abu',x-.007,x+.007,py0,py1,zb,zb+.003)
for y in (33.4,35.75,38.1): PB.box('abu',px0,px1,y-.007,y+.007,zb,zb+.003)
for a in ((px0,px1,py1-.18,py1),(px0,px0+.18,py0,py1),(px1-.18,px1,py0,py1)): PB.box('cat',*a,-.2,H0+1.9); PB.box('abu',a[0]-.05,a[1]+.05,a[2]-.05,a[3]+.05,H0+1.9,H0+1.98); 
for x in np.arange(px0+.2,px1,3.68): PB.box('cat',x-.16,x+.16,py1-.26,py1-.17,zb,H0+1.9); PB.box('abu',x-.20,x+.20,py1-.30,py1+.05,H0+1.98,H0+2.05)
PB.box('dado',px0+.2,px1-.2,py1-.192,py1-.178,zb,zb+.45)
for k in range(int((px1-px0-.4)/.5)): x=px0+.2+k*.5; PB.box('abu',x+.01,x+.49,32.0,32.24,zb+.002,zb+.012); [PB.box('hitamk2',x+.05+i*.075,x+.085+i*.075,32.03,32.21,zb+.012,zb+.0135) for i in range(6)]
UR=[('granmax',(.86,.87,.88),0),('ayla',(.80,.30,.03),1),('sigra',(.50,.51,.53),0),None,('rocky',(.62,.02,.03),1),('sigra',(.86,.87,.88),0),('ayla',(.10,.105,.115),1),('granmax',(.09,.095,.10),1),('rocky',(.30,.31,.32),0),('ayla',(.86,.87,.88),0)]
FT=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-Black.otf')
for k,u in enumerate(UR):
    x=-10.6+k*2.72
    for dx in ((-1.36,1.36) if k==0 else (1.36,)): PB.box('putihcat',x+dx-.05,x+dx+.05,36.15,40.75,zb,zb+.006)
    for sx in (-.62,.62): PB.box('beton2',x+sx-.42,x+sx+.42,40.42,40.56,zb,zb+.11); [PB.box('kuning',x+sx-.42+i*.21,x+sx-.32+i*.21,40.415,40.565,zb+.02,zb+.113) for i in range(4)]
    tx=bpy.data.curves.new('no','FONT'); tx.body=f'{k+1:02d}'; tx.font=FT; tx.size=.52; tx.align_x='CENTER'; o=bpy.data.objects.new('no',tx); tx.materials.append(MT['putihcat']); o.location=(x,35.72,zb+.006); COL.objects.link(o)
    if u: n_,c_,bal=u; put_car(x+R.uniform(-.13,.13),38.15+R.uniform(-.28,.22),(math.pi/2 if bal else -math.pi/2)+R.uniform(-.045,.045),zb,n_,c_)
MT['beton2']=halus_mat('beton2',(.66,.66,.65),(.58,.58,.575),4,.6,.1,120)
for x,y in ((-12.0,40.6),(16.9,40.7)): cap(PB,'besi',(x,y,zb),(x,y,5.6),.06,.045,12); cap(PB,'besi',(x,y,5.5),(x+(.9 if x<0 else -.9),y-.5,5.75),.035,.03,8); q=(x+(1.0 if x<0 else -1.0),y-.55); PB.obox('abu',*q,.55,.24,5.68,5.76,.5 if x<0 else -.5); PB.obox('lampud',*q,.45,.17,5.672,5.68,.5 if x<0 else -.5)
for i,x in enumerate((-12.05,-11.45,17.0,16.45)): PB.cyl('beton2',x+.0,34.6+(i%2)*.7,.17,.24,zb,zb+.42,18); inst(PD[(0,2,1,0)[i]],(x,34.6+(i%2)*.7,zb+.30),i*1.7,(.62,.5,.66,.48)[i])
PB.build('parkiran',True,('besi',))
# semak & rumput tinggi di balik tembok, tinggi dan jenis acak
for i in range(46): x=-15+i*.78+R.uniform(-.3,.3); inst(PD[R.choice((0,0,1,2))],(x,42.2+R.random()*3.2,R.uniform(.3,1.0)),R.random()*6.28,R.uniform(1.5,2.9))
for i in range(60): inst(R.choice(PD[:2]),(R.uniform(-22,28),R.uniform(46,58),0),R.random()*6.28,R.uniform(1.6,3.2))
