# pohon bercabang sungguhan: dahan bertingkat, daun kecil bergerombol di ujung ranting, celah langit; tiap jenis beda bentuk
def pohon(seed,H,cab,nl,ll,lw,rg,droop,naik,cols,lebar=1.,batang=.17):
    g=np.random.default_rng(seed); b=Batch(); tips=[]
    def dahan(p,d,L,R0,k):
        q=p; m_=3 if k<len(cab) else 2
        for j in range(m_):
            d=d+g.normal(0,.10,3); d/=np.linalg.norm(d); n=q+d*L/m_; cap(b,'bark',tuple(q),tuple(n),R0*(1-.12*j),R0*(1-.12*(j+1)),9 if R0>.06 else 5); q=n
            if k>=2 and j<m_-1: tips.append((q+g.normal(0,.12,3),d))
        if k==len(cab): tips.append((q,d)); return
        n_=cab[k]; a0=g.random()*6.28
        for i in range(n_):
            a=a0+i*6.283/n_+g.normal(0,.3); s_=g.uniform(.65,1.15)*lebar; e=np.array([math.cos(a)*s_,math.sin(a)*s_,naik*g.uniform(.5,1.3)])+d*.45; e/=np.linalg.norm(e); dahan(q,e,L*g.uniform(.60,.92)*(.95 if k else 1.),R0*g.uniform(.52,.66),k+1)
    dahan(np.zeros(3),np.array([g.normal(0,.05),g.normal(0,.05),1.]),H*.30,batang,0)
    P=np.array([t[0] for t in tips]); c0=P.mean(0); mx=np.linalg.norm((P-c0),axis=1).max()
    for p,d in tips:
        warna=np.array(cols[g.integers(len(cols))])*g.uniform(.75,1.2); n=int(nl*g.uniform(.55,1.25)); r_=rg*g.uniform(.75,1.2)
        O=g.normal(size=(n,3)); O/=np.linalg.norm(O,axis=1)[:,None]; O*=(g.random(n)**.45)[:,None]*r_*np.array([1,1,.72]); V=[];F=[]
        for o in O:
            c=p+o; t_=np.array([o[0],o[1],.25*o[2]])/r_+g.normal(0,.55,3); t_[2]-=droop; t_/=np.linalg.norm(t_)+1e-6; s_=np.cross(t_,[g.normal(0,.3),g.normal(0,.3),1.]); s_/=np.linalg.norm(s_)+1e-6; u=np.cross(s_,t_); l=ll*g.uniform(.65,1.25); w=lw*g.uniform(.8,1.2)
            dl=.50+.50*min(1,np.linalg.norm(c-c0)/mx)**1.3; dl*=.80+.20*min(1,max(0,(o[2]/r_+1)/1.6)); kol=tuple(warna*dl*g.uniform(.95,1.42))
            b.add('leaf',[tuple(c),tuple(c+t_*l*.45-s_*w+u*w*.35),tuple(c+t_*l-np.array([0,0,l*droop*.25])),tuple(c+t_*l*.45+s_*w+u*w*.35)],[(0,1,2),(0,2,3)],None,kol)
    return b.build(f'pohon{seed}',False)
def pisang(seed):
    g=np.random.default_rng(seed); b=Batch()
    for s_ in range(3):
        x,y=g.normal(0,.35,2); h=g.uniform(1.9,2.9); cap(b,'bark',(x,y,0),(x,y,h),.13,.08,10)
        for i in range(8):
            a=i*.785+g.normal(0,.2); e=g.uniform(.5,1.25); L=g.uniform(1.6,2.3); q=np.array([x,y,h]); k=np.array(((.16,.36,.04),(.22,.44,.05),(.11,.30,.03))[g.integers(3)])*g.uniform(.8,1.15); pr=None
            for j in range(11):
                w=.30*math.sin(math.pi*min(1,(j+.6)/11))**.6; t=e-j*.17; sd=np.array([-math.sin(a),math.cos(a),0]); l_,r_=q-sd*w-np.array([0,0,w*.35]),q+sd*w-np.array([0,0,w*.35])
                if pr is not None: b.add('leaf',[tuple(pr[0]),tuple(pr[1]),tuple(q),tuple(l_),tuple(pr[2]),tuple(r_)],[(0,1,2,3),(1,4,5,2)],None,tuple(k*(1.12 if j%2 else .92)))
                pr=(l_,q,r_); q=q+np.array([math.cos(a)*math.cos(t),math.sin(a)*math.cos(t),math.sin(t)])*L/11
    return b.build(f'pisang{seed}',False)
MANGGA=pohon(61,7.6,(5,4,3,3),62,.21,.030,.52,.55,.75,[(.045,.15,.018),(.065,.20,.022),(.10,.27,.03),(.17,.33,.05)],1.05,.20)
KETAPANG=pohon(62,8.6,(6,3,3,2),58,.19,.060,.50,.05,.22,[(.10,.30,.03),(.15,.38,.04),(.21,.42,.05)],1.35,.15)
JATI=pohon(63,9.6,(3,3,3,3),66,.16,.035,.58,.30,1.35,[(.16,.33,.04),(.22,.38,.06),(.12,.27,.035)],.75,.14)
NANGKA=pohon(64,6.8,(4,4,3,3),60,.15,.045,.50,.20,.95,[(.030,.13,.020),(.045,.17,.025),(.075,.22,.03)],.90,.16)
PISANG=[pisang(71),pisang(72)]; JENIS=dict(m=MANGGA,k=KETAPANG,j=JATI,n=NANGKA,p=PISANG[0],q=PISANG[1])
# pohon rindang di kiri dealer: tinggi, dahan naik, daun panjang menjuntai; tiga pohon beda bentuk
RINDANG=[pohon(81,8.6,(4,4,3,3),56,.27,.030,.50,1.05,1.30,[(0.096,0.279,0.028),(0.149,0.388,0.035),(0.228,0.480,0.049),(0.350,0.589,0.070)],.72,.19),pohon(82,8.0,(5,3,4,3),54,.24,.034,.54,.85,1.05,[(0.088,0.264,0.028),(0.140,0.357,0.035),(0.210,0.465,0.042)],.85,.17),pohon(85,9.0,(3,4,4,3),52,.29,.028,.48,1.15,1.45,[(0.123,0.341,0.028),(0.193,0.449,0.042),(0.298,0.558,0.063)],.66,.16)]
