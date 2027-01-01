# Bangunan di kiri-kanan jalan dari SPBU sampai sebelum stadion, dijiplak satu per satu dari satelit (letak, ukuran, arah, bahan & warna atap).
# Muka yang ada fotonya: Toko Agus Plafon (2023), pasar mingguan (2019), Kyraa Shop (2018). Muka lain tidak ada fotonya: bentuk umum setempat, nama toko dari Google Maps.
B=Batch(); GS_=np.random.default_rng(77)
MT.update(sg_abu=mat('sg_abu',(.50,.52,.53),.42,metal=.3),sg_marun=mat('sg_marun',(.20,.085,.085),.5),sg_merah=mat('sg_merah',(.42,.085,.075),.45),sg_bata=mat('sg_bata',(.50,.25,.19),.55),sg_biru=mat('sg_biru',(.23,.27,.36),.45),sg_krem=mat('sg_krem',(.60,.54,.44),.5),tokop=mat('tokop',(1,1,1),.5,tex=GP+'toko'),gerbangm=mat('gerbangm',(.48,.05,.04),.45),batua=halus_mat('batua',(.55,.42,.30),(.38,.28,.20),5.,.8,.4,20),lumut=mat('lumut',(.30,.06,.05),.5),besih=mat('besih',(.02,.02,.022),.4),beton2=halus_mat('beton2',(.46,.44,.40),(.38,.36,.33),.3,.85,.25,60,.25))
MB_,MM_,ML_,MT_,BB_,KR_='sg_abu','sg_marun','sg_merah','sg_bata','sg_biru','sg_krem'; NP=15; RK=[]
CW=[(.80,.74,.60),(.62,.72,.66),(.82,.82,.80),(.72,.56,.42),(.58,.67,.74),(.82,.74,.50),(.70,.74,.62)]
def tk_(cx,cy,a,z=None):
    z=float(tinggi(cx,cy)[0]) if z is None else z; a=math.radians(a); c_0,s_0=math.cos(a),math.sin(a); f_=lambda u,v,q:(cx+u*c_0-v*s_0,cy+u*s_0+v*c_0,z+q)
    def k_(m,u0,u1,v0,v1,z0,z1,cl=(1,1,1)): B.add(m,[f_(*p) for p in ((u0,v0,z0),(u1,v0,z0),(u1,v1,z0),(u0,v1,z0),(u0,v0,z1),(u1,v0,z1),(u1,v1,z1),(u0,v1,z1))],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(3,2,1,0)],None,cl)
    return f_,k_,z
def seng_(f_,m,u0,u1,v0,v1,z0,z1,arah='v'):      # bidang seng bergelombang; turun dari u0/z0 ke u1/z1 (arah='v': gelombang berjajar sepanjang v)
    n=max(4,int(abs(v1-v0)/.13)); V=[]
    for i in range(n+1): v=v0+(v1-v0)*i/n; g=.028*(i%2); V+=[(f_(u0,v,z0+g) if arah=='v' else f_(v,u0,z0+g)),(f_(u1,v,z1+g) if arah=='v' else f_(v,u1,z1+g))]
    B.add(m,V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)]+[(2*i+2,2*i+3,2*i+1,2*i) for i in range(n)])
def pelana(f_,m,w,d,z0,h,ov=.55,pj=None):      # atap pelana; bubungan sepanjang sisi panjang
    if (w>=d) if pj is None else pj=='v':
        for s_1 in (-1,1): seng_(f_,m,0,s_1*(d/2+ov),-w/2-ov,w/2+ov,z0+h+.06,z0+.06-2*h*ov/d)
        cap(B,m,f_(0,-w/2-ov,z0+h+.08),f_(0,w/2+ov,z0+h+.08),.10,.10,6); return 'v'
    for s_1 in (-1,1): seng_(f_,m,0,s_1*(w/2+ov),-d/2-ov,d/2+ov,z0+h+.06,z0+.06-2*h*ov/w,'u')
    cap(B,m,f_(-d/2-ov,0,z0+h+.08),f_(d/2+ov,0,z0+h+.08),.10,.10,6); return 'u'
def dinding(f_,k_,w,d,h,hr,pj,col,turun=-3.):
    k_('wall',-d/2,d/2,-w/2,w/2,turun,h,col); W_9=[(f_(0,s_1*w/2,h+hr-.1),f_(-d/2,s_1*w/2,h-.02),f_(d/2,s_1*w/2,h-.02)) for s_1 in (-1,1)] if pj=='v' else [(f_(s_1*d/2,0,h+hr-.1),f_(s_1*d/2,-w/2,h-.02),f_(s_1*d/2,w/2,h-.02)) for s_1 in (-1,1)]
    for t_ in W_9: B.add('wall',list(t_),[(0,1,2),(2,1,0)],None,col)
def jend(k_,sisi,g,t,l=1.1,z0=1.,z1=2.35):      # jendela kaca berkusen putih; sisi 'u+','u-','v+','v-', g = letak dinding, t = posisi tengah
    s_1=1 if sisi[1]=='+' else -1; b=lambda m,e0,e1,t0,t1,q0,q1: k_(m,*(sorted((g+s_1*e0,g+s_1*e1))+[t0,t1] if sisi[0]=='u' else [t0,t1]+sorted((g+s_1*e0,g+s_1*e1))),q0,q1)
    b('lisputih',0,.05,t-l/2-.08,t+l/2+.08,z0-.08,z1+.08); b('winglass',.05,.07,t-l/2,t+l/2,z0,z1); b('lisputih',.07,.09,t-.03,t+.03,z0,z1); b('lisputih',0,.16,t-l/2-.14,t+l/2+.14,z0-.16,z0-.08)
def rumah(cx,cy,w,d,a,m,col=None,h=3.1,hr=None,teras=True):
    f_,k_,z=tk_(cx,cy,a); KEP.append((cx,cy,max(w,d)*.62+1.5)); RK.append((cx,cy,w,d,a)); col=col or CW[GS_.integers(7)]; hr=hr or min(w,d)*.20; dinding(f_,k_,w,d,h,hr,pelana(f_,m,w,d,h,hr),col)
    k_('wall',-d/2-.02,d/2+.02,-w/2-.02,w/2+.02,-3,.35,tuple(c*.45 for c in col)); pt=w*(-.18 if GS_.random()<.5 else .18); k_('kayutua',d/2,d/2+.05,pt-.48,pt+.48,.1,2.15); k_('lisputih',d/2,d/2+.04,pt-.56,pt+.56,.1,2.23)
    for t_ in ([-w*.3,w*.3] if w>6 else [-np.sign(pt)*w*.24]): abs(t_-pt)>1.2 and jend(k_,'u+',d/2,t_)
    for s_1,n_ in ((-1,'v-'),(1,'v+')):
        for u in np.arange(-d/2+1.6,d/2-1,3.1): jend(k_,n_,s_1*w/2,u,1.)
    for t_ in np.arange(-w/2+1.5,w/2-1,3.3): jend(k_,'u-',-d/2,t_,.9)
    if teras: k_('beton2',d/2,d/2+2,-w/2+.3,w/2-.3,-2,.12); seng_(f_,m,d/2-.05,d/2+2.2,-w/2+.1,w/2-.1,h-.25,h-.7); [k_('lisputih',d/2+1.85,d/2+1.97,v-.06,v+.06,0,h-.68) for v in np.linspace(-w/2+.5,w/2-.5,max(2,round(w/3.5)+1))]
    return f_,k_
def papan_t(f_,u,v0,v1,z0,z1,r): B.add('tokop',[f_(u,v0,z0),f_(u,v1,z0),f_(u,v1,z1),f_(u,v0,z1)],[(0,1,2,3)],[[(0,1-(r+1)/NP),(1,1-(r+1)/NP),(1,1-r/NP),(0,1-r/NP)]])
BG=[(.72,.10,.08),(.86,.70,.18),(.16,.34,.60),(.80,.80,.76),(.20,.42,.22),(.60,.36,.16),(.86,.48,.14),(.48,.24,.42),(.30,.24,.18),(.66,.78,.82)]
def rak(k_,u,v0,v1,z):      # barang berjajar per jenis: beberapa bungkus sama, lalu ganti
    v=v0
    while v<v1-.2:
        b,t,c_9=GS_.uniform(.07,.15),GS_.uniform(.13,.36),BG[GS_.integers(len(BG))]
        for _ in range(GS_.integers(2,7)):
            if v+b>v1: break
            e=GS_.uniform(0,.05); k_('wall',u+.10+e,u+.28+e,v,v+b*.9,z,z+t,c_9); k_('wall',u+.28+e,u+.284+e,v+b*.1,v+b*.8,z+t*.35,z+t*.7,(.85,.84,.78)); v+=b
        v+=.03
def kedai(cx,cy,w,d,a,m,col=None,papan5=(),n=None,h=3.3,gaya=None,hr=None,pj='v'):      # deretan toko menghadap jalan
    f_,k_,z=tk_(cx,cy,a); KEP.append((cx,cy,max(w,d)*.62+1.5)); RK.append((cx,cy,w,d,a)); col=col or CW[GS_.integers(7)]; hr=hr or min(w,d)*.17; dinding(f_,k_,w,d,h,hr,pelana(f_,m,w,d,h,hr,.35,pj),col); n=n or max(1,round(w/4.3)); q=w/n; k_('beton2',d/2,d/2+2.3,-w/2,w/2,-2,.08)
    for i in range(n):
        v0=-w/2+i*q; g_=gaya or ('lipat','rolling','buka','buka')[GS_.integers(4)]; k_('wall',d/2,d/2+.14,v0-.12,v0+.12,0,h-.3,(.84,.83,.80)); k_('hitamk',d/2,d/2+.02,v0+.3,v0+q-.3,.08,2.6)
        if g_=='lipat': [k_('gerbangm',d/2+.03,d/2+.08,v,v+.035,.1,2.6) for v in np.arange(v0+.32,v0+q-.32,.13)]; [k_('gerbangm',d/2+.08,d/2+.10,v0+.3,v0+q-.3,z_9,z_9+.05) for z_9 in (.15,1.3,2.5)]
        elif g_=='kantor': k_('winglass',d/2+.03,d/2+.06,v0+.4,v0+q-.4,.15,2.5); [k_('lisputih',d/2+.02,d/2+.10,v-.04,v+.04,.08,2.6) for v in np.linspace(v0+.36,v0+q-.36,4)]; [k_('lisputih',d/2+.02,d/2+.10,v0+.34,v0+q-.34,z_9,z_9+.08) for z_9 in (.08,2.1,2.52)]; k_('hitamk',d/2+.10,d/2+.13,v0+q*.5,v0+q*.5+.03,.9,1.4)
        elif g_=='rolling': [k_('rolling',d/2+.02,d/2+.06+.02*(j%2),v0+.3,v0+q-.3,.08+j*.18,.08+j*.18+.17) for j in range(14)]
        else:      # buka: rak isi barang & etalase kaca
            for j in range(4): k_('kayutua',d/2+.02,d/2+.35,v0+.4,v0+q-.4,.5+j*.5,.53+j*.5); rak(k_,d/2,v0+.45,v0+q-.5,.53+j*.5)
            k_('gputih',d/2+.95,d/2+1.45,v0+.6,v0+q-1.5,.08,.35); k_('winglass',d/2+.97,d/2+1.43,v0+.62,v0+q-1.52,.35,1.0); k_('gputih',d/2+.95,d/2+1.45,v0+.6,v0+q-1.5,1.0,1.04)
        if i<len(papan5) and papan5[i] is not None: papan_t(f_,d/2+2.34,v0+.35,v0+q-.35,2.78,2.78+(q-.7)*.125,papan5[i]); k_('rangkab',d/2+2.28,d/2+2.33,v0+.33,v0+q-.33,2.76,2.80+(q-.7)*.125)
        else: k_('gputih',d/2+.02,d/2+.05,v0+.4,v0+q-.4,2.68,3.05)
    seng_(f_,MB_ if GS_.random()<.5 else m,d/2-.05,d/2+2.35,-w/2-.15,w/2+.15,h-.3,2.72); [cap(B,'kayutua',f_(d/2+2.2,v,0),f_(d/2+2.2,v,2.72),.05,.05,6) for v in np.linspace(-w/2+.1,w/2-.1,n+1)]
    for s_1,n_ in ((-1,'v-'),(1,'v+')): d>6 and [jend(k_,n_,s_1*w/2,u,1.) for u in np.arange(-d/2+1.6,d/2-1.2,3.4)]
    return f_,k_
def los(cx,cy,w,d,a,m,z=None,isi=True):      # los pasar terbuka bertiang kayu, lantai beton, baju & barang (foto 2019)
    f_,k_,z=tk_(cx,cy,a,z); KEP.append((cx,cy,max(w,d)*.55)); RK.append((cx,cy,w,d,a)); k_('beton2',-d/2,d/2,-w/2,w/2,-3.5,.28); pelana(f_,m,w,d,3.5,min(w,d)*.16,.6)
    U_,V_=np.linspace(-d/2+.3,d/2-.3,max(2,round(d/4)+1)),np.linspace(-w/2+.3,w/2-.3,max(2,round(w/3.6)+1)); [cap(B,'kayutua',f_(u,v,.2),f_(u,v,3.55+min(w,d)*.16*(1-abs(v if d>w else u)/(min(w,d)/2))*.9),.075,.075,6) for u in U_ for v in V_]; [cap(B,'kayutua',f_(U_[0],v,3.45),f_(U_[-1],v,3.45),.05,.05,6) for v in V_]; [cap(B,'kayutua',f_(u,V_[0],3.45),f_(u,V_[-1],3.45),.05,.05,6) for u in U_]
    if not isi: return f_,k_
    for v in V_[:-1]:
        for u in U_[:-1]:
            du,dv=U_[1]-U_[0],V_[1]-V_[0]; k_('kayutua',u+.5,u+du-.6,v+.5,v+1.6,1.0,1.05); [k_('kayutua',u+e,u+e+.07,v+.55,v+.62,.28,1.0) for e in (.55,du-.75)]
            [k_(WR[GS_.integers(len(WR))],u+.55+.3*i,u+.55+.3*i+.25,v+.55+.36*j,v+.55+.36*j+.3,1.05,1.05+GS_.uniform(.08,.3)) for i in range(int((du-1.2)/.3)) for j in range(3)]
            if GS_.random()<.6: [k_(WR[GS_.integers(len(WR))],u+.6+.34*i,u+.6+.34*i+.28,v+1.72,v+1.76,1.75,2.55) for i in range(int((du-1.2)/.34))]; cap(B,'rangkab',f_(u+.5,v+1.74,2.58),f_(u+du-.5,v+1.74,2.58),.02,.02,5)
    return f_,k_
# ---------- sisi barat (kanan jalan) sebelum gapura ----------
kedai(-38,66,9,9,12,MM_,papan5=(None,6)); kedai(-38,56,7,11,14,MM_,papan5=(6,)); rumah(-50,54.5,8,11,14,MB_,teras=False); rumah(-60,53,12,9,14,MM_); rumah(-72,53,7,8,14,MB_)
kedai(-35.5,46.5,8.5,9,16,MB_,(.82,.74,.50)); kedai(-32.5,35,9.5,10,18,MM_,(.80,.74,.60)); rumah(-35.5,26.5,6.5,7,18,MB_,teras=False); rumah(-43.5,27,6,7,18,MM_); rumah(-44,36,8,8,18,KR_); rumah(-47.5,45,8,13,18,MT_); rumah(-52,33.5,5,5,18,MT_,teras=False)
rumah(-60,31,9,10,20,MB_,teras=False); rumah(-69,36,8,5,24,MB_,teras=False); rumah(-63,14,7.5,14,-38,MM_); rumah(-77,-9,8,10,-40,MT_)
kedai(-41,77,8,10,11,MB_,papan5=(None,5)); kedai(-43,88,9,9,10,MM_,papan5=(5,)); rumah(-58,83,8,10,12,MT_); rumah(-69,88,12,10,12,MM_); rumah(-55,65,6,20,12,KR_,teras=False); rumah(-55,75,6,13,12,MM_,teras=False); kedai(-48,99,9,13,9,MM_); rumah(-55,108,6,17,6,MB_,teras=False); kedai(-52,118,9,11,7,MM_); rumah(-55,128,6,15,6,MB_)
rumah(-11.5,112,8,10,190,MB_); rumah(0,115,9,12,190,MM_); rumah(-14.5,121,5,7,190,ML_,teras=False)      # seberang timur, utara SPBU
# ---------- sudut Jl. Pelopor (kiri jalan, persis sebelum gapura): toko beratap merah panjang ----------
kedai(27.5,8.2,21,10,197,ML_,(.84,.80,.68),(None,None,7),4,3.6); rumah(39,4.5,8,8,197,KR_,teras=False); rumah(41.5,18,11,13,197,MT_,(.80,.74,.60)); rumah(51,12,7,8,197,MM_,teras=False)
U9,V9=np.linspace(-4.5,6,8),np.linspace(-9,9,12); c_9,s_9=math.cos(math.radians(197)),math.sin(math.radians(197)); X9=[(14.2+u*c_9-v*s_9,5.5+u*s_9+v*c_9) for u in U9 for v in V9]      # pelataran mengikuti tanah
B.add('beton2',[(x,y,float(tinggi(x,y)[0])+.05) for x,y in X9],[(i*12+j,i*12+12+j,i*12+13+j,i*12+j+1) for i in range(7) for j in range(11)])
# ---------- deretan kios tepi jalan setelah gapura (barat) ----------
kedai(-9.6,-22,16,6.5,17,ML_,papan5=(14,None,None,None)); kedai(-4.3,-39.5,17.5,7,17,MB_,(.60,.62,.60),(None,None,None,0),4,gaya='lipat'); kedai(1.1,-57.5,16.5,6.5,16,MM_,papan5=(1,None,None,None)); kedai(5,-70.5,8.5,6.5,16,MB_)
for k in range(4): kedai(*((-20.3+5.1*k,-22.1-16.2*k,16.1) if k<3 else (-5.8,-68.3,11)),9,17,MB_,(.66,.66,.62),h=3.7)      # bangunan kios panjang beratap seng abu di belakangnya
rumah(-27,-25,15,5,17,BB_,teras=False); rumah(-22.5,-50,11,8,197,ML_); rumah(-15.3,-68.5,13,5.5,197,MM_,teras=False); rumah(-33,-66.5,8,11,197,MM_); rumah(-41,-32,9,13,190,ML_); rumah(-39,-14,12,5,20,MB_,teras=False); rumah(-54,-20,7,10,-40,ML_)
# pasar mingguan hari Sabtu Desa Janju: tiga los & pelataran
zp_=float(tinggi(8,-92)[0]); los(-10,-82,6.5,29,11,MB_,zp_); los(-12,-91.8,10.5,24,10,MM_,zp_); los(-7.5,-104.2,9.5,22,10,MM_,zp_); los(8.5,-107.6,3.6,9,11,MB_,zp_,False); f_,k_=kedai(0,-115.2,8.5,28,11,ML_,(.70,.62,.48),pj='u'); rumah(-24,-117,8,8,20,BB_)
B.add('beton2',[(*p,zp_+.06) for p in ((1,-88),(7.5,-83.5),(12.5,-84.5),(17.5,-105),(5,-106),(4,-99))],[tuple(range(6))[::-1]]); F9,K9,z=tk_(13.8,-86.5,14,zp_); [cap(B,'rangkab',F9(0,v,0),F9(0,v,3.9),.07,.07,8) for v in (-2.6,2.6)]; papan_t(F9,.06,-2.9,2.9,3.1,3.85,9); K9('rangkab',-.03,.05,-2.95,2.95,3.05,3.9)
# ---------- rumah & warung sampai terminal ----------
rumah(-3.5,-128,8,16,15,MM_,teras=False); rumah(8.5,-126.3,8,8,15,MM_); kedai(19,-124.5,6,6,15,MB_,papan5=(2,)); kedai(16.8,-134,9,13,15,MM_,papan5=(None,2)); rumah(13.5,-142.1,4.6,9,15,MB_,teras=False); kedai(24.5,-142.4,7.5,7,15,ML_); rumah(16,-150,7,16,15,MM_,teras=False); kedai(27.5,-149.3,5,5,15,MB_); rumah(15.5,-157,5.5,10.5,15,MB_,teras=False); kedai(27,-156.5,7,8.5,15,MM_)
rumah(18,-163.3,5.5,12,13,MM_,teras=False); kedai(31.5,-166,11.5,7,13,MM_,(.82,.74,.50),(3,4,None)); rumah(25,-168.5,6,5.5,13,MB_,teras=False)
for k,(x,y) in enumerate(((-2.5,-173),(4.3,-171.6),(10,-171),(15.8,-170.2))): rumah(x,y,5,9,-82,MB_ if k else KR_,h=2.9)      # empat petak menghadap halaman
# ---------- timur: gedung atap merah (notaris), toko elektronik ----------
kedai(71.5,-179.3,12,20.5,191,ML_,(.84,.60,.20),(11,None,None),3,4.,'kantor',hr=2.2); kedai(71,-189.4,4.6,15,190,MB_,(.82,.82,.80),(8,),1,3.6)
rumah(84,-264.5,7,7,187,ML_); kedai(45.5,-256.2,4,9,7,MM_,papan5=(12,)); rumah(25.5,-265.5,15,5.5,187,ML_,teras=False)
# ---------- deret Kyraa Shop (barat, sebelum jalan masuk stadion) ----------
kedai(49.5,-364,8.5,17,6,MB_,pj='u'); rumah(51,-371.8,5,14,6,MT_,teras=False); kedai(53.5,-379.5,9,17,6,MM_,pj='u'); rumah(52,-392,9.5,11,6,MM_,teras=False); kedai(61.6,-392,6,4,6,MB_,n=1); rumah(29,-405,10,20,6,MT_); rumah(55,-414.3,8,10.5,8,MM_); rumah(64,-423,6,8,6,MM_)
rumah(50,-443,13,11,8,MM_); rumah(61.5,-443.5,8.5,8,8,MT_,(.84,.80,.68)); rumah(35.5,-446.5,12,11,8,MB_,teras=False); rumah(23.5,-451,9.5,9,8,KR_)
# rumah dua lantai Kyraa: krem, lis merah tua, balkon besi, pagar hitam berhias emas di atas batu (foto 2018)
f_,k_,z=tk_(61,-402.3,6,float(tinggi(66,-402)[0])); KEP.append((62,-402,11)); cr,mr=(.84,.78,.62),(.42,.07,.07)
k_('wall',-5,4,-4.6,4.6,-2,7.2,cr); [k_('lumut',3.85,4.12,v-.14,v+.14,0,7.2) for v in (-4.6,-1.5,1.5,4.6)]; [k_('lumut',-5.12,-4.85,v-.14,v+.14,0,7.2) for v in (-4.6,4.6)]; [jend(k_,q,g,u,1.,z_,z_+1.35) for q,g in (('v-',-4.6),('v+',4.6)) for u in (-2.6,1.2) for z_ in (1.,4.4)]; k_('lisputih',-5.3,5.3,-4.9,4.9,7.2,7.5); k_('lumut',-5.35,5.35,-4.95,4.95,7.5,7.85); k_('lisputih',-5.45,5.45,-5.05,5.05,7.85,8.0); k_('beton2',4,5.3,-4.8,4.8,3.3,3.55); k_('lumut',5.3,5.36,-4.85,4.85,3.2,3.6)
for v in (-3.05,0,3.05): k_('kayutua',4,4.05,v-.45,v+.45,3.6,5.8); jend(k_,'u+',4,v+.95,.7,4.4,5.8); k_('kayutua',4,4.05,v-.45,v+.45,.1,2.3); jend(k_,'u+',4,v+.95,.7,1.,2.3)
[k_('besih',5.18,5.22,v,v+.03,3.55,4.5) for v in np.arange(-4.7,4.7,.16)]; k_('besih',5.15,5.25,-4.75,4.75,4.5,4.56)
seng_(f_,'sg_marun',4.1,9.2,.2,4.7,3.3,2.8); [cap(B,'besih',f_(9,v,0),f_(9,v,2.85),.05,.05,6) for v in (.4,4.5)]
k_('batua',10.2,10.5,-5.6,0,-1,.95); k_('lumut',10.15,10.55,-5.6,0,.95,1.05); [k_('lumut',10.05,10.65,v-.2,v+.2,-1,2.5) for v in (-5.6,0,5.2)]; [k_('lisputih',10.,10.7,v-.28,v+.28,2.5,2.62) for v in (-5.6,0,5.2)]
[k_('besih',10.33,10.37,v,v+.03,1.05 if v<0 else .12,2.2) for v in np.arange(-5.4,5.0,.15) if abs(v)>.2]; [k_('besih',10.3,10.4,a_,b_,q,q+.05) for a_,b_ in ((-5.4,-.2),(.2,5.)) for q in (1.1,2.1)]; [B.cyl('emas',*f_(10.42,v,1.3)[:2],.16,.10,f_(0,0,1.25)[2],f_(0,0,1.7)[2],8) for v in (1.2,2.6,4.)]; papan_t(f_,5.42,-4.2,-.6,2.55,3.0,13)
q_=f_(7,2.5,0); put_car(q_[0],q_[1],math.radians(6),q_[2]+.1,'sigra',(.03,.03,.035))
# ---------- timur sebelum bengkel ----------
rumah(86,-376,7.5,8,188,ML_); rumah(96,-381,11,7.5,188,MM_); rumah(115,-434,11,23.5,188,MT_,(.80,.74,.60),4.,2.6); rumah(118,-473,12,27,188,MM_); rumah(123,-495,8.5,27,188,MM_); rumah(123,-514,17,21,188,ML_); rumah(133,-528,7.5,7,188,ML_)
f_,k_=rumah(152,-493,40,17,188,MB_,(.74,.75,.74),6.,3.,False); rumah(138,-473,10,7,188,MB_,teras=False)
B.build('sekitar'); print('sekitar jadi',flush=True)
def jsek(x,y):      # rumput & semak tidak boleh tumbuh di lantai bangunan / pelataran
    ok=~((kotak(x,y,0,18,-106,-83)<0)|(kotak(x,y,8,20,-4,16)<0))
    for cx,cy,w,d,a in RK: c_9,s_9=math.cos(math.radians(a)),math.sin(math.radians(a)); u,v=(x-cx)*c_9+(y-cy)*s_9,-(x-cx)*s_9+(y-cy)*c_9; ok&=~((u>-d/2-.4)&(u<d/2+2.8)&(np.abs(v)<w/2+.4))
    for P,w in CAB:
        m_9=ok&(y>-60)&(y<140)
        if m_9.any(): i_9=np.where(m_9)[0]; ok[i_9]=np.min(np.hypot(x[i_9][:,None]-P[:,0],y[i_9][:,None]-P[:,1]),1)>w+.9
    return ok
