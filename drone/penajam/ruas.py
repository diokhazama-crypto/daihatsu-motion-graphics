# Bangunan di antara simpang Silkar dan dealer, urut & bentuk menurut Street View (26 titik foto, sisi kanan dan kiri). Dibersihkan; tanpa nomor telepon.
# Tiap bangunan digambar menghadap -y di sekitar x=0 lalu ditaruh; sisi kiri = diputar 180 derajat.
import glob as _gl
for f_ in _gl.glob(D0+'/tex/smr_*.png'): n_=os.path.basename(f_)[:-4]; MT[n_]=mat(n_,(1,1,1),.42,tex=n_,etex=n_,ealways=.08,coat=.25)
for k_ in range(1,6): MT[f'smk_{k_}']=mat(f'smk_{k_}',(1,1,1),.6,tex=f'smk_{k_}',etex=f'smk_{k_}',ealways=.10)
ISI=dict(acil=5,delux=1,central=5,active=5,motor=4,kenda=4,ban=4,ssfashion=2,faza=2,queen=2,stationery=1,bakso=5,padang=5,kopi=5,vins=3,juara=1,apang=5,bri=3,buah=1,astramotor=5,java=7,imfi=6,serba=4)
def rol(n,c): MT[n]=mat(n,c,.42,metal=.1)
for n_,c_ in (('rkuning',(.86,.58,.05)),('rmarun',(.30,.045,.05)),('rhijau',(.16,.55,.07)),('rhijaut',(.03,.23,.12)),('rputih',(.72,.72,.68)),('rbiru',(.03,.17,.52)),('rcokelat',(.27,.11,.06)),('rmerah',(.50,.05,.035)),('tirai',(.62,.40,.20)),('toska',(.10,.52,.50))): rol(n_,c_)
MT.update(gbiru=genteng_mat('gbiru',(.05,.20,.44),(.13,.36,.66),True), gcok=genteng_mat('gcok',(.17,.085,.06),(.33,.17,.12),True), gmer=genteng_mat('gmer',(.36,.055,.04),(.62,.13,.10),True), ghij=genteng_mat('ghij',(.07,.27,.20),(.14,.42,.32),True), tenda=halus_mat('tenda',(.84,.84,.83),(.80,.80,.79),.5,.7))
for n_ in ('gbiru','gcok','gmer','ghij','gmr2','sengp2','sengbi','sengm'):
    b_=next(n for n in MT[n_].node_tree.nodes if n.type=='BSDF_PRINCIPLED'); b_.inputs['Roughness'].default_value=.66; b_.inputs['Metallic'].default_value=0; b_.inputs['Specular IOR Level'].default_value=.22
MT.update(betabu=halus_mat('betabu',(.40,.40,.39),(.33,.33,.325),1.2,.7,.25,60), betkrem=halus_mat('betkrem',(.56,.51,.43),(.49,.45,.38),1.0,.7,.25,60), krkl=halus_mat('krkl',(.46,.43,.38),(.30,.28,.25),38,.9,.9,46), galon=mat('galon',(.10,.36,.72),.12,spec=.9,coat=1), melon=mat('melon',(.12,.46,.10),.35,coat=.5), karung=halus_mat('karung',(.80,.78,.70),(.70,.68,.60),8,.8,.4,40))
def pavw(n,c):      # paving blok: pola bata dari posisi dunia
    s=M(n); b=s.n("ShaderNodeBsdfPrincipled"); g=s.n("ShaderNodeNewGeometry").outputs[0]; k=s.n("ShaderNodeTexBrick"); s.l(g,k.inputs['Vector']); k.inputs['Scale'].default_value=1; k.inputs['Brick Width'].default_value=.42; k.inputs['Row Height'].default_value=.21; k.inputs['Mortar Size'].default_value=.014
    for i_,q in (('Color1',1.),('Color2',.78),('Mortar',.45)): k.inputs[i_].default_value=(*[v*q for v in c],1)
    s.l(k.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.7; p_=s.n("ShaderNodeBump"); p_.inputs['Strength'].default_value=.5; p_.inputs['Distance'].default_value=.01; p_.invert=True; s.l(k.outputs[1],p_.inputs['Height']); s.l(p_.outputs[0],b.inputs['Normal']); MT[n]=s.finish(b.outputs[0])
pavw('pavabu',(.42,.42,.41)); pavw('pavmer',(.46,.20,.14)); pavw('pavkun',(.56,.44,.26))
def kursip(b,x,y,z,m,a=0):      # kursi plastik
    c,s_=math.cos(a),math.sin(a); f=lambda u,v:(x+u*c-v*s_,y+u*s_+v*c); b.obox(m,x,y,.42,.40,z+.42,z+.45,a); q=f(0,.19); b.obox(m,*q,.40,.03,z+.50,z+.84,a); [cap(b,m,(*f(p*.18,r*.17),z),(*f(p*.16,r*.15),z+.43),.018,.02,5) for p in (-1,1) for r in (-1,1)]; [b.obox(m,*f(p*.20,.02),.03,.34,z+.62,z+.65,a) for p in (-1,1)]
def dagangan(b,jenis,a,c,y,z):      # barang di muka toko, tiap jenis berbeda
    w=c-a
    if jenis==1:      # sembako: galon, tabung melon, karung beras, lemari minum, sapu
        for k in range(int(w*.55/.34)): X=a+.25+k*.34; b.cyl('galon',X,y-1.35,.14,.14,z,z+.34,14); b.cyl('galon',X,y-1.35,.14,.05,z+.34,z+.42,14)
        for k in range(3): X=c-1.0-k*.32; b.cyl('melon',X,y-1.5,.12,.14,z,z+.08,12); b.cyl('melon',X,y-1.5,.14,.14,z+.08,z+.27,12); b.cyl('melon',X,y-1.5,.14,.06,z+.27,z+.36,12)
        b.box('merahs',c-.85,c-.15,y-.7,y-.1,z,z+1.85); b.box('kusen',c-.80,c-.20,y-.715,y-.70,z+.25,z+1.55); [b.cyl(rq.choice(('hijaul','oranyetua','merahs','birus')),c-.72+q*.11,y-.74,.035,.03,z+.35+r*.3,z+.56+r*.3,7) for q in range(5) for r in range(4)]
        [b.box('karung',a+.1+(k%2)*.05,a+.75,y-.75,y-.25,z+k*.17,z+.16+k*.17) for k in range(rq.randint(3,5))]
    elif jenis==2:      # baju digantung di rak besi
        for r in range(2):
            Y=y-.6-r*.75; b.box('kusen',a+.3,c-.3,Y-.015,Y+.015,z+1.55,z+1.58); [cap(b,'kusen',(X,Y,z),(X,Y,z+1.56),.018,.018,6) for X in (a+.32,c-.32)]
            for k in range(int((w-.9)/.13)): X=a+.42+k*.13; h=rq.uniform(.62,.95); b.box(rq.choice(('merahs','birus','putihcat','pinks','hijaut','hitamk2','kuning','krems','toska','marun')),X,X+.05,Y-.22,Y+.22,z+1.5-h,z+1.5)
    elif jenis==4:      # bengkel: tumpuk ban, motor dongkrak, rak oli
        for X,n in ((a+.5,rq.randint(3,6)),(a+1.15,rq.randint(2,4))): [(b.cyl('tyre',X,y-1.1,.29,.29,z+k*.14,z+.12+k*.14,20),b.cyl('hitamk2',X,y-1.1,.16,.16,z+k*.14,z+.125+k*.14,14)) for k in range(n)]
        b.box('merahs',c-1.1,c-.4,y-1.3,y-.9,z,z+.75); [b.box('hitamk2',c-1.08,c-.42,y-1.31,y-1.30,z+.1+k*.16,z+.11+k*.16) for k in range(4)]
    elif jenis==5:      # makan: meja, kursi plastik, tudung saji
        m=rq.choice(('merahs','birus','hijaul','putihcat'))
        for X in np.arange(a+.9,c-.5,1.9): b.box('kayus',X-.55,X+.55,y-1.5,y-.9,z+.70,z+.74); [cap(b,'kayus',(X+p*.48,y-1.2+q*.24,z),(X+p*.48,y-1.2+q*.24,z+.70),.022,.022,5) for p in (-1,1) for q in (-1,1)]; kursip(b,X-.25,y-1.85,z,m,math.pi); kursip(b,X+.3,y-.62,z,m,0); b.cyl('merahs',X+.3,y-1.2,.04,.04,z+.74,z+.92,8); b.cyl('kuning',X+.18,y-1.1,.035,.035,z+.74,z+.88,8)
    elif jenis==3: [kursip(b,a+.5+k*.6,y-1.3,z,'birus',rq.uniform(-.2,.2)) for k in range(2)]; b.box('birus',c-.8,c-.25,y-.6,y-.1,z,z+1.5)
W2=Batch(); rq=random.Random(77)
def taruh(xc,sisi,b,yy=0):
    for m,(V,Fc,U,C) in b.d.items():
        d=W2.d.setdefault(m,([],[],[],[])); o=len(d[0]); d[0].extend((xc+x,yy+y,z) if sisi>0 else (xc-x,-yy-y,z) for x,y,z in V); d[1].extend([o+q for q in f] for f in Fc); d[2].extend(U); d[3].extend(C)
def blok(xc,sisi,fn,*a,yy=0,**k): b=Batch(); fn(b,*a,**k); taruh(xc,sisi,b,yy)
BUKA=lambda j: j not in('k','j','p','.')
def isi_pintu(b,a,c,y,z,h,j,isi=1):      # satu lajur muka toko
    if j=='k':      # kaca etalase
        b.box('kusen',a,c,y-.05,y,z,h); n=max(2,round((c-a)/1.1)); w=(c-a-.1)/n; [b.box('kacat',a+.08+k*w,a+k*w+w-.02,y-.075,y-.05,z+.10,h-.55) for k in range(n)]; b.box('kacat',a+.08,c-.08,y-.075,y-.05,h-.45,h-.08); b.quad(f'smk_{isi}',(a+.15,y-.082,z+.2),(c-.15,y-.082,z+.2),(c-.15,y-.082,z+1.9),(a+.15,y-.082,z+1.9),[(.1,0),(.1+(c-a)/5,0),(.1+(c-a)/5,.8),(.1,.8)]); [b.box('kusen',a+.06+k*w,a+.11+k*w,y-.10,y-.05,z,h-.5) for k in range(n+1)]; b.box('kusen',a,c,y-.10,y-.05,z+.95,z+1.0)
    elif j=='o':      # toko terbuka: rak dinding, etalase kaca, lantai
        u=rq.random()*.4; b.quad(f'smk_{isi}',(a-.1,y+2.15,z),(c+.1,y+2.15,z),(c+.1,y+2.15,h+.1),(a-.1,y+2.15,h+.1),[(u,0),(u+(c-a)/6,0),(u+(c-a)/6,1),(u,1)]); b.box('lampus',(a+c)/2-.5,(a+c)/2+.5,y+1.0,y+1.08,h-.06,h-.02); b.box('kayus',a+.1,a+.75,y+.3,y+1.9,z,z+.9) if isi!=3 else b.box('kusen',a+.1,a+.6,y+.3,y+1.9,z,z+.95); m_=rq.choice(('kayus','birus','merahs','abu','hijaut')); xa,xc_=a+(.9 if isi==1 else .2),c-1.1; b.box(m_,xa,xc_,y-.55,y-.05,z,z+.32); b.quad(f'smk_{isi}',(xa,y-.552,z+.36),(xc_,y-.552,z+.36),(xc_,y-.552,z+.94),(xa,y-.552,z+.94),[(u,.42),(u+.3,.42),(u+.3,.80),(u,.80)]); b.box('ruangp',xa,xc_,y-.54,y-.05,z+.32,z+.96); b.box('kusen',xa-.04,xc_+.04,y-.60,y-.02,z+.96,z+1.0); [b.box('kusen',q-.015,q+.015,y-.56,y-.55,z+.32,z+.96) for q in np.linspace(xa,xc_,4)]; dagangan(b,isi,a,c,y,z)
    elif j=='j': jdl(b,a+.35,c-.35,y,z+.9,h-.5,-1,'kusen',max(2,int((c-a)/1.1)))
    elif j=='p': b.box('kusen',(a+c)/2-.56,(a+c)/2+.56,y-.04,y,z,z+2.23); b.box('krems',(a+c)/2-.48,(a+c)/2+.48,y-.05,y-.04,z,z+2.15); b.box('ruang',(a+c)/2-.48,(a+c)/2+.48,y-.055,y-.05,z,z+.5); b.box('kayus',(a+c)/2+.10,(a+c)/2+.34,y-.06,y-.05,z+.5,z+1.3); b.obox('kayus',(a+c)/2-.56,y-.46,.05,.92,z,z+2.15,-.25)
    elif j=='.': pass
    else:      # pintu lipat sudah dibuka: daunnya terlipat di kiri-kanan, toko di dalamnya jalan
        L_=min(.34,(c-a)*.12)
        for s_,q in ((1,a),(-1,c)):
            for k in range(5): x0,x1=q+s_*L_*k/5,q+s_*L_*(k+1)/5; y0,y1=(y-.34,y-.02) if k%2 else (y-.02,y-.34); b.quad(j,*((x0,y0,z),(x1,y1,z),(x1,y1,h-.25),(x0,y0,h-.25))[::s_]); cap(b,'krangkas',(x0,y0,z),(x0,y0,h-.25),.014,.014,5)
        b.box(j,a,c,y-.30,y+.04,h-.27,h); b.box('kusen',a,c,y-.32,y-.30,h-.29,h-.25); a_,c_=a+L_+.05,c-L_-.05
        if isi==6:      # kantor: meja layanan, kursi tamu, lemari arsip, tanaman
            b.quad('ruangp',(a-.1,y+2.15,z),(c+.1,y+2.15,z),(c+.1,y+2.15,h+.1),(a-.1,y+2.15,h+.1)); b.box('lampus',(a+c)/2-.5,(a+c)/2+.5,y+1.0,y+1.08,h-.06,h-.02); b.box('birus',a_+.3,c_-.3,y+2.08,y+2.13,z+1.5,z+2.2); b.box('kayus',a_+.3,c_-.5,y+.75,y+1.25,z,z+.75); b.box('putihcat',a_+.25,c_-.45,y+.70,y+1.3,z+.75,z+.80); b.box('hitamk2',a_+.9,a_+1.35,y+1.0,y+1.04,z+.86,z+1.14); [kursip(b,x,y+.1,z,'birus',math.pi) for x in np.arange(a_+.6,c_-.5,.75)]; b.box('abu',c_-.45,c_-.02,y+1.5,y+2.0,z,z+1.3)
        elif isi==7:      # gorden & karpet: gorden tergantung berlipit, gulungan karpet berdiri
            b.quad('krems',(a-.1,y+2.15,z),(c+.1,y+2.15,z),(c+.1,y+2.15,h+.1),(a-.1,y+2.15,h+.1)); b.box('lampus',(a+c)/2-.5,(a+c)/2+.5,y+1.0,y+1.08,h-.06,h-.02); W=(c_-a_)/5
            for k,m_ in enumerate(rq.sample(('marun','toska','kuning','abubiru','hijaut','krems','pinks'),5)):
                for q in range(9): x=a_+k*W+.05+q*(W-.1)/9; b.quad(m_,(x,y+1.5+.05*(q%2),z+.25),(x+(W-.1)/9,y+1.5+.05*((q+1)%2),z+.25),(x+(W-.1)/9,y+1.5+.05*((q+1)%2),h-.2),(x,y+1.5+.05*(q%2),h-.2))
            b.box('kusen',a_,c_,y+1.45,y+1.48,h-.2,h-.15)
            for k in range(int((c_-a_)/.36)): x=a_+.2+k*.36; g=rq.uniform(1.3,1.9); m_=rq.choice(('marun','kayus','abu','hijaut','birus','krems')); b.cyl(m_,x,y-.28,.13,.13,z,z+g,14); b.cyl('putihcat',x,y-.28,.05,.05,z+g,z+g+.01,8)
        else: isi_pintu(b,a_,c_,y,z,h,'o',isi)
def toko(b,w,y,d,h,c,muka,atap=None,hr=1.9,teras=None,papan_=(),z=.15,lis=None,naik_=0.,pilar=None,teras_tiang='krangkas',seg='putihcat'):
    """w lebar, y muka, d dalam, h tinggi dinding, c warna; muka = daftar lajur; atap = (jenis, material); teras = (material, lebar)"""
    z0=z+naik_; X=w/2; b.box('ubinl',-X-.1,X+.1,y-(teras[1] if teras else 1.0),y+.1,-.1,z0)
    for k in range(int(naik_/.17)): b.box('beton2',-X-.1,X+.1,y-(teras[1] if teras else 1.0)-.32*(k+1),y-(teras[1] if teras else 1.0)-.32*k,-.1,z0-.17*(k+1))
    b.box('wall',-X,X,y+2.2,y+d,-.1,z0+h,c,top='beton'); b.box('wall',-X,X,y,y+2.2,z0+2.75,z0+h,c,top='beton'); b.box('ubinl',-X,X,y,y+2.2,-.1,z0); b.box('kusen',-X-.03,X+.03,y-.04,y+.02,z0+h-.14,z0+h) if lis is None else b.box(lis,-X-.06,X+.06,y-.10,y+.02,z0+h-.35,z0+h+.06)
    L=w/len(muka)
    tk=[ISI[q[0]] for q in papan_ if q[0] in ISI] or ([1,2,5,3,2] if len(muka)==5 else [1,3] if w>10 else [1])
    for k,j in enumerate(muka):
        a_,c_=-X+k*L,-X+(k+1)*L; isi_pintu(b,a_+.14,c_-.14,y,z0,z0+2.75,j,tk[min(len(tk)-1,k*len(tk)//len(muka))]); BUKA(j) or b.box('wall',a_,c_,y,y+2.2,-.1,z0+2.75,c); BUKA(j) and [b.box('wall',q,q+.14,y,y+2.2,-.1,z0+2.75,c) for q in (a_,c_-.14)]
    if pilar: [b.box(pilar,x-.15,x+.15,y-.14,y+.05,z0,z0+h) for x in np.linspace(-X+.15,X-.15,len(muka)+1)]
    for s_ in (-1,1): jdx(b,s_*X,y+d*.45,y+d*.45+1.2,z0+1.0,z0+2.2,s_)
    if atap:
        j,m=atap; zt=z0+h
        if j=='depan': pel(b,m,0,y+d/2,w,d,zt,hr,'y',.7,seg); b.box('krangkas',-.45,.45,y-.04,y-.01,zt+hr*.30,zt+hr*.30+.06); [b.box('krangkas',x-.13,x+.13,y-.03,y-.01,zt+hr*.38,zt+hr*.38+.26) for x in (-.32,0,.32)]
        elif j=='samping': pel(b,m,0,y+d/2,w,d,zt,hr,'x',.7,'putihcat')
        elif j=='limas': lim(b,m,0,y+d/2,w,d,zt,hr)
        elif j=='seng': atapm(m,-X-.3,X+.3,y-.5,zt+.05,y+d+.3,zt+hr,b=b)
    if teras:
        m,o=teras; atapm(m,-X-.15,X+.15,y-o,z0+2.72,y+.05,z0+3.2,b=b); [cap(b,teras_tiang,(x,y-o+.15,0),(x,y-o+.15,z0+2.68),.045,.045,7) for x in np.linspace(-X,X,len(muka)+1)]; b.box(teras_tiang,-X,X,y-o+.11,y-o+.19,z0+2.60,z0+2.69)
    for t_,a,c_,za,zb,yo in papan_: px('smr_'+t_,a,c_,y-yo,za,zb,-1,.09,b=b)
def atas(b,w,y,d,z,h,c,jend=3,balkon=True,atap=None,hr=1.9,x=0,mundur=1.4,pg='putihcat',lis='putihcat'):      # lantai dua
    X=w/2; yb=y+(mundur if balkon else 0); b.box(lis,x-X-.1,x+X+.1,y-.25,y+d,z-.22,z); b.box('wall',x-X,x+X,yb,y+d,z,z+h,c,top='beton')
    L=w/jend; [jdl(b,x-X+k*L+L*.24,x-X+(k+1)*L-L*.24,yb,z+(.95 if k!=jend//2 or not balkon else .1),z+2.35,-1,'kusen',2) for k in range(jend)]
    if balkon: pagarb(x-X,x+X,y-.12,z,.95,b,.15,pg); [b.box('cat',q-.11,q+.11,y-.15,y+.07,z,z+h) for q in (x-X+.15,x+X-.15)]
    if atap: m=atap[1]; (pel(b,m,x,y+d/2,w,d,z+h,hr,'y',.6,'putihcat') if atap[0]=='depan' else pel(b,m,x,y+d/2,w,d,z+h,hr,'x',.6,'putihcat') if atap[0]=='samping' else lim(b,m,x,y+d/2,w,d,z+h,hr))
def pagark(x0,x1,y,h,m,b,jl=.16,lb=.11,z=0):      # pagar papan tegak
    for x in np.arange(x0,x1,jl): b.add(m,[(x,y,z),(x+lb,y,z),(x+lb,y,z+h-.08),(x+lb/2,y,z+h),(x,y,z+h-.08)],[(0,1,2,3,4)]); b.add(m,[(x,y+.03,z),(x+lb,y+.03,z),(x+lb,y+.03,z+h-.08),(x+lb/2,y+.03,z+h),(x,y+.03,z+h-.08)],[(4,3,2,1,0)])
    [b.box(m,x0,x1,y+.005,y+.025,z+q,z+q+.07) for q in (h*.3,h*.72)]
def pagarbt(x0,x1,y,m,b,h=1.25,jr=2.6):      # pagar besi bertiang tembok
    n=max(1,round((x1-x0)/jr)); [b.box(m,x-.16,x+.16,y-.16,y+.16,0,h+.15) for x in np.linspace(x0,x1,n+1)]; b.box('beton2',x0,x1,y-.08,y+.08,0,.3); [b.box('krangkas',x-.012,x+.012,y-.012,y+.012,.3,h) for x in np.arange(x0+.2,x1-.1,.15)]; b.box('krangkas',x0,x1,y-.02,y+.02,h-.04,h)
def gerobak(b,x,y,m,atap,pp=None):
    b.box(m,x-.85,x+.85,y-.45,y+.45,.35,1.05); b.box('kacab',x-.8,x+.8,y-.4,y+.4,1.05,1.65); b.box(atap,x-1.0,x+1.0,y-.62,y+.62,1.72,1.80); [b.box('kusen',x+p*.78,x+p*.84,y+q*.40-.03,y+q*.40+.03,1.0,1.74) for p in (-1,1) for q in (-1,1)]; [cakram(b,'tyre',x+p*.5,y-.48,.28,.27,.04) for p in (-1,1)]
    if pp: px(pp,x-.8,x+.8,y-.47,.38,1.02,-1,.02,b=b)
def tiangp(x,y,t_,w,h,zb,m='krangkas',b=None):      # papan dua muka di tiang, menghadap sepanjang jalan
    b=b or W2; [cap(b,m,(x,y+q,0),(x,y+q,zb+h),.055,.055,8) for q in ((-w/2+.1,w/2-.1) if w>1.7 else (w/2+.05,))]; py('smr_'+t_,x,y-w/2,y+w/2,zb,zb+h,b=b,tb=.14)

# ================= SISI KANAN (dari simpang ke dealer) =================
W2.box('betmuda',52,304,-15.2,-5.65,-.1,.06); [W2.box('betmuda',a,c,3.85,yb,-.1,.06) for a,c,yb in ((189,262,17),(139,189,15),(52,137,16))]
for x in np.arange(55,262,3.4): W2.box('abu',x-.006,x+.006,3.9,12.0,.06,.0615); W2.box('abu',x-.006,x+.006,-12,-5.7,.06,.0615)
# 1. kantor PLN ULP Petung: pagar papan biru, papan tiang toska, gedung putih-biru dua lantai, glodokan
def pln(b):
    pagark(-14,9.5,6.4,1.25,'birus',b); b.box('birus',9.7,10.9,6.0,6.8,0,2.9); px('smr_ulp',9.78,10.82,5.99,1.0,2.8,-1,.02,b=b); b.box('pavabu',-14,14,7.4,24,-.1,.07); b.box('toska',-.1,1.9,9.4,9.9,0,6.2); px('smr_pln',-.05,1.85,9.38,.5,6.1,-1,.02,b=b); b.box('cat',-13.5,-8.0,12,20,0,3.9); jdl(b,-11.6,-10.2,12,1.5,2.8,-1,'kusen',2)
    b.box('wall',-7,13,25,34,0,3.5,(.86,.88,.90)); b.box('birus',-7.1,13.1,24.85,25,3.3,3.75); b.box('wall',-7,13,25.6,34,3.6,7.0,(.86,.88,.90)); b.box('birus',-7.1,13.1,25.45,25.6,4.1,4.4)
    [jdl(b,x,x+2.3,25.6,4.7,6.3,-1,'birus',3) for x in np.arange(-6.2,11,3.0)]; [jdl(b,x,x+2.3,25,1.1,2.7,-1,'birus',3) for x in np.arange(-6.2,11,3.0) if abs(x-2.8)>1]; b.box('kacat',2.6,5.2,24.9,25,.1,2.6); pel(b,'gmr2',3,29.5,20,9.4,7.0,2.0,'x',.7,'cat'); [b.box('cat',x-.18,x+.18,23.0,23.3,0,3.3) for x in (1.6,6.2)]; b.box('birus',1.2,6.6,22.8,25,3.2,3.5)
blok(280,1,pln)
# 2. Toko Mahkota Mebel (Central) lalu rumah kembar biru beratap segitiga
blok(259,1,toko,9.6,15.5,8,3.3,(.84,.84,.82),('o','j','o'),('depan','gcok'),1.9,('sengp2',2.6),(('central',-4.6,4.6,2.45,3.05,3.55),))
def kembar(b):
    for x,j in ((-3.0,'o'),(3.0,'rbiru')): c=Batch(); toko(c,5.9,14.5,7,3.2,(.80,.86,.86),(j,),('depan','sengp2'),1.5,None,(),.15,'toska',.51,'toska'); [b.d.setdefault(m,([],[],[],[])) for m in c.d]; [(lambda d,o,V,Fc,U,C:(d[0].extend((x+a,q,z) for a,q,z in V),d[1].extend([o+i for i in f] for f in Fc),d[2].extend(U),d[3].extend(C)))(b.d[m],len(b.d[m][0]),*c.d[m]) for m in c.d]
    pel(b,'gbiru',0,23,7,6,4.4,2.0,'y',.5,'toska')
blok(246.5,1,kembar)
# 3. Warung hijau tua di atas undakan, patok kuning-hitam
blok(235,1,toko,8.2,12.5,6,2.9,(.10,.26,.20),('o','o'),('seng','gabu'),.8,('gcok',1.8),(('delux',-4.0,4.0,2.45,3.35,2.0),),.15,None,.51,'hijaut')
for k in range(3): W2.cyl('kuning',240.2+k*.8,8.4,.08,.08,.05,1.2,10); [W2.cyl('hitamk2',240.2+k*.8,8.4,.083,.083,.3+q*.34,.46+q*.34,10) for q in range(3)]
# 4. Warung Acil + sol sepatu: deret rendah beratap seng merah karat
blok(222.5,1,toko,13,9.2,6,2.7,(.72,.62,.20),('o','j','p','j'),('seng','gcok'),.7,('gmer',2.4),(('acil',-1.2,6.5,2.1,3.0,2.45),),.15,None,0.,'hijaut')
W2.box('kayus',222.6,225.4,7.4,8.1,.75,.82); [W2.box('kayus',x,x+.08,7.45,8.05,.06,.75) for x in (222.7,225.2)]; W2.box('kayus',222.6,225.4,6.8,7.1,.42,.47); [W2.box('kayus',x,x+.08,6.85,7.05,.06,.42) for x in (222.8,225.1)]; W2.box('ruang',217.4,219.1,6.9,7.7,.06,1.0); px('smr_sol',217.45,219.05,6.88,.15,.95,-1,.02,b=W2)
# 5. kios bertirai bambu, rumpun pisang
def bambu(b):
    b.box('kayus',-2.8,2.8,8.8,12.5,0,2.5); atapm('gmer',-3.3,3.3,7.6,2.55,12.8,3.1,b=b); [b.box('tirai',-2.3,2.3,8.4,8.43,.95+k*.055,.99+k*.055) for k in range(28)]; b.box('kayutua',-2.5,2.5,7.9,8.5,.55,.95); [b.box('kusen',-2.4+k*.62,-1.9+k*.62,7.95,8.45,.95,1.05) for k in range(8)]; [cap(b,'kayutua',(x,7.9,0),(x,7.9,2.6),.05,.05,6) for x in (-2.7,2.7)]
blok(211.5,1,bambu); [inst(PISANG[k%2],(207.4-k*1.3,10.5+(k%2)*1.5,0),k*2.1,1.5) for k in range(4)]
# 6. Java Home Decor: gudang putih, pintu lipat cokelat
blok(196.5,1,toko,10.5,11,9,4.6,(.80,.79,.74),('rcokelat','rcokelat'),None,0,('sengp2',1.5),(('java',-4.9,4.9,3.45,4.75,.15),),.15,'beton2')
# 7. ruko Asgard: lima pintu warna-warni di atas undakan panjang, lantai dua putih di tengah
def asgard(b):
    toko(b,17.5,14.0,9,3.5,(.80,.78,.77),('rkuning','rmarun','rhijau','k','rhijaut'),None,0,('cat',1.3),(),.15,'putihcat',.85); [px('smr_'+t_,-8.6+k*3.5,-5.4+k*3.5,12.55,3.95,4.62,-1,.09,b=b) for k,t_ in enumerate(('toko1','toko3','toko2','asgard'))]; atas(b,9.5,15.5,7,4.6,3.0,(.84,.83,.84),3,False,('samping','gcok'),1.3,-1.8)
blok(181,1,asgard); tiangp(171.2,7.2,'foom',1.5,1.5,3.4)
# 8. dua rumah putih bertingkat dengan balkon; yang kedua kantor Sekawan Jaya
def balkon2(b,w,gt,t_=None,ac='gmer'): toko(b,w,12.5,8.5,3.2,(.85,.84,.82),('j','rputih','p') if not t_ else ('k','p','j'),None,0,(ac,2.5),((t_,-w*.1,w*.48,2.35,3.55,2.65),) if t_ else (),.15,None,.34); atas(b,w-1.5,12.5,8,3.75,2.9,(.86,.85,.83),3,True,('depan',gt),2.0)
blok(164.5,1,balkon2,9.5,'gcok'); blok(153.6,1,balkon2,9.8,'gmr2','sekawan','sengp2')
# 9. bengkel motor bergudang tinggi + toko kosmetik
blok(142.6,1,toko,10,10.5,10,3.9,(.78,.78,.74),('o','o'),('depan','sengp2'),2.6,('sengp2',2.0),(('motor',-4.4,4.4,3.80,4.64,.25),),.15,None,.34)
tiangp(136.9,7.4,'kosmetik',2.6,1.1,3.6)
# 10. SS Fashion biru-kuning
blok(130.6,1,toko,9.6,12,8,3.4,(.20,.44,.68),('o','j','o'),('depan','gbiru'),1.9,('gbiru',2.8),(('ssfashion',-2.6,2.6,3.4,4.9,1.0),),.15,'birus',0.,'rkuning','rkuning')
# 11. SS Stationery: ruko merah-putih tiga lantai, gapura gang merah putih, rumah oranye
def stationery(b):
    toko(b,9.6,11.5,10,3.5,(.86,.82,.76),('k','k'),None,0,('sengp2',1.9),(('stationery',-4.6,4.6,3.05,4.35,1.75),),.15,'merahs',.34,'merahs')
    for q in (0,1):
        z=4.0+q*3.3; b.box('wall',-4.8,4.8,11.5,21.5,z,z+3.3,(.86,.82,.76),top='beton'); [b.box('merahs',x-.16,x+.16,11.32,11.55,z,z+3.3) for x in (-4.65,0,4.65)]; b.box('merahs',-4.85,4.85,11.35,11.55,z+2.95,z+3.3); [jdl(b,x,x+1.3,11.5,z+.8,z+2.4,-1,'rkuning',2) for x in (-3.9,-1.9,.8,2.8)]
blok(119.3,1,stationery)
for x_ in (113.2,108.9): W2.box('cat',x_-.28,x_+.28,6.4,6.9,0,1.0); W2.box('merahs',x_-.28,x_+.28,6.4,6.9,1.0,4.3); px('smr_buana',x_-.27,x_+.27,6.38,1.1,4.2,-1,.02,b=W2); W2.box('merahs',x_-.5,x_+.5,6.3,7.0,4.3,4.5); cap(W2,'kusen',(x_,6.65,4.3),(x_,6.65,6.0),.03,.03,6)
W2.box('beton',109.2,112.9,3.9,34,-.1,.075)
def oranye2(b): b.box('wall',-4.4,4.4,13,21,0,3.3,(.82,.46,.17),top='beton'); jdl(b,-3.4,-1.8,13,1,2.4,-1,'birus',2); jdl(b,1.6,3.2,13,1,2.4,-1,'birus',2); b.box('kayus',-.5,.5,12.93,13,0,2.1); atas(b,8.8,13,8,3.5,2.9,(.83,.47,.18),3,True,('depan','gmer'),1.8,pg='hijaul',lis='kayus')
blok(103.8,1,oranye2)
# 12. kedai mie ayam bakso di bawah pohon mangga
blok(94,1,toko,9.5,11,6,2.9,(.78,.76,.70),('o','o','p'),('seng','gcok'),.8,('sengp2',3.2),(('bakso',-4.4,4.4,2.5,3.35,3.3),)); inst(MANGGA,(88.3,9.2,0),1.2,.9); [mejak(91.5+k*2.6,8.9,.15,b=W2) for k in range(3)]
# 13. penginapan krem-cokelat tiga lantai, pagar batu & perdu merah
def hotel(b):
    X=6.2; b.box('wall',-X,X,16,32,0,11.6,(.84,.71,.50),top='beton')
    for q in range(3):
        z=.3+q*3.7; b.box('gcok',-X-.12,X+.12,15.8,16.02,z+3.25,z+3.5); b.box('marun',-X-.08,X+.08,15.9,16.02,z+3.1,z+3.25); b.box('kacat',-1.5,1.5,15.72,15.78,z+(.1 if q==0 else .8),z+2.7); [b.box('kusen',x-.06,x+.06,15.66,15.8,z,z+2.9) for x in np.linspace(-1.5,1.5,5)]; b.box('wall',-1.9,1.9,15.78,16,z,z+3.1,(.86,.74,.54)); [jdl(b,x,x+1.9,16,z+.9,z+2.6,-1,'kusen',4) for x in (-5.1,3.2)]; b.box('kusen',2.0,2.75,15.55,16,z+2.2,z+2.75) if q else None
    b.box('gcok',-X-.4,X+.4,15.5,32.3,11.6,11.9); b.box('wall',-X+.2,X-.2,15.9,16.2,11.9,12.8,(.84,.71,.50)); atapm('gcok',-X-.3,X+.3,12.6,3.35,16.0,3.9,b=b); [b.box('marun',x-.07,x+.07,12.7,12.84,0,3.35) for x in np.linspace(-X,X,7)]; px('smr_hotel',.6,4.6,12.5,2.5,3.45,-1,.04,b=b)
blok(80.5,1,hotel)
for x0_,x1_ in ((73.6,80.5),(85.0,87.2)): W2.box('beton2',x0_,x1_,6.3,6.6,0,1.0); [W2.box('beton2',x-.24,x+.24,6.15,6.75,0,1.7) for x in (x0_,x1_)]; [W2.box('abu',x-.05,x+.05,6.35,6.55,1.0,1.35) for x in np.arange(x0_+.4,x1_-.2,.28)]; W2.box('beton2',x0_,x1_,6.28,6.62,1.35,1.5)
[inst(PD[1],(74.2+k*.8,7.4,0),k*1.3,1.25) for k in range(8)]
# 14. Faza & Serba Mulia Auto sebelum deretan dekat dealer
blok(67.6,1,toko,8.6,12,7,3.0,(.82,.77,.60),('o','rmerah'),('depan','gcok'),2.1,('gmer',2.8),(('faza',-4.2,.4,2.35,3.2,2.9),))
blok(57.6,1,toko,8.8,13,8,3.4,(.72,.72,.68),('rbiru','rbiru'),None,0,('sengp2',1.4),(('serba',-4.0,4.0,3.5,6.0,.4),),.15,'beton2'); [cap(W2,'kusen',(x,12.9,3.4),(x,12.9,6.0),.05,.05,6) for x in (53.9,61.3)]
# ================= SISI KIRI =================
blok(297,-1,toko,10,13,7,2.8,(.60,.22,.16),('o','rhijaut','rhijaut'),('samping','gcok'),1.4,('gcok',2.8),(('padang',-4.9,-1.0,1.0,2.3,2.9),),.1,None,0.,'kayus'); tiangp(290.6,-7.6,'padang',2.8,1.15,4.0)
blok(283,-1,toko,11,13,7,2.8,(.66,.62,.52),('o','p','o'),('samping','gmer'),1.2,('gmer',2.8),(('kopi',-5.4,-1.2,2.4,3.1,2.9),('vins',1.0,5.3,2.1,3.5,2.9)))
def oranyeb(b): toko(b,10.4,16,7,3.0,(.80,.36,.12),('rbiru','rbiru'),('limas','gmr2'),1.6,None,(),.15,'oranyetua',0.,'oranyetua')
blok(268.5,-1,oranyeb)
def mebel(b): toko(b,9.8,14.5,8,3.2,(.82,.72,.50),('o','o'),None,0,('gcok',3.4),(('active',-4.0,4.4,2.35,3.15,3.5),('central',-3.2,4.4,3.3,4.5,3.3))); atas(b,9.8,14.5,8,3.6,3.0,(.86,.74,.50),3,True,('limas','gmr2'),1.8,lis='oranyetua',pg='krangkas')
blok(257,-1,mebel); W2.box('kuning',262.0,264.0,-9.0,-7.4,.06,1.1); px('smr_donat',262.05,263.95,-7.38,.15,1.05,1,.02,b=W2); W2.box('kacab',262.05,263.95,-8.9,-7.5,1.1,1.9); px('smr_donat',262.0,264.0,-7.36,1.95,2.9,1,.06,b=W2); W2.box('kuning',261.8,264.2,-9.1,-7.3,1.9,1.97)
def kenda(b):
    toko(b,11,11,8,3.0,(.20,.15,.12),('o','o','o'),('depan','gcok'),1.5,('gcok',3.0),(('ban',-5.3,5.3,1.95,2.85,3.05),('kenda',-2.6,2.6,3.2,4.5,2.2)),.1,None,0.,'kayus',seg='kayus')
    for x,y,n in ((4.6,7.4,5),(5.4,7.5,4),(5.0,6.8,3)): [b.cyl('tyre',x,y,.33,.33,.06+k*.21,.25+k*.21,18) for k in range(n)]
blok(243,-1,kenda)
blok(229,-1,toko,12.5,13,8,3.0,(.72,.66,.50),('j','j','p','j'),('seng','gbiru'),1.0,('gbiru',3.4),())
blok(213.5,-1,toko,15,12,9.5,3.7,(.70,.70,.67),('o','o','rhijaut','rhijaut'),('limas','gcok'),2.6,('gmer',2.8),(('juara',-3.4,.0,2.5,3.6,2.9),('adipa',3.0,6.6,2.4,3.5,2.9)))
def kiostoska(b): b.box('toska',-1.9,1.9,8.6,11,.06,2.3); atapm('ghij',-2.3,2.3,7.9,2.35,11.3,2.75,b=b); b.quad('smk_1',(-1.5,8.58,1.1),(1.5,8.58,1.1),(1.5,8.58,2.0),(-1.5,8.58,2.0),[(0,.1),(.4,.1),(.4,.6),(0,.6)]); b.box('toska',-1.55,1.55,7.75,8.58,2.02,2.07); b.box('kayus',-1.6,1.6,8.2,8.6,1.0,1.06)
blok(199.5,-1,kiostoska)
def rumahhn(b): toko(b,8.6,17.5,8,3.2,(.84,.78,.76),('j','p','j'),('depan','gcok'),2.9,None,(),.15); pel(b,'gcok',1.8,14.8,3.4,2.6,2.8,1.1,'y',.35,'putihcat'); [b.box('cat',1.8+p-.1,1.8+p+.1,13.6,13.8,0,2.8) for p in (-1.5,1.5)]; [pagarbt(a,c,7.6,'oranyetua',b) for a,c in ((-5.6,-.2),(2.8,5.6))]; [b.box('oranyetua',x,x+.14,7.6,16,0,1.1) for x in (-5.7,5.6)]
blok(189.5,-1,rumahhn)
blok(174.5,-1,toko,8.8,13.5,7,3.0,(.80,.66,.26),('o','o'),('depan','gbiru'),2.7,('sengp2',2.4),(('vins',-1.0,3.0,2.5,3.5,2.5),),seg='rkuning'); tiangp(168.6,-7.5,'ninja',2.5,1.35,2.8)
blok(161.5,-1,toko,10.4,11.8,8,3.9,(.50,.30,.22),('j','k','j'),('samping','gmr2'),2.2,('gmer',2.2),(('faza',-5.0,-.4,2.5,3.4,2.3),),.15,'batako',0.,'batako')
blok(147.5,-1,toko,10.6,12.5,8,4.6,(.82,.81,.78),('rbiru','rbiru','rbiru'),('depan','gcok'),2.5,('gmer',1.8),(('imfi',-5.0,-2.2,2.6,4.1,1.9),))
def buah(b):
    toko(b,8.0,12,7,3.3,(.82,.82,.80),('o','o'),None,0,('gmer',2.8),(('buah',-2.4,2.4,3.45,4.3,.3),),.1,'putihcat')
    for k in range(4):
        b.box('kayus',-3.4+k*1.7,-1.9+k*1.7,8.6,9.5,.06,.65); g=rq; [b.cyl(rq.choice(('kuning','oranyetua','hijaul','merahs')),-3.25+k*1.7+(j%5)*.3,8.72+(j//5)*.26,.11,.06,.65,.82,8) for j in range(15)]
blok(137.4,-1,buah)
def kafe(b):
    b.box('ubinl',-6.3,6.3,13,23,0,.15); b.box('ruang',-6.3,6.3,19,23,.15,6.2); b.box('kacat',-5.8,5.8,18.9,19,.3,2.9); [b.box('krangkas',x-.08,x+.08,y-.08,y+.08,0,6.2) for x in np.linspace(-6.2,6.2,5) for y in (13.2,18.6)]; b.box('kayus',-6.4,6.4,13,19,3.1,3.3); pagarb(-6.3,6.3,13.1,3.3,1.0,b,.18,'kayus'); atapm('gmr2',-6.8,6.8,12.3,6.0,23.4,8.0,b=b); [mejak(x,y,z,b=b,c='kayus',k='kayus') for x in (-4.3,-1.4,1.5,4.4) for y,z in ((14.9,.15),(14.9,3.3),(17.2,.15))]; [b.box('lampus',x-.1,x+.1,14.8,15.0,2.75,2.95) for x in (-4.3,-1.4,1.5,4.4)]
blok(122.5,-1,kafe); tiangp(130.5,-7.3,'kafe',1.5,2.9,2.4)
def apang(b): toko(b,11.4,12.5,7,3.0,(.78,.66,.58),('o','p','o'),('limas','gmr2'),1.6,('cat',3.4),(('apang',-5.2,-1.2,2.1,3.3,3.5),('bri',1.4,5.6,3.3,4.8,2.2)),.1,None,0.,'kusen','kusen')
blok(107.3,-1,apang); px('smr_notaris',97.6,99.4,-8.4,2.0,3.8,1,.06,b=W2); [W2.box('krangkas',x-.05,x+.05,-8.55,-8.45,0,3.8) for x in (97.55,99.45)]
def astram(b):
    toko(b,11.5,17,8,3.4,(.74,.75,.76),('k','k','k'),None,0,None,(('astramotor',-5.6,5.6,3.45,6.9,.15),),.15,'merahs'); b.box('wall',-5.75,5.75,17,25,3.4,6.9,(.74,.75,.76),top='beton')
    [cap(b,'kusen',(x,y,0),(x,y,2.3),.035,.035,6) for x in (-2,2) for y in (9.4,13.4)]
    for k in range(8):      # tenda kerucut putih
        a,c=k*math.pi/4+math.pi/4,(k+1)*math.pi/4+math.pi/4; f=lambda t_,r_,z_:(2.1*r_*max(-1,min(1,math.cos(t_)*1.414)),11.4+2.1*r_*max(-1,min(1,math.sin(t_)*1.414)),z_)
        for (r0,z0),(r1,z1) in zip(((1,2.3),(.55,2.75),(.22,3.4),(.01,4.4)),((.55,2.75),(.22,3.4),(.01,4.4))): b.quad('tenda',f(a,r0,z0),f(c,r0,z0),f(c,r1,z1),f(a,r1,z1))
        b.quad('tenda',f(a,1,2.0),f(c,1,2.0),f(c,1,2.3),f(a,1,2.3))
blok(85.5,-1,astram)
for x_ in (94.4,78.8): cap(W2,'kusen',(x_,-7.4,0),(x_,-7.4,5.6),.035,.025,8); py('smr_honda',x_,-8.35,-7.45,1.5,5.4,b=W2,tb=.03,rangka='merahs')
blok(63.5,-1,toko,10.5,12,7.5,3.0,(.80,.74,.68),('rmerah','j','rmarun'),('samping','gmr2'),1.8,None,(('queen',-2.6,3.4,3.1,4.7,.3),),.15,None,0.,'cat')
W2.box('merahs',54.6,57.2,-9.8,-7.9,.06,2.3); W2.box('kuning',54.5,57.3,-9.9,-7.8,1.0,1.15); W2.box('krangkas',54.9,56.9,-7.88,-7.86,1.3,2.1); px('smr_pizza',54.6,57.2,-7.8,2.4,3.3,1,.1,b=W2); W2.box('merahs',54.3,57.5,-10,-7.6,2.3,2.38)
# ---------- kelengkapan jalan: gerobak, motor, mobil Daihatsu, pot, lampu, tiang listrik ----------
gerobak(W2,170.0,9.3,'hijaul','kusen','smr_toko2'); gerobak(W2,61.8,7.6,'kuning','merahs','smr_toko1'); gerobak(W2,139.4,7.8,'hijaul','sengbi' if 'sengbi' in MT else 'kusen')
MK=('vario','scoopy','nmax','stylo')
for k,(x,y,sg) in enumerate(((237.2,8.9,1),(184.5,9.4,1),(183.4,9.6,1),(177.2,9.5,1),(175.9,9.3,1),(160.8,8.8,1),(145.6,7.4,1),(143.6,7.6,1),(140.9,7.4,1),(121.8,8.6,1),(120.6,8.8,1),(98.6,7.3,1),(82.6,11.4,1),(81.5,11.5,1),(69.8,8.4,1),(295,-8.4,-1),(293.8,-8.5,-1),(285.6,-8.6,-1),(284.3,-8.7,-1),(281.0,-8.5,-1),(257.4,-9.3,-1),(255.9,-9.4,-1),(240.0,-6.9,-1),(247,-7.2,-1),(215.6,-7.6,-1),(171.5,-8.3,-1),(151.6,-9.2,-1),(150.4,-9.3,-1),(119,-9.6,-1),(117.8,-9.4,-1),(104.2,-7.6,-1),(85.0,-10.8,-1),(86.4,-10.9,-1),(64.6,-9.0,-1))): kk=MK[k%4]; motor(kk,x,y,.06,sg*math.pi/2+rq.uniform(-.2,.2),'b' if k%3==1 and kk!='stylo' else '')
for x,y,a,n,c in ((273.0,11.5,math.pi/2,'sigra',(.86,.87,.88)),(277.2,11.7,math.pi/2,'rocky',(.03,.03,.035)),(256.2,8.6,math.pi/2,'granmax',(.86,.87,.88)),(200.6,8.6,1.4,'sigra',(.50,.51,.53)),(157.8,7.6,1.75,'ayla',(.45,.03,.05)),(149.4,7.8,math.pi/2,'sigra',(.55,.53,.48)),(75.9,11.0,math.pi/2,'rocky',(.62,.02,.03)),(232.6,-9.2,-1.5,'sigra',(.62,.63,.65)),(208.6,-8.2,-1.4,'granmax',(.03,.03,.035)),(126.2,-9.6,-1.7,'rocky',(.86,.50,.02)),(185.4,-10.6,-1.57,'ayla',(.86,.87,.88)),(97.8,-11.3,-1.5,'ayla',(.90,.55,.02)),(70.6,-8.6,-1.6,'sigra',(.03,.03,.035))): put_car(x,y,a,.07,n,c)
for x,sg in ((245,1),(203.5,1),(126,1),(92.6,1),(64,1),(274.5,-1),(222,-1),(181.5,-1),(114.5,-1)): cap(W2,'kusen',(x,sg*6.6,0),(x,sg*6.6,7.6),.08,.05,10); cap(W2,'kusen',(x,sg*6.6,7.6),(x,sg*4.6,8.3),.04,.035,8); W2.box('abu',x-.14,x+.14,*sorted((sg*4.1,sg*4.9)),8.24,8.34)
LOT=dict(k=[(262,294,'x'),(253,263.9,'pavabu'),(240.9,252,'betkrem'),(229.5,240,'betabu'),(215,229.2,'krkl'),(207.5,214.5,'krkl'),(190.5,202,'betabu'),(171.6,190,'pavmer'),(159,171,'betkrem'),(148.3,158.8,'pavabu'),(137.3,148,'betabu'),(125.5,136.2,'pavkun'),(113.8,124.6,'betabu'),(99,108.6,'betkrem'),(88.9,98.8,'krkl'),(73.4,87.4,'pavmer'),(62.9,72.8,'betabu'),(53,62.4,'pavabu')],
 i=[(291.6,302,'betkrem'),(277,289.5,'krkl'),(263,274.4,'betabu'),(251.6,262.3,'pavabu'),(237,249.4,'betabu'),(222,235.6,'krkl'),(205.5,221.4,'betkrem'),(196.5,203,'krkl'),(183.6,195.4,'pavabu'),(169.6,180,'betabu'),(155.8,167.4,'krkl'),(141.6,153.4,'betkrem'),(132.9,141.3,'pavkun'),(115.6,129.6,'pavabu'),(100.8,113.6,'betabu'),(79.0,92.4,'pavmer'),(57.8,69.4,'betkrem')])
for a,c,m_ in LOT['k']: m_=='x' or (W2.box(m_,a,c,6.05,12.5,.0,.072),W2.box('beton2',a-.1,a,6.0,12.5,0,.095),W2.box('beton2',a,c,6.0,6.1,0,.085))
for a,c,m_ in LOT['i']: W2.box(m_,a,c,-13,-7.45,.0,.072); W2.box('beton2',a-.1,a,-13,-7.45,0,.095); W2.box('beton2',a,c,-7.5,-7.4,0,.085)
# tepi jalan berumput di antara jalan masuk toko
TJ=[]
for sg in (1,-1):
    x=53.0 if sg>0 else 60.0
    while x<(258 if sg>0 else 300):
        w=rq.uniform(5,11); TJ.append((x,x+w,sg)); ya,yb=(4.05,5.9) if sg>0 else (-7.3,-5.85); W2.box('soil',x,x+w,ya,yb,0,.085); W2.box('beton2',x-.1,x,ya-.05,yb+.05,0,.12); W2.box('beton2',x+w,x+w+.1,ya-.05,yb+.05,0,.12); W2.box('beton2',x,x+w,*((yb,yb+.1) if sg>0 else (ya-.1,ya)),0,.12); x+=w+rq.uniform(4.5,9)
W2.build('ruas',True,('krems','besi','kusen','gcok'))
E_=Batch(); XQ=[217.4+34*k for k in range(0,8)]
for x in XQ[1:]: z_=tz(x); x==XQ[0] or (cap(E_,'beton',(x,-7.6,z_),(x,-7.6,z_+10.4),.17,.11,10),E_.box('besi',x-.05,x+.05,-8.7,-6.5,z_+9.6,z_+9.72),[cap(E_,'putihcat',(x,-7.6+d,z_+9.72),(x,-7.6+d,z_+9.92),.05,.035,8) for d in (-1,0,1)])
for a,c in zip(XQ,XQ[1:]):
    for d,z in ((-1,9.92),(0,9.92),(1,9.92),(.15,8.3)): kabel((a,-7.6+d,z+tz(a)),(c,-7.6+d,z+tz(c)),.45)
E_.build('listrikruas',True,('beton',))
# pohon: glodokan & perdu PLN, kelapa dan rindang di belakang deretan
for x,y,s_ in ((292.5,8.4,1.1),(287.2,8.2,.95),(283.6,8.5,1.05),(275.8,8.3,.9)): inst(GD,(x,y,-.1),x,s_)
[inst(PD[k%3],(267.2+k*1.05,5.5,-.05),k*1.7,rq.uniform(.7,1.0)) for k in range(25)]
for x in np.arange(54,300,5.2):
    for sg in (1,-1):
        y=sg*rq.uniform(28 if x<262 else 38,46); (76<x<92 and sg>0) or inst(rq.choice((PALMS[0],PALMS[1],PALMS[2],DEKAT[0],DEKAT[1],DEKAT[2],KETAPANG)),(x+rq.uniform(-2,2),y,0),rq.random()*6,rq.uniform(1.0,1.35))
for x,y,s_,o_ in ((240.6,21,1.,MANGGA),(206,16,1.,NANGKA),(171,18,.9,KETAPANG),(136.6,16,.9,MANGGA),(98.5,21,1.1,KETAPANG),(72.6,20,1.,NANGKA),(75.0,-13,.95,MANGGA),(71.8,-18,1.1,KETAPANG),(275.6,-17,1.,NANGKA),(235.8,-21,1.1,MANGGA),(203.5,-15,1.,KETAPANG),(181.0,-20,1.,MANGGA),(167.8,-17,.95,NANGKA),(154.8,-22,1.1,KETAPANG),(131.0,-20,1.,MANGGA),(93.8,-19,1.,KETAPANG)): inst(o_,(x,y,0),x,s_)
for k in range(5200):
    x,y=rq.uniform(200,300),rq.uniform(4.1,16); b_=(264<x<294.3 and y<6.3) or (202<x<216 and 6<y<9 and x<206.5) or (x<206 and 202<x and y<16) or (x>262 and 20<y); b_ and inst(RP[k%4],(x,y,-.06),rq.random()*6,rq.uniform(.9,1.7))
for a,c,sg in TJ:
    for k in range(int((c-a)*16)): inst(RP[k%4],(rq.uniform(a+.1,c-.1),rq.uniform(4.15,5.8) if sg>0 else -rq.uniform(5.95,7.2),.05),rq.random()*6,rq.uniform(.55,.95))
    for k in range(int((c-a)/2.6)): rq.random()<.45 and inst(PD[rq.randrange(3)],(a+1+k*2.6,sg*(5.2 if sg>0 else 6.7),.03),k,rq.uniform(.55,.8))
# ---------- warga: penjaga & pembeli, pejalan kaki, orang duduk, orang menyeberang; muncul hanya saat kamera dekat ----------
def kainv(m,h,sat,v):      # baju yang sama polanya, lain warnanya
    k=f'{m.name}_{h:.2f}'
    if k in bpy.data.materials: return bpy.data.materials[k]
    q=m.copy(); q.name=k; nt=q.node_tree; t_=next(n for n in nt.nodes if n.type=='TEX_IMAGE'); hs=nt.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Hue'].default_value=h; hs.inputs['Saturation'].default_value=sat; hs.inputs['Value'].default_value=v
    for l in [l for l in nt.links if l.from_node==t_ and l.from_socket.name=='Color']: to=l.to_socket; nt.links.remove(l); nt.links.new(hs.outputs[0],to)
    nt.links.new(t_.outputs['Color'],hs.inputs['Color']); return q
sys.path.insert(0,D0+'/penajam') if D0+'/penajam' not in sys.path else None
from kamera import cam10 as _ck, AWAL_ as _aw
_JX=[(t_,_ck(t_)[0][0]) for t_ in np.arange(-_aw,1.0,.25)]
def warga(n,x,y,a,j='diam',jl=None,z=.075,var=0):
    if not PENUH: return
    r_=hidup(n,x,y,z,a,j,jl)
    if not r_: return
    X=[x]+[q[1] for q in jl or ()]; w=[t_ for t_,cx in _JX if min(X)<cx+2 and max(X)>cx-105]; r_['tampil']=(w[0]-.2,min(w[-1]+.3,.6)) if w else (-99.,-98.)
    o_=bpy.data.objects[r_['mesh']]
    if var:
        for s_ in o_.material_slots:
            if s_.material and s_.material.name.endswith('kain'): m_=s_.material; s_.link='OBJECT'; s_.material=kainv(m_,.5+(var*.17)%1.-.5 if var%2 else .5-(var*.11)%.5,(1.,.75,.9,.55)[var%4],(1.,1.15,.85,1.05)[var%4])
    return r_
KN,KR=-math.pi/2,math.pi/2      # orang menghadap -y pada a=0
# sisi kanan: muka toko menghadap jalan (a=0), pembeli membelakangi jalan (a=pi)
for k,(n,x,y,a,j,jl) in enumerate((
 ('jual1',261.6,15.0,.2,'bicara',None),('tamu2',261.0,13.5,math.pi-.3,'dengar',None),('ngopi1',249.0,13.4,.3,'diam',None),('jual2',232.4,12.0,.1,'kerja',None),('tamu1',233.4,10.9,math.pi,'bicara',None),
 ('jual2',226.8,8.9,.2,'meracik',None),('ngopi3',224.0,6.95,math.pi,'makan',None),('ngopi2',225.0,6.95,math.pi,'makan',None),('tamu1',218.3,8.3,.1,'kerja',None),('ngopi1',211.3,7.2,math.pi-.2,'dengar',None),
 ('tamu3',199.0,7.0,0,'diam',[(-13,203,6.7),(-4,193,6.7)]),('jual1',186.3,12.1,.3,'bicara',None),('ngopi2',185.2,11.2,math.pi+.4,'bicara',None),('tamu2',176.0,11.3,-.4,'diam',None),('ngopi3',160.5,8.2,1.2,'bicara',None),('tamu1',159.3,8.5,-1.3,'dengar',None),
 ('jual1',144.9,9.5,.1,'kerja',None),('ngopi1',141.6,8.6,math.pi,'bicara',None),('jual2',139.4,8.9,.2,'meracik',None),('tamu2',131.0,10.0,math.pi,'dengar',None),('jual2',129.2,11.3,.2,'bicara',None),
 ('jual2',194.2,11.6,.2,'bicara',None),('tamu2',193.8,10.0,math.pi+.2,'dengar',None),('jual1',60.0,12.4,.2,'kerja',None),
 ('tamu3',121.0,8.0,0,'diam',[(-10,128,7.0),(-3,117,7.4)]),('ngopi2',111.2,6.0,0,'diam',[(-9,111.0,16),(-2,111.0,6.2)]),('ngopi3',91.5,8.0,math.pi,'makan',None),('tamu1',94.1,9.8,0,'makan',None),('ngopi1',96.7,8.0,math.pi,'ngopi',None),('jual1',95.2,10.7,.1,'meracik',None),
 ('tamu2',79.0,11.0,.6,'bicara',None),('tamu3',78.1,10.5,2.4,'dengar',None),('jual2',65.9,10.9,.1,'bicara',None),('ngopi2',65.3,9.7,math.pi,'dengar',None),('ngopi3',57.0,8.0,0,'diam',[(-8,66,6.6),(1,55,6.6)]))): warga(n,x,y,a,j,jl,.075 if j not in('makan','ngopi') else .0,k%6)
# sisi kiri: penjaga menghadap jalan (a=pi)
for k,(n,x,y,a,j,jl) in enumerate((
 ('jual1',294.5,-12.2,math.pi,'meracik',None),('tamu2',293.4,-10.8,.2,'bicara',None),('tamu3',287.5,-9.6,0,'diam',[(-16,300,-7.0),(-8,280,-7.0)]),('jual2',279.2,-12.1,math.pi,'kerja',None),('ngopi1',278.3,-10.9,0,'dengar',None),
 ('ngopi2',263.0,-6.9,0,'bicara',None),('jual1',262.9,-9.7,math.pi,'kerja',None),('ngopi3',248.6,-9.2,2.6,'kerja',None),('tamu1',241.2,-9.4,.4,'dengar',None),('tamu2',230.6,-11.6,math.pi+.3,'bicara',None),('tamu3',229.6,-11.2,1.2,'dengar',None),
 ('jual2',216.4,-11.1,math.pi,'bicara',None),('ngopi1',216.0,-9.8,.1,'dengar',None),('ngopi3',199.5,-7.5,0,'bicara',None),('tamu1',206.0,-7.0,0,'diam',[(-10,214,-6.9),(-3,203,-6.9)]),('ngopi2',186.2,-8.6,2.8,'kerja',None),('jual1',173.0,-12.0,math.pi,'meracik',None),('tamu2',172.4,-10.9,0,'bicara',None),
 ('tamu3',160.0,-7.0,0,'diam',[(-9,169,-7.1),(-2,157,-7.1)]),('ngopi1',149.0,-9.0,2.0,'bicara',None),('ngopi3',147.9,-9.3,-1.9,'dengar',None),('jual2',139.0,-10.0,math.pi,'kerja',None),('tamu1',137.2,-7.9,.1,'bicara',None),
 ('jual2',150.3,-13.9,math.pi,'bicara',None),('jual1',269.5,-16.6,math.pi,'kerja',None),('jual2',211.0,-12.6,math.pi,'bicara',None),
 ('ngopi2',126.8,-15.52,math.pi,'makan',None),('tamu3',121.0,-15.52,math.pi,'ngopi',None),('ngopi1',123.9,-14.28,0,'makan',None),('jual1',110.0,-11.4,math.pi,'meracik',None),('tamu2',109.4,-9.8,.1,'dengar',None),('ngopi3',99.5,-7.1,0,'diam',[(-8,108,-7.0),(0,97,-7.0)]),
 ('tamu1',87.4,-9.2,.8,'bicara',None),('jual1',86.5,-8.9,-2.0,'bicara',None),('tamu3',66.0,-9.6,2.9,'dengar',None),('ngopi2',55.9,-7.0,0,'bicara',None))): warga(n,x,y,a,j,jl,.075 if j not in('makan','ngopi') else (.09 if x>120 else 0),(k+3)%6)
# menyeberang: cari tempat & saat yang benar-benar kosong kendaraan
def kosong(x,t0,y0,v):
    for k in range(50):
        t=t0+k*.25; y=y0+v*(t-t0)
        if abs(y)>7.5: break
        for X,Y,vx in LALIN:
            if abs(Y-y)<2.2 and abs(X+vx*(t-2)-x)<9: return False
    return True
ns=0
for cx_t,sg in ((-9.5,1),(-6.0,-1),(-3.2,1)):
    c_=[(abs(dx-34),_ck(cx_t)[0][0]-dx,t0) for dx in np.arange(24,60,2) for t0 in np.arange(cx_t-4,cx_t-.5,.25)]
    for _,x,t0 in sorted(c_):
        if LALIN and kosong(x,t0,-6.6*sg,1.5*sg): warga(('tamu2','ngopi1','tamu1')[ns],x,-6.6*sg,0,'diam',[(-22,x,-6.9*sg),(t0-.01,x,-6.6*sg),(t0+8.8,x,6.6*sg)],.03,ns+1); print('SEBERANG',round(x,1),t0); ns+=1; break
