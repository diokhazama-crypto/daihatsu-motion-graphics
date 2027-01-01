# lapangan berpagar (Taka Ballpark) & lapangan tenis di kanan jalan, rumput stadion: garis batas dari satelit, pagar hijau tinggi & tribun dari foto pengunjung Nov 2026; rumput sengaja hijau (permintaan pengguna)
B=Batch()
MT.update(hijau1=halus_mat('hijau1',(.10,.27,.045),(.07,.21,.035),.8,.7,.3,90),hijau2=halus_mat('hijau2',(.065,.19,.03),(.05,.155,.025),.8,.7,.3,90),tenis1=halus_mat('tenis1',(.02,.13,.36),(.02,.11,.31),.5,.6,.1,40),tenis2=halus_mat('tenis2',(.04,.25,.10),(.035,.21,.085),.5,.6,.1,40),pagarh=mat('pagarh',(.02,.16,.07),.5))
def jaring(nm,c,a):
    m=bpy.data.materials.new(nm); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); o=n.nodes.new('ShaderNodeOutputMaterial'); x=n.nodes.new('ShaderNodeMixShader'); t=n.nodes.new('ShaderNodeBsdfTransparent'); d=n.nodes.new('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value=(*c,1); x.inputs[0].default_value=a; n.links.new(t.outputs[0],x.inputs[1]); n.links.new(d.outputs[0],x.inputs[2]); n.links.new(x.outputs[0],o.inputs[0]); return m
MT['jaringh']=jaring('jaringh',(.03,.20,.09),.22); MT['jaringp']=jaring('jaringp',(.85,.85,.85),.22)
LAP=np.array([(68.2,-640.5),(85.5,-641),(101.4,-643.5),(113.3,-648),(121.2,-655),(125.6,-667),(128.6,-680),(131,-709),(63.8,-723),(55.3,-718.7),(51.4,-710),(51.9,-700),(56.8,-680),(61.8,-663)],float); zlp=ZS
def iris(P,a,b):      # potong poligon cembung di antara a<y<b
    for s_,h_ in ((1,a),(-1,b)):
        Q=[]
        for p,q in zip(P,P[1:]+P[:1]):
            u,v=s_*(p[1]-h_),s_*(q[1]-h_)
            if u>=0: Q.append(p)
            if u*v<0: k=u/(u-v); Q.append((p[0]+(q[0]-p[0])*k,p[1]+(q[1]-p[1])*k))
        P=Q
        if len(P)<3: return []
    return P
def rumput_(P,z,lebar=6.):
    ys=[p[1] for p in P]; e=np.arange(min(ys),max(ys)+lebar,lebar)
    for k,(a,b) in enumerate(zip(e,e[1:])):
        Q=iris(list(P),a,b)
        if len(Q)>2: B.add(('hijau1','hijau2')[k%2],[(*q,z) for q in Q],[tuple(range(len(Q)))] if sum(Q[i][0]*Q[(i+1)%len(Q)][1]-Q[(i+1)%len(Q)][0]*Q[i][1] for i in range(len(Q)))>0 else [tuple(range(len(Q)))[::-1]])
def garis_(P,z,w=.12,tutup=True):
    for p,q in zip(P,P[1:]+(P[:1] if tutup else [])):
        d=np.array(q,float)-p; L=np.hypot(*d); d/=L; n=np.array([-d[1],d[0]])*w/2; p_,q_=np.array(p)-d*w/2,np.array(q)+d*w/2; B.quad('putihcat',(*(p_-n),z),(*(q_-n),z),(*(q_+n),z),(*(p_+n),z))
def pagar_(P,z,h,jar='jaringh',tutup=True,sp=4.):
    for p,q in zip(P,P[1:]+(P[:1] if tutup else [])):
        L=math.dist(p,q); n=max(1,round(L/sp)); B.quad(jar,(*p,z),(*q,z),(*q,z+h),(*p,z+h)); [cap(B,'pagarh',(*p,z+k),(*q,z+k),.035,.035,6) for k in (.1,h/2,h)]; [B.cyl('pagarh',p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n,.055,.055,z-.5,z+h,8) for i in range(n)]
LP=[tuple(p) for p in LAP]; c_=LAP.mean(0); luar=[tuple(c_+(p-c_)*1.03) for p in LAP]
B.add('beton',[(*p,zlp+.05) for p in luar],[tuple(range(len(luar)))[::-1]]); rumput_(LP,zlp+.10); pagar_(luar,zlp,6.)
# lapangan bola 44 x 60 di dalamnya, sejajar sisi barat
la=math.radians(-12); fb=lambda u,v,q=.13:(86+u*math.cos(la)-v*math.sin(la),-678+u*math.sin(la)+v*math.cos(la))
def bola_(f,w,l,z,gw=7.3):
    w/=2; l/=2; garis_([f(-w,-l),f(w,-l),f(w,l),f(-w,l)],z); garis_([f(-w,0),f(w,0)],z,tutup=False); garis_([f(6.5*math.cos(t),6.5*math.sin(t)) for t in np.linspace(0,6.2832,32,endpoint=False)],z)
    for s in (-1,1):
        garis_([f(-w*.55,s*l),f(-w*.55,s*(l-11)),f(w*.55,s*(l-11)),f(w*.55,s*l)],z,tutup=False); a,b,c,d=f(-gw/2,s*l),f(gw/2,s*l),f(gw/2,s*(l+1.8)),f(-gw/2,s*(l+1.8))
        for p,q in (((*a,z),(*a,z+2.44)),((*b,z),(*b,z+2.44)),((*a,z+2.44),(*b,z+2.44))): cap(B,'gputih',p,q,.07,.07,8)
        B.quad('jaringp',(*a,z+2.44),(*b,z+2.44),(*c,z),(*d,z)); B.add('jaringp',[(*a,z),(*a,z+2.44),(*d,z),(*b,z),(*b,z+2.44),(*c,z)],[(0,1,2),(3,4,5)])
bola_(fb,44,60,zlp+.13,5.)
for u,v in ((-26.4,-9),(-26.4,8)):      # bangku pemain beratap
    x,y=fb(u+2.5,v); B.obox('beton',x,y,2,7,zlp+.05,zlp+.5,la); B.obox('biruat',x,y,2.6,7.6,zlp+2.5,zlp+2.62,la); [B.cyl('pagarh',x+a,y+b,.05,.05,zlp,zlp+2.5,6) for a in (-1,1) for b in (-3.3,3.3)]
# stadion: rumput hijau bergaris
sx_0,sy_0=STAD; ovl=[(sx_0+46*math.cos(t),sy_0+46*math.sin(t)+(1 if math.sin(t)>0 else -1)*40) for t in np.linspace(.001,2*math.pi+.001,64,endpoint=False)]; rumput_(ovl,ZS+.10,8.); bola_(lambda u,v:(sx_0+u,sy_0+v),66,104,ZS+.13)
# lapangan tenis di pelat beton (satelit), berpagar
tx,ty,ta=63.8,-751.,math.radians(13.4); ft=lambda u,v:(tx+u*math.cos(ta)-v*math.sin(ta),ty+u*math.sin(ta)+v*math.cos(ta)); zt=float(tinggi(tx,ty)[0])+.30
sg4=lambda w,l:[ft(-w,-l),ft(w,-l),ft(w,l),ft(-w,l)]
def dtr(m,w,l,z0,z1): P=sg4(w,l); B.add(m,[(*p,z0) for p in P]+[(*p,z1) for p in P],[(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
dtr('beton',9.6,18.6,zt-1.5,zt); dtr('tenis2',9.1,18.1,zt,zt+.02); dtr('tenis1',5.485,11.885,zt+.02,zt+.03); z_=zt+.045
garis_(sg4(5.485,11.885),z_,.10); [garis_([ft(u,-11.885),ft(u,11.885)],z_,.08,False) for u in (-4.115,4.115)]; [garis_([ft(-4.115,v),ft(4.115,v)],z_,.08,False) for v in (-6.4,6.4)]; garis_([ft(0,-6.4),ft(0,6.4)],z_,.08,False)
p,q=ft(-6.4,0),ft(6.4,0); B.quad('jaringh',(*p,zt+.05),(*q,zt+.05),(*q,zt+.95),(*p,zt+.95)); cap(B,'gputih',(*p,zt+.98),(*q,zt+.98),.045,.045,6); [B.cyl('pagarh',*r,.06,.06,zt,zt+1.08,8) for r in (p,q)]
pagar_(sg4(9.3,18.3),zt,4.,sp=3.)
for u,v in ((-9.3,-9),(-9.3,9),(9.3,-9),(9.3,9)):
    x,y=ft(u,v); B.cyl('rangkab',x,y,.09,.06,zt,zt+9,8); a,b=ft(u*.86,v); cap(B,'rangkab',(x,y,zt+9),(a,b,zt+9),.05,.05,6); B.obox('gputih',a,b,.9,.5,zt+8.9,zt+9.1,ta)
x,y=ft(7.2,0); B.obox('gputih',x,y,.7,.7,zt+1.7,zt+1.8,ta); [B.cyl('gputih',x+a,y+b,.04,.03,zt,zt+1.7,6) for a in (-.4,.4) for b in (-.4,.4)]
# jalan beton lingkungan stadion
JL=[([(111,-621),(54,-624),(51,-668),(44,-700),(37,-725),(53,-775),(69,-826)],6),([(37,-725),(-19,-729),(-88,-756),(-118,-720)],5)]
for P,w in JL: lajur(P,w,'betonp',-.18)
JK.extend(JL); B.build('lapangan'); print('lapangan jadi',flush=True)
def jlap(x,y):      # bebas pohon di lapangan
    return ~(dalam(x,y,LAP)|(np.hypot(x-tx,y-ty)<22)|((x>46)&(x<100)&(y>-738)&(y<-636)))
