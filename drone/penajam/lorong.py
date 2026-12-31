# lorong tengah: dinding polos TANPA pintu & jendela (permintaan pengguna), pelat lantai cor, plint, pipa, AC, panel listrik, lampu yang berbeda-beda
Q=Batch(); MT.update(rambu=mat('rambu',(1,1,1),.3,tex='pnj_rambu',etex='pnj_rambu',ealways=.08,coat=.3), kuning=mat('kuning',(.86,.58,.02),.5), pvc=mat('pvc',(.74,.75,.76),.35), apar=mat('apar',(.62,.015,.02),.22,coat=.7), cermin=mat('cermin',(.92,.93,.94),.02,metal=1))
z0=H0; YL=[YF+.02,YF+5,YF+10,YB-.4]
for y in np.arange(YF+.6,YB,2.4): Q.box('abu',LA,LB,y-.006,y+.006,z0+.001,z0+.0045)
Q.box('abu',3.394,3.406,YF+.02,YB,z0+.001,z0+.004)
for x,sg in ((LA,1),(LB,-1)):       # dado abu muda, plint, pilaster di bawah tiap balok
    f=lambda a,b_:(min(x+sg*a,x+sg*b_),max(x+sg*a,x+sg*b_))
    Q.box('dado',*f(-.01,.014),YF+.05,YB-.06,z0+.12,z0+1.05); Q.box('abu',*f(-.01,.024),YF+.05,YB-.06,z0,z0+.12); Q.box('pvc',*f(-.01,.020),YF+.05,YB-.06,z0+1.05,z0+1.085)
    for y in YL[1:3]: Q.box('cat',*f(-.01,.10),y-.02,y+.42,z0,F1-.38); Q.box('abu',*f(-.01,.112),y-.032,y+.432,z0,z0+.12)
MT['dado']=halus_mat('dado',(.60,.62,.64),(.56,.58,.60),1.5,.38,.05,140)
def acl(y,z,s):                     # unit luar AC: kisi, kipas, pipa turun
    x=LB; a,b_=y,y+.80*s; Q.box('putihcat',x-.33,x-.05,a,b_,z,z+.56*s); cy_,cz_=a+.31*s,z+.28*s
    for r_ in (.05,.10,.15,.20,.235):
        for k in range(28): t1,t2=k*.2244,(k+1)*.2244; cap(Q,'besi',(x-.342,cy_+r_*s*math.cos(t1),cz_+r_*s*math.sin(t1)),(x-.342,cy_+r_*s*math.cos(t2),cz_+r_*s*math.sin(t2)),.0035,.0035,4)
    Q.add('abu',[(x-.332,cy_+.24*s*math.cos(k*.2244),cz_+.24*s*math.sin(k*.2244)) for k in range(28)],[tuple(range(28))])
    for k in range(5): t1=k*1.2566; Q.quad('besi',(x-.336,cy_,cz_),(x-.337,cy_+.2*s*math.cos(t1),cz_+.2*s*math.sin(t1)),(x-.335,cy_+.2*s*math.cos(t1+.6),cz_+.2*s*math.sin(t1+.6)),(x-.336,cy_+.03,cz_))
    for k in range(9): Q.box('abu',x-.334,x-.329,a+.60*s,b_-.03,z+.06+k*.05*s,z+.066+k*.05*s)
    for yy_ in (a+.1,b_-.12): Q.box('besi',x-.36,x,yy_,yy_+.03,z-.035,z)
    cap(Q,'pvc',(x-.10,b_-.02,z+.12),(x-.045,b_+.07,z+.05),.018,.018,8); cap(Q,'pvc',(x-.045,b_+.07,z+.05),(x-.045,b_+.07,z0+1.1),.018,.018,8)
acl(YF+3.75,z0+2.62,1.0); acl(YF+9.0,z0+2.78,.88)
# pipa & kabel sepanjang plafon, talang turun
for (x,z,r_,m) in ((LA+.10,F1-.52,.032,'pvc'),(LA+.18,F1-.50,.018,'hitamk2'),(LB-.07,F1-.55,.045,'pvc')):
    cap(Q,m,(x,YF+.1,z),(x,YB-.05,z),r_,r_,10); [Q.box('besi',x-r_-.012,x+r_+.012,y-.012,y+.012,z-r_-.006,z+r_+.006) for y in np.arange(YF+.8,YB,1.9)]
cap(Q,'pvc',(LA+.07,YF+10.62,z0+.02),(LA+.07,YF+10.62,F1-.5),.042,.042,12); [Q.cyl('pvc',LA+.07,YF+10.62,.052,.052,z0+z_,z0+z_+.06,12) for z_ in (.5,1.9)]
Q.box('abu',LA,LA+.13,YF+4.0,YF+4.42,z0+1.35,z0+1.95); Q.box('pvc',LA+.13,LA+.137,YF+4.03,YF+4.39,z0+1.38,z0+1.92); Q.box('kuning',LA+.137,LA+.139,YF+4.16,YF+4.26,z0+1.70,z0+1.80); cap(Q,'pvc',(LA+.05,YF+4.2,z0+1.95),(LA+.05,YF+4.2,F1-.5),.014,.014,8)
# APAR, papan parkir, cermin cembung, polisi tidur
Q.cyl('apar',LB-.15,YF+6.35,.075,.075,z0+.62,z0+1.02,18); Q.cyl('apar',LB-.15,YF+6.35,.075,.03,z0+1.02,z0+1.09,18,cap=False); Q.cyl('besi',LB-.15,YF+6.35,.022,.022,z0+1.09,z0+1.16,10); cap(Q,'hitamk2',(LB-.15,YF+6.31,z0+1.13),(LB-.19,YF+6.25,z0+.80),.010,.010,8)
Q.box('rambu',3.0-.55,3.0+.55,YF+5.05-.10,YF+5.05-.06,F1-.80,F1-.36); Q.quad('rambu',(2.45,YF+4.945,F1-.80),(3.55,YF+4.945,F1-.80),(3.55,YF+4.945,F1-.36),(2.45,YF+4.945,F1-.36),UVF); [cap(Q,'besi',(x,YF+4.97,F1-.38),(x,YF+4.97,F1-.04),.01,.01,6) for x in (2.6,3.4)]
for i in range(16): x=LA+.05+i*(LB-LA-.1)/16; Q.add('kuning' if i%2 else 'hitamk2',[(x,YB-1.15,z0+.002),(x+.244,YB-1.15,z0+.002),(x+.244,YB-1.05,z0+.05),(x,YB-1.05,z0+.05),(x+.244,YB-.93,z0+.05),(x,YB-.93,z0+.05),(x+.244,YB-.83,z0+.002),(x,YB-.83,z0+.002)],[(0,1,2,3),(3,2,4,5),(5,4,6,7)])
# lampu: neon ganda di depan, bohlam sangkar di tengah, neon tunggal di belakang
for dx in (-.07,.07): cap(Q,'lampud',(2.8,YF+2.5+dx,F1-.12),(4.0,YF+2.5+dx,F1-.12),.018,.018,10)
Q.box('putihcat',2.74,4.06,YF+2.38,YF+2.62,F1-.10,F1-.02); Q.cyl('besi',3.4,YF+7.6,.09,.09,F1-.10,F1-.01,16); Q.cyl('lampud',3.4,YF+7.6,.05,.07,F1-.26,F1-.10,14); Q.cyl('lampud',3.4,YF+7.6,.0,.05,F1-.29,F1-.26,14); [cap(Q,'besi',(3.4+.09*math.cos(k*1.047),YF+7.6+.09*math.sin(k*1.047),F1-.10),(3.4+.05*math.cos(k*1.047),YF+7.6+.05*math.sin(k*1.047),F1-.33),.004,.004,5) for k in range(6)]
Q.box('putihcat',3.36,3.44,YF+11.9,YF+13.1,F1-.09,F1-.02); cap(Q,'lampud',(3.4,YF+11.95,F1-.11),(3.4,YF+13.05,F1-.11),.018,.018,10)
Q.build('lorong',True,('pvc','apar','lampud'))
motor('scoopy',1.98,YF+1.75,H0,1.52); motor('nmax',1.97,YF+3.95,H0,1.61); motor('vario',1.98,YF+8.35,H0,1.54,'b'); motor('stylo',1.98,YF+6.3,H0,1.56)   # sejajar dinding, tidak ada yang menembus
for y_,en,sx in ((YF+2.5,66,1.2),(YF+7.6,72,.3),(YF+12.5,78,.4)):
    d=bpy.data.lights.new('lr','AREA'); d.shape='RECTANGLE'; d.size,d.size_y=max(sx,.5),.5; d.energy=en; d.color=(1,.94,.85); q=bpy.data.objects.new('lr',d); q.location=(3.4,y_,F1-.42); q.visible_camera=False; q.visible_glossy=False; COL.objects.link(q)
