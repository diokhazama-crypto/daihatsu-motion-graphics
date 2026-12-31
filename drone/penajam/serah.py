# serah terima mobil baru: Sigra perak berpita merah, kunci simbolis dipegang berdua, keluarga & sales bertepuk tangan
SX,SY=11.10,9.65; SG=put_car(SX,SY,-math.pi/2,H0,'sigra',(.30,.31,.33)); bpy.context.view_layer.update()
MT.update(satin=mat('satin',(.62,.006,.022),.24,coat=.7,spec=.8), satin2=mat('satin2',(.42,.004,.014),.30,coat=.5), emas=mat('emas',(.83,.56,.16),.22,metal=1)); PT_=Batch(); bb=[Vector(v) for v in SG.bound_box]; cx0,cx1=min(v.x for v in bb),max(v.x for v in bb)
Mw=Matrix.Translation((SX,SY,H0))@Matrix.Rotation(-math.pi/2,4,'Z')
def muka_mobil(x,y):              # tinggi permukaan bodi di titik lokal (x depan, y kiri)
    h=SG.ray_cast(Vector((x,y,4)),Vector((0,0,-1))); return h[1].z if h[0] else None
def lajur(P,l,m='satin'):         # pita rata mengikuti bodi, P titik lokal
    P=[Vector(p) for p in P]; V=[]
    for i,p in enumerate(P): t=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]); t.z=0; n=Vector((-t.y,t.x,0)).normalized()*l; V+=[tuple(Mw@(p-n)),tuple(Mw@(p+n))]
    PT_.add(m,V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(P)-1)])
def turun(P): 
    o=[]
    for x,y in P:
        z=max([q for q in (muka_mobil(x,y),muka_mobil(x+.03,y),muka_mobil(x-.03,y)) if q is not None] or [None],key=lambda q:q or 0)
        if z is not None: o.append((x,y,z+.012))
    return o
lajur(turun([(x,0) for x in np.linspace(cx1-.10,cx0+.25,70)]),.065); lajur(turun([(.0,y) for y in np.linspace(-.70,.70,40)]),.065)
xb_=cx1-.72; zb_=muka_mobil(xb_,0)+.03                                          # simpul besar di atas kap mesin
def putar_(p,rz_,rx_): return Matrix.Rotation(rz_,3,'Z')@(Matrix.Rotation(rx_,3,'X')@Vector(p))
for sg in (-1,1):
    for ly,(pj,tg_,lb,rz_) in enumerate(((.46,.17,.085,.0),(.38,.15,.075,.42),(.38,.15,.075,-.42),(.27,.13,.065,.15))):      # putaran pita berlapis
        n_=26; V=[]
        for i in range(n_+1):
            a=2*math.pi*i/n_; y_=pj*(1-math.cos(a))/2; z_=tg_*math.sin(a)*(.35+.65*(1-math.cos(a))/2)+.10+.03*ly; w_=lb*(.35+.65*abs(math.sin(a/2))**.8)
            for e in (-1,1): p=putar_((e*w_+.012*math.sin(a*3+ly),y_,z_),rz_,.10*ly); V.append(tuple(Mw@Vector((xb_+p.x,sg*p.y,zb_+p.z))))
        PT_.add('satin' if ly%2==0 else 'satin2',V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n_)])
    lajur(turun([(xb_+u*.50,sg*(.04+u*.34+.03*math.sin(u*7))) for u in np.linspace(0,1,18)]),.055,'satin2')       # ekor pita
V=[];F_=[]                                                                      # simpul tengah
for i in range(9):
    for k in range(14): a,b_=math.pi*i/8,2*math.pi*k/14; V.append(tuple(Mw@Vector((xb_+.075*math.sin(a)*math.cos(b_),.065*math.sin(a)*math.sin(b_),zb_+.13+.085*math.cos(a)))))
F_=[(i*14+k,i*14+(k+1)%14,(i+1)*14+(k+1)%14,(i+1)*14+k) for i in range(8) for k in range(14)]; PT_.add('satin',V,F_)
PT_.build('pitamobil',True,('satin','satin2'))
# kunci simbolis emas ~70 cm
KUNCI.z=H0+1.10; KB=Batch(); [cap(KB,'emas',(-.33+.11*math.cos(a),0,.11*math.sin(a)),(-.33+.11*math.cos(a+.36),0,.11*math.sin(a+.36)),.020,.020,10) for a in np.arange(0,6.2,.35)]; cap(KB,'emas',(-.22,0,0),(.36,0,0),.021,.021,12)
[KB.box('emas',x,x+.045,-.011,.011,-l,0) for x,l in ((.20,.10),(.26,.075),(.31,.11))]; cap(KB,'emas',(-.215,0,0),(-.185,0,0),.034,.034,12); KJ=KB.build('kunci',False,('emas',)); KO=inst(KJ,tuple(KUNCI),0)
cap(DP2:=Batch(),'satin',(-.33,-.02,-.12),(-.30,-.03,-.30),.012,.016,8); cap(DP2,'satin',(-.33,-.02,-.12),(-.37,-.03,-.27),.012,.016,8); inst(DP2.build('pitakunci',False,('satin',)),tuple(KUNCI),0)
