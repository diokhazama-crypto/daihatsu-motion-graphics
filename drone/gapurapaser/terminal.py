# Terminal Antar Kota (Tepian Batang) di kanan jalan & Indomaret + Point Coffee di seberangnya (kiri). Letak & ukuran: satelit; kantor terminal: foto pengunjung Apr 2023 (papan biru, seng, jendela putih berkisi, papan nama krem), dibuat bersih.
B=Batch()
MT.update(papanbiru=mat('papanbiru',(.34,.43,.55),.6),lisputih=mat('lisputih',(.80,.80,.76),.5),sengb=mat('sengb',(.46,.52,.56),.38,metal=.35),sengc=mat('sengc',(.16,.085,.075),.5),term=mat('term',(1,1,1),.5,tex=GP+'term'),spandt=mat('spandt',(1,1,1),.5,tex=GP+'spanduk'),indo=mat('indo',(1,1,1),.35,tex=GP+'indo'),halterm=halus_mat('halterm',(.40,.385,.36),(.33,.315,.29),.25,.85,.25,60,.25),tanaht=halus_mat('tanaht',(.42,.35,.25),(.35,.28,.19),.3,.9,.4,50,.2))
MT['kacai']=jaring('kacai',(.10,.16,.18),.28)
_m=bpy.data.materials.new('terangi'); _m.use_nodes=True; _e=_m.node_tree.nodes.new('ShaderNodeEmission'); _e.inputs[0].default_value=(1,.97,.9,1); _e.inputs[1].default_value=5.; _m.node_tree.links.new(_e.outputs[0],next(n for n in _m.node_tree.nodes if n.type=='OUTPUT_MATERIAL').inputs[0]); MT['terangi']=_m
def rangka(cx,cy,z,a):      # kerangka setempat -> fungsi titik & balok
    a=math.radians(a); c_0,s_0=math.cos(a),math.sin(a); F_=lambda u,v,q:(cx+u*c_0-v*s_0,cy+u*s_0+v*c_0,z+q)
    def K_(m,u0,u1,v0,v1,z0,z1): B.add(m,[F_(*p) for p in ((u0,v0,z0),(u1,v0,z0),(u1,v1,z0),(u0,v1,z0),(u0,v0,z1),(u1,v0,z1),(u1,v1,z1),(u0,v1,z1))],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(3,2,1,0)])
    return F_,K_
KTK=[(0,1),(1,1),(1,0),(0,0)]      # uv: kiri atas, kanan atas, kanan bawah, kiri bawah
def papan_(F_,m,u0,u1,v,z0,z1): B.add(m,[F_(u0,v,z1),F_(u1,v,z1),F_(u1,v,z0),F_(u0,v,z0)],[(0,1,2,3)],[[KTK[0],KTK[1],KTK[2],KTK[3]]])      # u0 = kiri pembaca
ztm=ZTM+.10
# halaman
B.add('halterm',[(*p,ztm) for p in ((3,-246),(50.5,-243),(43.4,-180),(5,-186),(-3,-202),(-2,-236))],[tuple(range(6))]); B.add('tanaht',[(*p,ztm+.03) for p in ((24,-243),(46,-241),(40,-209),(28,-206),(23,-216))],[tuple(range(5))])
for p,q in zip(((24,-243),(46,-241),(40,-209),(28,-206),(23,-216)),((46,-241),(40,-209),(28,-206),(23,-216),(24,-243))): d_=math.degrees(math.atan2(q[1]-p[1],q[0]-p[0])); F_,K_=rangka((p[0]+q[0])/2,(p[1]+q[1])/2,ztm,d_); L_=math.dist(p,q)/2; K_('lisputih',-L_,L_,-.1,.1,0,.18)
for k in range(9): F_,K_=rangka(10+k*3.1,-187+k*.55,ztm,8); K_('putihcat',-.06,.06,-5,0,.005,.012)      # petak parkir
# kantor terminal: muka ke utara (halaman)
F_,K_=rangka(21,-250.2,ztm,6.2); KEP.append((21,-250,20)); W_2=17.5
K_('beton',-W_2-.4,W_2+10,-4.4,6.6,-.9,.12); K_('papanbiru',-W_2,W_2,-4,4,.1,3.7); K_('lisputih',-W_2,W_2,-4.02,4.05,3.7,4.25)
for u in np.arange(-W_2+.25,W_2,.25): K_('celah',u-.012,u+.012,4.0,4.012,.15,3.7)
for v in np.arange(-3.75,4,.25): K_('celah',W_2,W_2+.012,v-.012,v+.012,.15,3.7)
def jendela(u): K_('lisputih',u-.42,u+.42,4,4.07,.75,2.95); K_('hitamk',u-.30,u+.30,4.07,4.08,.87,2.22); [K_('lisputih',u-.32,u+.32,4.07,4.10,q,q+.05) for q in (2.34,2.47,2.60,2.73)]; K_('lisputih',u-.34,u+.34,4.07,4.10,2.20,2.30)
for u in np.arange(-15.9,11.6,1.72): abs(u+5.6)>1.3 and jendela(u)
for u in (-5.6,13.6): K_('lisputih',u-1.0,u+1.0,4,4.07,.12,2.95); K_('krem5',u-.88,u+.88,4.07,4.09,.12,2.2); K_('celah',u-.01,u+.01,4.09,4.10,.12,2.2); K_('hitamk',u-.88,u+.88,4.07,4.08,2.3,2.82); [K_('lisputih',u-.88,u+.88,4.08,4.10,q,q+.05) for q in (2.42,2.55,2.68)]
papan_(F_,'term',14.9,12.3,4.10,3.0,4.08)
B.add('sengb',[F_(-W_2-.4,3.9,3.66),F_(W_2+.4,3.9,3.66),F_(W_2+.4,6.3,3.02),F_(-W_2-.4,6.3,3.02)],[(0,1,2,3),(3,2,1,0)]); K_('lisputih',-W_2-.4,W_2+.4,6.27,6.33,2.9,3.04)
for u in np.arange(-W_2-.3,W_2+.4,.3): cap(B,'sengb',F_(u,3.9,3.675),F_(u,6.3,3.035),.022,.022,5)
for s_1 in (-1,1): B.add('sengc',[F_(-W_2-.9,s_1*5.2,4.1),F_(W_2+.9,s_1*5.2,4.1),F_(W_2+.9,0,5.6),F_(-W_2-.9,0,5.6)],[(0,1,2,3),(3,2,1,0)])
for u in (-W_2,W_2): B.add('papanbiru',[F_(u,-4,4.2),F_(u,4,4.2),F_(u,0,5.55)],[(0,1,2),(2,1,0)])
# ruang tunggu beratap di sisi jalan, spanduk, bangku
B.add('sengb',[F_(W_2+.3,-4,4.0),F_(W_2+9.3,-4,3.6),F_(W_2+9.3,5.6,3.6),F_(W_2+.3,5.6,4.0)],[(0,1,2,3),(3,2,1,0)]); [cap(B,'kayutua',F_(u,v,0),F_(u,v,3.7),.07,.07,8) for u in (W_2+3,W_2+6,W_2+9) for v in (-3.7,5.3)]; [cap(B,'kayutua',F_(W_2+.3,v,3.85),F_(W_2+9.3,v,3.5),.06,.06,6) for v in (-3.7,.8,5.3)]
papan_(F_,'spandt',W_2+8.7,W_2+3.3,5.42,1.95+.55,1.95+2.2); [(K_('kayutua',W_2+1,W_2+8,v,v+.4,.42,.48),[K_('kayutua',u,u+.08,v,v+.4,.1,.42) for u in (W_2+1.2,W_2+4.4,W_2+7.7)]) for v in (-2.5,.2,2.9)]
# pos kecil & warung sisi barat
F_,K_=rangka(27,-235,ztm,8); K_('wall',-1.6,1.6,-3.2,3.2,0,2.7); K_('hitamk',1.6,1.63,-2.2,2.2,1.,2.1); K_('hitamk',-1.2,1.2,3.2,3.23,1.,2.1); K_('abuat',-2.1,2.1,-3.8,3.8,2.7,2.85)
toko(-9.5,-208.5,9,12,5,AB); toko(-9,-219.8,12,16,5,CK); toko(-10,-231.5,9,15,5,CK); toko(74,-249,6,5,187,AB,3.1,1)
# mobil travel & angkutan (semua Daihatsu)
PTH,PRK=(.86,.87,.88),(.50,.51,.53)
for x,y,a,k,c in ((2.5,-194.4,0,'granmax',PTH),(7,-201.5,.05,'granmax',PTH),(3.6,-206.5,.05,'sigra',(.03,.03,.035)),(3.6,-219.7,-1.5,'granmax',PTH),(4.1,-226.5,-1.5,'granmax',PTH),(5.6,-235.5,-1.5,'granmax',PTH),(15.5,-221.6,.75,'granmax',PTH),(33,-198,-1.45,'sigra',PRK),(30,-198.4,-1.45,'ayla',(.62,.02,.03)),(21,-241.2,.1,'granmax',PTH)): put_car(x,y,a,ztm+.01,k,c)
# ---------- Indomaret + Point Coffee ----------
F_,K_=rangka(77.5,-202.4,ztm,187); KEP.append((77,-202,15)); D_2,W_3=9.,7.6      # u = ke jalan
B.add('betonp',[F_(17.2,-W_3-1.5,0),F_(17.2,W_3+1.5,0),F_(D_2-.2,W_3+1.5,.02),F_(D_2-.2,-W_3-1.5,.02)],[(0,1,2,3),(3,2,1,0)]); K_('beton',-D_2-.2,D_2+1.6,-W_3-.3,W_3+.3,-.9,.18)
[K_('putihcat',11.2,16.2,v-.05,v+.05,.03,.04) for v in np.arange(-W_3,W_3+.1,2.53)]
K_('gputih',-D_2,-D_2+.2,-W_3,W_3,.1,4.3); [K_('gputih',-D_2,D_2,min(s_1*W_3,s_1*(W_3-.2)),max(s_1*W_3,s_1*(W_3-.2)),.1,4.3) for s_1 in (-1,1)]; K_('gputih',-D_2-.1,D_2+.1,-W_3-.1,W_3+.1,4.3,4.5); K_('abuat',-D_2+.3,D_2-.3,-W_3+.3,W_3-.3,4.5,4.56)
K_('wall',-D_2+.2,D_2,-W_3+.2,W_3-.2,.18,.2); K_('terangi',-D_2+1,D_2-.6,-W_3+.6,W_3-.6,3.2,3.22)
for v in np.arange(-W_3+1.6,W_3-1,1.9):      # rak barang
    K_('gputih',-D_2+2,D_2-3.4,v-.3,v+.3,.2,.3)
    for j in range(4):
        for u in np.arange(-D_2+2.1,D_2-3.6,.5): K_(WR[G5.integers(len(WR))],u,u+.44,v-.26,v+.26,.35+j*.38,.35+j*.38+.28)
K_('kayutua',D_2-2.6,D_2-1.9,1.8,6.2,.2,1.2); K_('hijaul',D_2-.06,D_2-.03,2.6,5.6,2.45,2.95)      # meja kasir & lis hijau Point Coffee
K_('kacai',D_2-.02,D_2,-W_3+.2,W_3-.2,.2,3.1)
for v in np.linspace(-W_3+.1,W_3-.1,8): K_('lisputih',D_2-.05,D_2+.05,v-.05,v+.05,.18,3.15)
K_('lisputih',D_2-.05,D_2+.05,-W_3,W_3,2.35,2.43); K_('mspbu',D_2-.03,D_2+.06,-W_3,W_3,.18,.42)
B.add('indo',[F_(D_2+1.3,-W_3-.1,4.55),F_(D_2+1.3,W_3+.1,4.55),F_(D_2+1.3,W_3+.1,3.05),F_(D_2+1.3,-W_3-.1,3.05)],[(0,1,2,3)],[[KTK[0],KTK[1],KTK[2],KTK[3]]])
K_('gputih',D_2,D_2+1.27,-W_3-.1,W_3+.1,3.05,4.55)
for s_1 in (-1,1):      # lis samping berulang dengan tulisan
    V_=[F_(-D_2,s_1*(W_3+.13),4.55),F_(D_2+1.3,s_1*(W_3+.13),4.55),F_(D_2+1.3,s_1*(W_3+.13),3.05),F_(-D_2,s_1*(W_3+.13),3.05)]; uv=[KTK[0],KTK[1],KTK[2],KTK[3]] if s_1<0 else [KTK[1],KTK[0],KTK[3],KTK[2]]
    B.add('indo',V_,[(0,1,2,3)],[uv])
p_=F_(16.4,-W_3-.6,0); cap(B,'lisputih',p_,(p_[0],p_[1],p_[2]+6.4),.13,.11,10)      # papan tiang menghadap dua arah jalan
K_('gputih',15.,17.8,-W_3-.68,-W_3-.52,5.6,6.5)
for s_1 in (-1,1):
    v=-W_3-.6+s_1*.10; V_=[F_(15.02,v,6.48),F_(17.78,v,6.48),F_(17.78,v,5.62),F_(15.02,v,5.62)]; U0,U1=.26,.74; a_=[(U0,1),(U1,1),(U1,0),(U0,0)] if s_1<0 else [(U1,1),(U0,1),(U0,0),(U1,0)]; B.add('indo',V_,[(0,1,2,3)],[a_])
for v,k,c in ((-3.8,'sigra',PTH),(3.9,'ayla',(.86,.50,.02))): q=F_(13.6,v,0); put_car(q[0],q[1],math.radians(187),ztm+.03,k,c)
B.build('terminal'); print('terminal jadi',flush=True)
def jterm(x,y): return (kotak(x,y,-5,52,-250,-178)>0)&(kotak(x,y,62,90,-214,-190)>0)
