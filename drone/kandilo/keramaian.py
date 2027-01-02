# Keramaian kota: pejalan kaki beranimasi (pose langkah dibekukan jadi model ringan), arus mobil & motor lewat bundaran (jalur kiri, tugu di kanan), parkiran penuh, orang mengobrol; semua mobil Daihatsu
rk_=random.Random(2031); NL,NB_=20,20; KRA=[]; KRB=[]
# ---------- pose beku: 20 tahap langkah & 20 tahap mengobrol tiap tokoh
def _pose():      # dibekukan di adegan kecil terpisah supaya kota tidak dihitung ulang tiap pose
    simp=ORANGG[:]; P_={}; PK=('tamu1','tamu2','tamu3','jual1','jual2','ngopi1','ngopi3'); sB=bpy.data.scenes.new('beku'); cB=sB.collection; vl=sB.view_layers[0]
    def D():
        with bpy.context.temp_override(scene=sB,view_layer=vl): d=bpy.context.evaluated_depsgraph_get(); d.update(); return d
    for n in PK:
        src=ORG[n]; r0=next(r for r,*_ in simp if r.name.split('.')[0]=='r_'+n and 'mesh' in r); rg=r0.copy(); rg.name='r_'+n; [rg.__delitem__(k) for k in ('ah','tampil') if k in rg]; cB.objects.link(rg); o=bpy.data.objects[r0['mesh']].copy(); o.data=src.data.copy(); cB.objects.link(o); rg['mesh']=o.name
        if o.data.shape_keys: o.shape_key_clear()
        o.modifiers.clear(); m=o.modifiers.new('d','DECIMATE'); m.ratio=min(1.,9000/max(1,len(o.data.polygons))); dg=D(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg),preserve_all_data_layers=True,depsgraph=dg)
        o.modifiers.clear(); o.data=me; a=o.modifiers.new('a','ARMATURE'); a.object=rg; o.parent=rg; o.hide_render=o.hide_viewport=False
        for j,N in (('jalan',NL),('bicara',NB_)):
            P_[n,j]=[]
            for k in range(N):
                t=(4+k/N)*1.06 if j=='jalan' else 3.0+k*.11
                rg['ah']=math.pi/2; ORANGG[:]=[(rg,j,1.3,(0,0,0,0),[(0,0,0),(100,115,0)] if j=='jalan' else None)]; orang_bergerak(t); dg=D(); q=bpy.data.meshes.new_from_object(o.evaluated_get(dg),depsgraph=dg); q.name=f'beku_{n}_{j}_{k}'; P_[n,j].append(q)
        bpy.data.objects.remove(o); bpy.data.objects.remove(rg)
    bpy.data.scenes.remove(sB); ORANGG[:]=simp; return P_,PK
POSE,PK_=_pose(); _BA={}
def baju_acak(m):      # warna baju & jilbab diacak per orang di dalam bahan (model tetap dipakai bersama: hemat memori)
    if not m or not('kain' in m.name or 'hijab' in m.name): return m
    if m.name not in _BA:
        q=m.copy(); q.name=m.name+'_acak'; t_=q.node_tree; N_=t_.nodes.new; oi=N_('ShaderNodeObjectInfo'); wn=N_('ShaderNodeTexWhiteNoise'); wn.noise_dimensions='1D'; sp=N_('ShaderNodeSeparateColor'); t_.links.new(oi.outputs['Random'],wn.inputs['W']); t_.links.new(wn.outputs['Color'],sp.inputs[0]); R3=[]
        for i,(lo,hi) in enumerate(((0,1),(.25,1.05),(.55,1.35))): mr=N_('ShaderNodeMapRange'); mr.inputs['To Min'].default_value=lo; mr.inputs['To Max'].default_value=hi; t_.links.new(sp.outputs[i],mr.inputs['Value']); R3.append(mr.outputs[0])
        for n in [n for n in t_.nodes if n.type=='TEX_IMAGE' and n.image and 'anyam' not in n.image.name]:
            L=[l.to_socket for l in n.outputs[0].links]
            if L: hs=N_('ShaderNodeHueSaturation'); [t_.links.new(r,hs.inputs[k]) for r,k in zip(R3,('Hue','Saturation','Value'))]; t_.links.new(n.outputs[0],hs.inputs['Color']); [t_.links.new(hs.outputs[0],d) for d in L]
        _BA[m.name]=q
    return _BA[m.name]
for v in POSE.values():
    for me in v:
        for i,m in enumerate(me.materials): me.materials[i]=baju_acak(m)
print('pose beku',sum(len(v) for v in POSE.values()),round(sum(len(m.polygons) for v in POSE.values() for m in v)/1e6,1),'jt muka',round(time.time()-t0_,1),flush=True)
def _wujud(n,j): o=bpy.data.objects.new('kr_'+n,POSE[n,j][0]); COL.objects.link(o); s=rk_.uniform(.95,1.04); o.scale=(s,s,s); return o
def arus_orang(P,z,jr,lb=.55,ber=.35,vv=(.95,1.3)):      # jr = jarak rata-rata antar orang (m), dua arah, sebagian berdua
    P=np.array([p[:2] for p in P],float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; q=rk_.uniform(0,jr)
    while q<s[-1]:
        ar=rk_.choice((-1,1)); v=rk_.uniform(*vv)*ar; lt=-ar*rk_.uniform(.05,lb); n=rk_.choice(PK_); f=rk_.random(); KRA.append((_wujud(n,'jalan'),n,P,s,q,v,lt,z,f))
        if rk_.random()<ber: m=rk_.choice(PK_); KRA.append((_wujud(m,'jalan'),m,P,s,q+rk_.uniform(-.25,.25),v,lt-ar*.62,z,(f+.45)%1))
        q+=rk_.uniform(.5,1.5)*jr
def ngobrol(x,y,z,a,k=2):      # 2-3 orang berhadapan
    r=.42 if k==2 else .55
    for i in range(k): e=a+i*2*math.pi/k; n=rk_.choice(PK_); o=_wujud(n,'bicara'); o.location=(x+r*math.cos(e),y+r*math.sin(e),z); o.rotation_euler=(0,0,e-math.pi/2+rk_.uniform(-.25,.25)); KRB.append((o,n,rk_.uniform(0,40)))
g_=lambda d:geser(RS,d if geser(RS,1)[40][1]<RS[40][1] else -d); i_=lambda a,c:[i for i in range(len(RS)) if a<RS[i][0]<c]
LRh=tata.halus(tata.LR,4); Jt=lambda v,a,c:[J(u,v)[:2] for u in np.arange(a,c,3.)]
SRG=[s for s in ST]; arus_orang([p+n*1.15 for p,n,L,_ in SRG],.16,5.5,.5); arus_orang([p+n*(L-2.9) for p,n,L,_ in SRG if L>7],.17,6.5,.5); arus_orang([p+n*5.9 for p,n,L,_ in SRG if L>9 and p[0]>-500],.16,7.,.7)
[arus_orang(g_(-10.75)[i_(a,c)],.17,9.,.6) for a,c in ((-582,-506),(-493,-400))]
[arus_orang(geser(LRh,d)[4:-4],.12,7.,.6) for d in (-9.3,9.3)]
LU_=tata.halus(tata.TAMAN[:7],1.5); arus_orang(LU_+(LU_-np.array((-366,-46)))/np.linalg.norm(LU_-np.array((-366,-46)),axis=1)[:,None]*1.7,.17,7.,.5)
arus_orang([(-322,-20.6),(-296,-21.3),(-271,-20.9)],.17,7.,.4); arus_orang([(-266,-20.6),(-207,-22.8)],.14,6.,.5); arus_orang([(-322.2,-21),(-321.8,-66)],.17,8.,.4); arus_orang([(-356,-18.),(-325,-17.4)],.17,5.,.4)
arus_orang([(-163,YU+4.45),(-80,YU+4.45)],.17,6.,.45); arus_orang([(-163,YS-4.4),(-86,YS-4.4)],.17,6.5,.45); arus_orang([(-177.4,29),(-177.4,-5.5)],.14,6.,.4); arus_orang([(-84.1,-97),(-84.1,-41)],.17,8.,.3); arus_orang([(-171,-56),(-164.3,-92)],.17,8.,.4)
arus_orang([(-612,-280.6),(-629,-291.7),(-646.5,-302.8)],.17,4.,.3); arus_orang([(-661,-280.6),(-632,-264.6)],.17,6.,.3)
for v in (-4.35,4.35): arus_orang([J(u,v)[:2] for u in np.arange(70,330,4.)],0,24.,.12,0) if 0 else None
for P0,t,n,a in DRT[:3]+DRT[6:9]: pass
for (A_,B_,D,_),(P0,t,n,a) in zip(tata.DERET,DRT):      # depan deretan toko: pembeli lalu-lalang & mengobrol
    L=math.dist(A_,B_); arus_orang([P0+t*1+n*2.5,P0+t*(L-1)+n*2.5],.12,7.5,.35)
    for q in np.arange(5,L-3,rk_.uniform(11,15)): ngobrol(*(P0+t*(q+rk_.uniform(-2,2))+n*rk_.uniform(1.4,1.8)),.13,rk_.uniform(0,6),rk_.choice((2,2,3)))
for A_,B_ in (((18,103),(17,42)),((6,30),(30,62)),((29,82),(8,20)),((5,70),(31,40)),((12,8),(27,90))): arus_orang([Q(*A_),Q(*B_)],ZL,8.,.8)
for u,v in ((9,44),(26,50),(20,24),(12,78),(27,72),(18,60),(22,88),(9,14)): ngobrol(*Q(u,v),ZL,rk_.uniform(0,6),rk_.choice((2,3)))
for x,y in ((-310,-24.2),(-289,-23.6),(-281,-38),(-299,-46),(-143.5,-7.2),(-147.5,-13.6),(-119,-7.2),(-108,-12.5),(-94.5,-10.7),(-100,-15),(-171,-37.6),(-148,-35.2),(-128,-36),(-113,-37.2),(-92,-35.6),(-170,-15.4),(-177.2,8.5),(-195,-64),(-188,-80),(-608,-233),(-598,-214),(-560,-266),(-573,-274),(-551,-262)): ngobrol(x,y,.10,rk_.uniform(0,6),rk_.choice((2,2,3)))
for k in range(26): s=SRG[rk_.randrange(len(SRG))]; d=rk_.choice((3.9,4.6,s[2]-2.1)); d<s[2]-1.6 and ngobrol(*(s[0]+s[1]*d),.16,rk_.uniform(0,6),rk_.choice((2,2,3)))
for x,y in ((-36,-52),(-22,-40),(-8,-36),(2,-58),(-44,-80),(14,-46),(-30,-88),(-50,-40)): ngobrol(x,y,.10,rk_.uniform(0,6),rk_.choice((2,3)))
arus_orang([(-61,-39.6),(-28,-39.2),(-16,-30),(-4,-21)],.10,5.,.9); arus_orang([(-49,-92),(-36,-66),(-31,-45),(-8,-24)],.10,7.,.9); arus_orang([(-64,-28.8),(-25,-28.6),(9,-28.4)],.10,6.,.6)
# ramai di tengah siring, alun-alun MTQ, dan trotoar Plaza
for h in (.34,.47,.60,.72): arus_orang([p+n*L*h for p,n,L,_ in SRG if L>9],.17,7.,.9,.5)
for k in range(44): s=SRG[rk_.randrange(len(SRG))]; d=s[2]*rk_.uniform(.25,.8); s[2]>9 and ngobrol(*(s[0]+s[1]*d+np.array((rk_.uniform(-4,4),rk_.uniform(-1,1)))),.17,rk_.uniform(0,6),rk_.choice((2,3,3)))
for k in range(16): a_,c_=(rk_.uniform(4,32),rk_.uniform(8,100)),(rk_.uniform(4,32),rk_.uniform(8,100)); math.dist(a_,c_)>25 and arus_orang([Q(*a_),Q(*c_)],ZL,9.,.8,.5)
for k in range(26): ngobrol(*Q(rk_.uniform(5,31),rk_.uniform(8,98)),ZL,rk_.uniform(0,6),rk_.choice((2,3,3)))
arus_orang([(-320,-6.6),(-285,-8.),(-245,-9.6),(-209,-11.)],.17,4.5,.5,.5); arus_orang([(-163,YU+4.1),(-80,YU+4.1)],.17,6.,.4); arus_orang([(-163,YS-4.1),(-86,YS-4.1)],.17,6.,.4); arus_orang([(-318,-27),(-275,-30),(-272,-56)],.06,7.,.9)
# ---------- arus kendaraan: satu lintasan per lajur; kendaraan yang akan berdekatan dibuang lewat hitungan
_r=lambda P:np.array(tata.halus(P,4),float); AB=geser(LRh,1); _s=1 if AB[len(AB)//2][0]>LRh[len(LRh)//2][0] else -1; LRt,LRb=geser(LRh,_s*4.3),geser(LRh,-_s*4.3)      # lajur timur (ke siring) & barat (ke bundaran)
arah=lambda P,y0,y1:[tuple(p) for p in (P if (P[-1][1]-P[0][1])*(y1-y0)>0 else P[::-1])]
_J0=JL[0][0][:,:2]; _J0=_J0[(_J0[:,0]>-246)&(_J0[:,0]<640)]; _n0=np.gradient(_J0,axis=0); _n0/=np.linalg.norm(_n0,axis=1)[:,None]; _l0=np.array([lebar_(JL[0][0],p,2.35) for p in _J0])[:,None]; TMR=[tuple(p) for p in _J0+np.column_stack([-_n0[:,1],_n0[:,0]])*_l0]; BRT=[tuple(p) for p in (_J0-np.column_stack([-_n0[:,1],_n0[:,0]])*_l0)[::-1]]      # lajur kiri tiap arah
RSs=g_(5.)[i_(-640,-262)]; RSs=RSs[np.argsort(-RSs[:,0])]; D1=BRT+[tuple(p) for p in RSs[::3]]      # menuju barat di sisi sungai
RSn=g_(-5.)[i_(-640,-250)]; RSn=RSn[np.argsort(RSn[:,0])]      # lajur utara, menuju timur (+x)
bw=arah(LRb,-170,-22); tm=arah(LRt,-22,-170); GPT=[(-356,-10.4),(-335,-10.5),(-300,-10.97),(-276,-12.29),(-253,-13.49),(-229,-14.74),(-205,-15.97),(-182,-18.3),(-165,-19.9),(-150,-20.4),(-90,-20.4),(-81,-22.5),(-76.8,-29),(-75.5,-40),(-76.5,-60),(-77,-86)]; GPB=[(-80.5,-86),(-80.3,-60),(-80.5,-44),(-83,-34),(-91,-29.3),(-165,-29.3),(-178,-24.5),(-200,-19.2),(-253,-17.4),(-300,-16.1),(-335,-16.3),(-356,-16.2)]
A1=[tuple(p) for p in RSn[RSn[:,0]<-392][::3]]+bw[3:-9:3]+[(-407,-36),(-413.2,-22),(-412.3,-9),(-404,-2.6),(-393,-4.2),(-378,-8.2)]+GPT
B1=GPB+[(-374,-16.2),(-387,-22.),(-394,-31)]+tm[9:-4:3]+[tuple(p) for p in RSn[(RSn[:,0]>-356)&(RSn[:,0]<-262)][::3]]+TMR
k1=arah(tata.halus(tata.JKN,6),168,2); k2=arah(tata.halus(tata.JKR,6),0,195); C1=[tuple(np.array(p)+(3.6,-1.0)) for p in k1[:-2]]+[(-385.4,-3),(-385.6,-9),(-387.6,-18),(-394,-25),(-405,-25.2),(-412,-17),(-414.5,-5)]+[tuple(np.array(p)+(-2.4,-1.)) for p in k2[3:]]
C2=[tuple(np.array(p)+(2.4,1.)) for p in k2[::-1][:-3]]+[(-409.5,2.5),(-403,-1.6),(-393,-2.6),(-387,-8),(-386.4,-18),(-390,-27),(-394.8,-35),(-396.7,-43),(-396.,-47.2),(-395.5,-51.4),(-394.9,-55.7),(-394.1,-60),(-393.1,-64),(-391.9,-68)]+tm[14:-4:3]+[tuple(p) for p in RSn[(RSn[:,0]>-356)&(RSn[:,0]<-262)][::3]]+TMR
# depan Plaza sampai gapura SATU ARAH (permintaan pengguna): hanya lajur kiri menuju masjid, B1 tidak dipakai
LN=[]
b=Batch(); datar(b,'aspalk',[(-390,-34.5),(-388,-29),(-385.8,-24),(-384,-21.5),(-366,-6.5),(-345,-9.5),(-345,-17.4),(-358,-18.3),(-366,-18.2),(-374,-21.8),(-382,-28.5),(-387,-35)],.068); datar(b,'aspalk',[(-439,-35),(-400,-59),(-400,-70),(-405.5,-70),(-409,-60),(-418,-53),(-439,-42)],.068); datar(b,'pavingb',[(-439,-42),(-418,-53),(-409,-60),(-405.5,-70),(-408.5,-71),(-412,-62.5),(-420,-56),(-439,-46)],.10); b.build('tepi_simpang')      # sisa tanah di tepi bundaran: aspal & trotoar paving
for P,v,a,c in ((A1,6.4,7.,11.5),(C1,6.4,5.9,9),(C2,6.4,5.9,9),(D1,6.4,7,15)): JL.append((_r(P),7)); LN.append((len(JL)-1,v,a,c))
def _ada(o):
    try: return bool(o.name)
    except ReferenceError: return False
CARLIST[:]=[c for c in CARLIST if _ada(c[0])]; _bo=[x[0] for x in (*JP,*JMR) if _ada(x[0])]; _bn={o.name for o in _bo}; CARLIST[:]=[c for c in CARLIST if c[0].name not in _bn]; bpy.data.batch_remove([c for o in COL.objects if o.parent and o.parent.name in _bn for c in (o,)]+_bo); JP[:]=[]; JMR[:]=[]      # arus lama di sisi kanan jalan dibuang, diganti lajur kiri
if JD[0]*JN[1]-JD[1]*JN[0]>0 and not any(l*v>0 for _,u,v,l,m in JBT): JBT[:]=[(o,u,v,-l,m) for o,u,v,l,m in JBT]; print('jembatan: dipindah ke lajur kiri')
nJ=nM=0
def isi(k,v,lat,lo,hi,mob,T=67.):      # isi satu lajur penuh selama T detik (bukan hanya di awal)
    L=np.linalg.norm(np.diff(JL[k][0][:,:2],axis=0),axis=1).sum(); a,c=(4-v*T,L) if v>0 else (4,L-v*T); D_=JP if mob else JMR; ada=sorted(x[3] for x in D_ if x[1] is JL[k][0] and x[4]==v) if mob else sorted(x[3] for x in D_ if x[1] is JL[k][0] and x[4]==v); q=a+rk_.uniform(0,hi)
    while q<c:
        if not ada or q<ada[0]-lo or q>ada[-1]+lo: D_.append((None,JL[k][0],np.r_[0,np.cumsum(np.linalg.norm(np.diff(JL[k][0],axis=0),axis=1))],q,v,lat if mob else lat+rk_.uniform(-.2,.2)))
        q+=rk_.uniform(lo,hi)
def _motor1():
    n=next(_nm); e=bpy.data.objects.new('motor_jalan',None); COL.objects.link(e); L_=naik(*_jm[n*3%7],('naik1','naik2')[(n*5//3)%2],0,0,0,0); [setattr(w_,'parent',e) for w_ in L_]; ganti_baju(L_[-1],n%6); return e
_nm=iter(range(10**6))
[isi(1,v,l,18,48,True) for v,l in ((6.,-2.1),(-6.,2.1))]; [isi(1,v,l,20,50,False) for v,l in ((7.,-3.7),(-7.,3.7))]
for k,v,a,c in LN: isi(k,v,0,a,c,True); isi(k,v+.7,{LN[0][0]:-1.1,LN[2][0]:-.15}.get(k,-1.9),8,18,False); isi(k,v+.4,.15 if k==LN[2][0] else 1.7,*((6,13) if k==LN[0][0] else (9,19)),False)
_w=np.arange(0,67.01,.4)
def _jejak(Pj,s,s0,v,lat,tanda):
    q=s0+v*_w; d=[np.array([np.interp(q+e,s,Pj[:,i]) for i in (0,1)]).T for e in (-1.,1.)]; t=d[1]-d[0]; t/=np.linalg.norm(t,axis=1)[:,None]+1e-9; m=(d[0]+d[1])/2; lb=np.array([lebar_(Pj,p,lat) for p in m]) if Pj is JL[0][0] else lat; c=m-np.column_stack([-t[:,1],t[:,0]])*(lb[:,None] if np.ndim(lb) else lb); c[(q<4)|(q>s[-1]-4)]=1e6+rk_.random()*1e6; return c
TRK=[(_jejak(Pj,s,s0,v,lat,1),1,('m',i)) for i,(o,Pj,s,s0,v,lat) in enumerate(JP)]+[(_jejak(Pj,s,s0,v,lat,1),0,('s',i)) for i,(o,Pj,s,s0,v,lat) in enumerate(JMR)]
T_=np.array([a for a,_,_ in TRK]); MB=np.array([m for _,m,_ in TRK]); baru=np.array([(k[0]=='m' and k[1]>=nJ) or (k[0]=='s' and k[1]>=nM) for _,_,k in TRK]); hdp=~baru; C_=np.r_[np.where(baru&(MB==1))[0],np.where(baru&(MB==0))[0]]; _n=int((baru&(MB==1)).sum()); _p=np.random.default_rng(8); C_=np.r_[_p.permutation(C_[:_n]),_p.permutation(C_[_n:])]
C_=np.array(sorted(C_,key=lambda i:(not MB[i],0 if (JP if MB[i] else JMR)[TRK[i][2][1]][1] is JL[LN[0][0]][0] and rk_.random()<.9 else 1)))      # lajur depan Plaza - masjid didahulukan supaya padat
_nj={x[0].name for x in JBT}; _ps=[c for c in CARLIST if c[0].name not in _nj and c[0].location[2]>-10 and c[0].parent is None]
for o_,*_ in CARLIST:      # mobil parkir di tepi jalan satu arah ikut menghadap arah arus (timur)
    if o_.parent is None and -352<o_.location[0]<-79 and -40<o_.location[1]<-6 and abs(math.sin(o_.rotation_euler[2]))<.45 and math.cos(o_.rotation_euler[2])<0 and o_.name not in _nj: o_.rotation_euler[2]+=math.pi
_hl=set()
for k_,v_,a_,c_ in LN:      # mobil parkir yang menutup lajur disingkirkan
    P_=np.array(tata.halus(JL[k_][0][:,:2],1.),float); h_=np.gradient(P_,axis=0); h_/=np.linalg.norm(h_,axis=1)[:,None]+1e-9
    for c in _ps:
        D_=np.array(c[0].location[:2])-P_; al=abs((D_*h_).sum(1)); la=abs(D_[:,0]*h_[:,1]-D_[:,1]*h_[:,0])
        if ((al<4.3)&(la<1.9)).any(): _hl.add(c[0].name); print('penghalang lajur',k_,[round(q,1) for q in c[0].location[:2]])
_pk=np.array([c[0].location[:2] for c in _ps if c[0].name not in _hl]); _hb=[c[0] for c in _ps if c[0].name in _hl]; CARLIST[:]=[c for c in CARLIST if c[0] not in _hb]; _hb and bpy.data.batch_remove([q for o in _hb for q in (*o.children,o)]); _hd=np.gradient(T_,axis=1); _hd/=np.linalg.norm(_hd,axis=2)[...,None]+1e-9
for i in C_:      # diterima satu per satu: hanya bila tidak pernah berdekatan dengan kendaraan yang sudah diterima
    w=np.where(hdp)[0]; d=np.abs(T_[w]-T_[i][None]).max(2).min(1); w=w[d<6.]; h=_hd[i]; D_=T_[w]-T_[i][None]; al=abs(D_[...,0]*h[:,0]+D_[...,1]*h[:,1]); la=abs(D_[...,0]*h[:,1]-D_[...,1]*h[:,0]); m=MB[w]==1; A=np.where(m,5.7 if MB[i] else 3.4,3.4 if MB[i] else 2.3)[:,None]; B=np.where(m,2.2 if MB[i] else 1.45,1.45 if MB[i] else .9)[:,None]; C=np.where(m,2.95 if MB[i] else 0,0)[:,None]
    D2_=D_; D_=_pk[None]-T_[i][:,None]; ap=abs(D_[...,0]*h[:,None,0]+D_[...,1]*h[:,None,1]); lp=abs(D_[...,0]*h[:,None,1]-D_[...,1]*h[:,None,0]); jr=np.hypot(D2_[...,0],D2_[...,1]); hdp[i]=not (((al<A)&(la<B)&(jr<9))|(jr<C)).any() and not ((T_[i][:,:1]<1e5)&(ap<4.3)&(lp<(1.85 if MB[i] else 1.35))).any()
print('isi lajur',{k_:(sum(1 for i in range(len(TRK)) if MB[i] and hdp[i] and JP[TRK[i][2][1]][1] is JL[k_][0]),sum(1 for i in range(len(TRK)) if MB[i] and JP[TRK[i][2][1]][1] is JL[k_][0])) for k_,*_ in LN})
mt={TRK[i][2] for i in np.where(~hdp)[0]}
for c,L_ in (('m',JP),('s',JMR)): L_[:]=[x for i,x in enumerate(L_) if (c,i) not in mt]
JP[:]=[(put_car(0,0,0,.1),*x[1:]) for x in JP]; JMR[:]=[(_motor1(),*x[1:]) for x in JMR]
# ---------- parkiran penuh
n0=len(CARLIST)
for k,x in enumerate(np.arange(-312,-274,2.75)):
    for y in (-37.4,-46.2,-55.8): rk_.random()<.72 and put_car(x+rk_.uniform(-.1,.1),y,rk_.choice((1,-1))*math.pi/2+rk_.uniform(-.03,.03),.05)
for x in (-299.3,-305.6): put_car(x,-26.6,0,.05)
for x,y,a in ((-144.6,-10.4,1.57),(-141.5,-10,1.57),(-106.9,-14,1.57),(-102.4,-12.9,1.57),(-205,-83.5,.1),(-205,-68,.1),(-190.5,-71,.1),(-190.5,-77.5,.1),(-190.5,-84,.1),(-196.2,-89,.1),(-202,-96,1.7),(-208,-94,1.7)): put_car(x,y,a,.09)
for x in np.arange(-312,-280,5.6): rk_.random()<.8 and put_car(x,-7.7,math.pi if rk_.random()<.2 else 0,.06) if 0 else None
def motor_jajar(x0,y0,x1,y1,a,z=.1,p=.85):
    L=math.hypot(x1-x0,y1-y0)
    for q in np.arange(0,L,.92): j=rk_.choice(JM); rk_.random()<p and motor(j[0],x0+(x1-x0)*q/L,y0+(y1-y0)*q/L,z,a+rk_.uniform(-.13,.13),j[1])
for A in ((-313,-23.6,-302,-23.9,1.57,.06),(-275,-44.,-275,-58,0,.06),(-314,-36,-314,-52,math.pi,.06),(-149.6,-7,-149.6,-13,0,.1),(-112,-16.2,-106.5,-16.2,1.57,.12),(-88,-15.6,-79.8,-15.6,1.57,.1),(-162,-35.2,-155,-35.2,-1.57,.17),(-134,-35.6,-127,-35.6,-1.57,.17),(-118,-35.6,-108,-35.6,-1.57,.17),(-182.6,-37.5,-184.6,-55,0,.07),(-169.6,-58,-164.8,-84,math.pi,.1),(-210,-62,-199,-60.4,1.57,.06)): motor_jajar(*A)
for a_,c_ in ((-470,-432),(-556,-535),(-392,-380)):
    for s in [s for s in ST if a_<s[0][0]<c_][::1]: rk_.random()<.55 and motor(*(lambda j:(j[0],*(s[0]-s[1]*1.25+np.array((rk_.uniform(-.3,.3),0))),.055,math.atan2(s[1][1],s[1][0])+rk_.uniform(-.2,.2),j[1]))(rk_.choice(JM)))
_d=[(round(float(d_.min()),1),[int(v) for v in _pk[d_.argmin()%len(_pk)]]) for i in np.where(hdp&(MB==1))[0] for d_ in [np.linalg.norm(T_[i][:,None]-_pk[None],axis=2)]]; print('mobil jalan vs parkir <2 m:',len({tuple(p) for d,p in _d if d<2}),sorted({(tuple(p),d) for d,p in _d if d<2},key=lambda q:q[1])[:12])
print('KERAMAIAN orang berjalan',len(KRA),'mengobrol',len(KRB),'mobil jalan',len(JP),'motor jalan',len(JMR),'mobil parkir baru',len(CARLIST)-n0,'dibuang krn bertabrakan',len(mt),round(time.time()-t0_,1),flush=True)
_GERAKN_=('perahu','speed','percik','buih','bola','jejak','burung','g_','r_','kr_','air','sungai'); exec(compile(_asli(HK+'/padat_k.py').read(),'padat_k','exec')); padatkan_k()
_hk2=hidup; _ANAK={}; _bp=collections.defaultdict(list) if 'collections' in globals() else __import__('collections').defaultdict(list)
for o in COL.objects:
    if o.parent: _bp[o.parent.name].append(o)
_RD={c[0].name:c[1] for c in CARLIST}
def _tampak(o,h): _ANAK[o.name]=bool(h)      # dicatat dulu, diterapkan sekaligus oleh _terapkan()
_IX={}
def _terapkan():      # satu perubahan massal per frame: mengubah hide_render satu-satu membuat Blender menyusun ulang koleksi tiap kali
    ob=bpy.data.objects; n=len(ob)
    if _IX.get('n')!=n: _IX.clear(); _IX.update(n=n,ix={o.name:k for k,o in enumerate(ob)},L=list(ob))      # ob[angka] menelusuri daftar dari awal: lambat sekali untuk puluhan ribu objek
    ix=_IX['ix']; a=np.empty(n,bool); ob.foreach_get('hide_render',a); c=a.copy()
    for nm,h in _ANAK.items():
        a[ix[nm]]=h
        for w_ in _bp.get(nm,()): a[ix[w_.name]]=h
    if (a!=c).any(): ob.foreach_set('hide_render',a); L_=_IX['L']; [L_[k].update_tag() for k in np.where(a!=c)[0]]; o=L_[np.where(a!=c)[0][0]]; o.hide_render=o.hide_render; bpy.context.view_layer.update()
    _ANAK.clear()
def _gerak(L,z,mob):
    for o,Pj,s,s0,v,lat in L:
        q=s0+v*t_g[0]; u_=not 4<q<s[-1]-4
        if u_: _tampak(o,True); continue
        e=1.5 if mob else 1.; p,p2=[np.array((np.interp(q+k,s,Pj[:,0]),np.interp(q+k,s,Pj[:,1]))) for k in (-e,e)]; d=p2-p; d/=np.linalg.norm(d)+1e-9; c=(p+p2)/2-np.array((-d[1],d[0]))*lebar_(Pj,p,lat); 
        if _luar((c[0],c[1],1.),3.): _tampak(o,True); continue
        _tampak(o,False); o.location=(c[0],c[1],z); o.rotation_euler=(0,0,math.atan2(d[1],d[0])+(math.pi if v<0 else 0))
        if mob:
            for w_ in _RD[o.name]: w_.rotation_euler[1]=abs(v)*t_g[0]/.30
t_g=[0.]
_KC=[None]; _DIAM=None; _C_=__import__('ctypes').CDLL('libc.so.6'); _GERAKN=('perahu','speed','percik','buih','bola','jejak','burung','g_','r_','kr_','motor_','air','sungai')
def _luar(c,r,dk=70.):      # bola (c,r) di luar kerucut pandang kamera dan lebih jauh dari dk (bayangannya pun tidak terlihat)
    if _KC[0] is None: return False
    p,f,ca,sa=_KC[0]; d=(c[0]-p[0],c[1]-p[1],c[2]-p[2]); L2=d[0]*d[0]+d[1]*d[1]+d[2]*d[2]; k=dk+r
    if L2<k*k: return False
    a=d[0]*f[0]+d[1]*f[1]+d[2]*f[2]; return a*sa-math.sqrt(max(0,L2-a*a))*ca<-r
ada_sungai={o.name for o in sc.objects}
def pangkas(p,tg,lens):      # dipanggil sebelum hidup(t): benda di luar pandangan tidak dimuat ke memori render
    global _DIAM
    f=np.array(tg,float)-np.array(p,float); f/=np.linalg.norm(f); h=math.atan(18/lens*math.hypot(1,.67))+math.radians(3); _KC[0]=(tuple(p),tuple(f),math.cos(h),math.sin(h))
    if _DIAM is None:
        bpy.context.view_layer.update(); jl={x[0].name for x in (*JP,*JMR,*JBT)}; _DIAM=list(_SEBAR); ada_={o.name for o in sc.objects}
        for o in bpy.data.objects:
            if o.name in ada_ and not o.name.startswith('sebar_') and o.parent is None and not o.hide_render and o.name not in jl and not o.name.startswith(_GERAKN) and o.type=='MESH': B_=np.array([o.matrix_world@Vector(q) for q in o.bound_box]); a,c=B_.min(0),B_.max(0); _DIAM.append((o,tuple((a+c)/2),float(np.linalg.norm(c-a))/2+(1 if o.name.startswith('mob_') else 0)))
        print('benda diam',len(_DIAM),flush=True)
    n=0
    for o,c,r in _DIAM: u=_luar(c,r); n+=u; _tampak(o,u)
    for q_ in ('air_halus','buih_perahu','percik'): q_ in ada_sungai and _tampak(bpy.data.objects[q_],-330<p[0]<-150)      # sungai halus tidak terlihat dari jalan Plaza
    for rg,*_ in ORANGG:
        if 'tampil' not in rg and 'mesh' in rg: _ANAK[rg['mesh']]=rg.location[2]<-20 or _luar(rg.location,2.)
    print('dipangkas',n,'dari',len(_DIAM),flush=True)
def mobil_jalan(t): t_g[0]=t; _gerak(JP,.07,True)
def jembatan_jalan(t):
    for o,u,v,lt,mb in JBT:
        q=u+v*t; u_=not -1<q<JL_+1 or _luar(J(q,lt,1.),3.); _tampak(o,u_)
        if u_: continue
        q2=np.array(J(q+1.2,lt))-np.array(J(q-1.2,lt)); kem=math.atan2(q2[2],2.4); o.location=J(q,lt,.012); o.rotation_euler=(0,-kem if v>0 else kem,JSd+(math.pi if v<0 else 0))
        if mb:
            for w_ in _RD[o.name]: w_.rotation_euler[1]=abs(v)*t/.30
def hidup(t):
    _t0=time.time(); a_,c_=JMR[:],JBT[:]; JMR[:]=[]; JBT[:]=[]
    try: _hk2(t)
    finally: JMR[:]=a_; JBT[:]=c_
    t_g[0]=t; _gerak(JMR,.06,False); jembatan_jalan(t)
    for o,n,P,s,q0,v,lt,z,f in KRA:
        L=s[-1]; q=(q0+v*t)%L; i=min(len(s)-2,max(0,int(np.searchsorted(s,q))-1)); d=P[i+1]-P[i]; d=d/(np.linalg.norm(d)+1e-9); u=(q-s[i])/(s[i+1]-s[i]+1e-9); p=P[i]+(P[i+1]-P[i])*u; c=p+np.array((-d[1],d[0]))*lt; u_=min(q,L-q)<.3 or _luar((c[0],c[1],1.),1.5); _tampak(o,u_)
        if u_: continue
        o.location=(c[0],c[1],z); o.rotation_euler=(0,0,math.atan2(d[1],d[0])+math.pi/2+(math.pi if v<0 else 0)); o.data=POSE[n,'jalan'][int(((abs(v)*t/1.22+f)%1)*NL)%NL]
    for o,n,f in KRB:
        u_=_luar(o.location,1.5); _tampak(o,u_)
        if u_: continue
        k=int((t*9+f))%(2*NB_-2); o.data=POSE[n,'bicara'][k if k<NB_ else 2*NB_-2-k]
    _t1=time.time(); _terapkan(); [im.buffers_free() for im in bpy.data.images if im.source=='FILE' and im.has_data and not im.is_dirty and not im.packed_file]; _C_.malloc_trim(0)      # gambar sudah disalin Cycles; kembalikan memori bebas ke sistem
    print('gerak',round(_t1-_t0,1),'terapkan',round(time.time()-_t1,1),'memori MB',int(open('/proc/self/statm').read().split()[1])//256,flush=True)
# ---------- hemat memori: BVH ringkas, tekstur dibatasi, benda jauh di belakang kamera tidak ikut dimuat
try: sc.cycles.debug_use_compact_bvh=True
except Exception as e: print('bvh',e)
if os.environ.get('CEK'):
    _c=__import__('collections').Counter(); _m={}
    for o in bpy.data.objects:
        if o.type=='MESH' and not o.hide_render: _m[o.data.name]=len(o.data.loops); _c[o.data.name]+=1
    _g=__import__('collections').Counter()
    for n,k in _m.items(): _g[n.split('.')[0].split('_')[0][:14]]+=k
    print('MUKA jt',round(sum(_m.values())/1e6,1),'mesh',len(_m),[(n,round(k/1e6,2)) for n,k in _g.most_common(25)]); _t=sorted(((im.size[0]*im.size[1]*(4 if not im.is_float else 16)/1e6,im.name,tuple(im.size)) for im in bpy.data.images if im.users and im.size[0]),reverse=True); print('GAMBAR MB',round(sum(t[0] for t in _t)),len(_t),_t[:14],flush=True)
# CEK=1: hitung jarak kamera ke benda terdekat sepanjang jalur, tanpa render (hanya benda yang kotaknya dalam 2,5 m dari kamera)
if os.environ.get('CEK'):
    from jalur import kamera,LAMA; from mathutils import Vector as V_; bpy.context.view_layer.update(); dg_=bpy.context.evaluated_depsgraph_get(); OB=[]; KT=[]
    for i_ in dg_.object_instances:
        o=i_.object
        if o.type!='MESH' or o.hide_render: continue
        M_=i_.matrix_world.copy(); c=np.array([M_@V_(v) for v in o.bound_box]); KT.append((c.min(0),c.max(0))); OB.append((o.original,M_))
    KT=np.array(KT); nb=0
    for t_ in np.arange(0,LAMA+.01,.25):
        p=V_(kamera(t_)[0]); pn=np.array(p); hit=[]
        for k in np.where(((KT[:,0]-2.5<pn)&(KT[:,1]+2.5>pn)).all(1))[0]:
            o,M_=OB[k]; e=o.evaluated_get(dg_)
            if not len(e.data.polygons): continue
            ok,l,n_,_=e.closest_point_on_mesh(M_.inverted()@p)
            if ok:
                w_=M_@l; r=(w_-p).length
                if r<2.5: hit.append((r,o.name))
        if hit: nb+=1; r=min(hit); print('DEKAT',round(float(t_),2),[round(c,1) for c in p],'%.1f m'%r[0],r[1],flush=True)
    print('CEK selesai, titik dekat:',nb,'dari',len(OB),'benda',flush=True)
