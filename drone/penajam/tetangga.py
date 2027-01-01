# Bangunan sekitar menurut Street View. Posisi dihitung dari arah & titik pijak di foto (kamera foto kira-kira di x=-11.2, y=0).
def genteng_mat(name,c1,c2,seng=False):
    """genteng metal bergelombang / seng: alur nyata dari posisi dunia"""
    s=M(name); b=s.n("ShaderNodeBsdfPrincipled"); u=s.n("ShaderNodeTexCoord").outputs['UV']; w_=s.n("ShaderNodeTexWave"); w_.inputs['Scale'].default_value=1.55; w_.bands_direction='X'; s.l(u,w_.inputs['Vector']); v_=s.n("ShaderNodeTexWave"); v_.inputs['Scale'].default_value=.9; v_.bands_direction='Y'; v_.wave_profile='SAW'; s.l(u,v_.inputs['Vector'])
    h=w_.outputs[1] if seng else s.math('ADD',s.math('MULTIPLY',w_.outputs[1],.6),s.math('MULTIPLY',v_.outputs[1],.7)); s.l(s.mixc(s.math('MULTIPLY',h,.8),c1,c2),b.inputs['Base Color']); b.inputs['Roughness'].default_value=.38; b.inputs['Metallic'].default_value=.25 if seng else 0
    bp=s.n("ShaderNodeBump"); bp.inputs['Strength'].default_value=.6; bp.inputs['Distance'].default_value=.05; s.l(h,bp.inputs['Height']); s.l(bp.outputs[0],b.inputs['Normal']); return s.finish(b.outputs[0])
MT.update(arsakha=mat('arsakha',(1,1,1),.3,tex='pnj_arsakha'), hitamk=mat('hitamk',(.035,.036,.04),.28,spec=.8), gmerah=genteng_mat('gmerah',(.26,.035,.022),(.55,.10,.06)), gabu=genteng_mat('gabu',(.115,.115,.112),(.235,.235,.228)), gkarat=genteng_mat('gkarat',(.30,.09,.045),(.50,.17,.08),True), sengb=genteng_mat('sengb',(.27,.46,.50),(.50,.70,.74),True), gcokelat=genteng_mat('gcokelat',(.20,.10,.065),(.38,.20,.13)),
 rolbiru=mat('rolbiru',(.36,.55,.66),.4), persik=halus_mat('persik',(.86,.52,.31),(.80,.47,.27),.5,.6), kremtua=halus_mat('kremtua',(.82,.76,.66),(.77,.71,.61),.5,.6), gading=halus_mat('gading',(.74,.72,.40),(.69,.67,.36),.5,.6), pinkpucat=halus_mat('pinkpucat',(.80,.70,.66),(.75,.65,.61),.4,.6), marun=mat('marun',(.26,.03,.035),.45), kayutua=mat('kayutua',(.075,.045,.03),.6), oranyetua=halus_mat('oranyetua',(.78,.20,.05),(.70,.17,.045),.5,.5), hijaut=mat('hijaut',(.05,.33,.24),.5), batu=halus_mat('batu',(.45,.42,.37),(.62,.58,.52),3,.7,.2,20), papant=mat('papant',(1,1,1),.35,tex='pnj_tetangga'), kerikil=halus_mat('kerikil',(.56,.52,.45),(.47,.43,.37),.5,.8,.35,28), beton2=halus_mat('beton2',(.50,.49,.47),(.45,.44,.42),.3,.6,.15,60))
def pel(b,m,cx,cy,w_,d,z,h,poros='x',ov=.8,dinding=None):
    """atap pelana; poros = arah bubungan. dinding = material segitiga ujung"""
    X,Y=w_/2+ov,d/2+ov; f=(lambda a,c,z_:(cx+a,cy+c,z_)) if poros=='x' else (lambda a,c,z_:(cx-c,cy+a,z_)); L,Q=(X,Y) if poros=='x' else (Y,X); sl=math.hypot(Q,h); zz=z-ov*h/(Q-ov)*.6
    for s_ in (-1,1):
        q=[f(-L*s_,-Q*s_,zz),f(L*s_,-Q*s_,zz),f(L*s_,0,z+h),f(-L*s_,0,z+h)]; uv=[(0,0),(2*L,0),(2*L,sl),(0,sl)]; b.add(m,q,[(0,1,2,3)],[uv]); b.add('putihcat',[(x_,y_,z_-.10) for x_,y_,z_ in q],[(0,3,2,1)])
        for a_ in (-L,L): p_,r_=f(a_,-Q*s_,zz),f(a_,0,z+h); b.quad('putihcat',(p_[0],p_[1],p_[2]-.16),p_,r_,(r_[0],r_[1],r_[2]-.16))
        p_,r_=f(-L,-Q*s_,zz),f(L,-Q*s_,zz); b.quad('putihcat',(p_[0],p_[1],p_[2]-.16),(r_[0],r_[1],r_[2]-.16),r_,p_)
    if dinding:
        for a_ in (-(L-ov),L-ov): b.add(dinding,[f(a_,-(Q-ov),z-.05),f(a_,Q-ov,z-.05),f(a_,0,z+h-.15)],[(0,1,2)])
def lim(b,m,cx,cy,w_,d,z,h,ov=.7):   # atap limas dengan alur
    X,Y=w_/2+ov,d/2+ov; r_=max(X-Y,.3); sl=math.hypot(Y,h); A,B2,C_,D_=(cx-X,cy-Y,z),(cx+X,cy-Y,z),(cx+X,cy+Y,z),(cx-X,cy+Y,z); E,G_=(cx-r_,cy,z+h),(cx+r_,cy,z+h)
    b.add(m,[A,B2,C_,D_,E,G_],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)],[[(0,0),(2*X,0),(X+r_,sl),(X-r_,sl)]]*2+[[(0,0),(2*Y,0),(Y,sl)]]*2); b.box('putihcat',cx-X,cx+X,cy-Y,cy+Y,z-.16,z-.01)
    for p_,q_ in ((A,E),(D_,E),(B2,G_),(C_,G_),(E,G_)): cap(b,m,p_,q_,.09,.09,6)
def jdl(b,x0,x1,y,z0,z1,s_,rangka='putihcat',n=2):   # jendela menghadap s_ (arah y)
    k=lambda a,c:sorted((y+s_*a,y+s_*c)); b.box(rangka,x0-.1,x1+.1,*k(0,.06),z0-.1,z1+.1); b.box('kaca2',x0,x1,*k(0,.085),z0,z1)
    for i in range(1,n): x=x0+(x1-x0)*i/n; b.box(rangka,x-.03,x+.03,*k(0,.11),z0,z1)
    b.box(rangka,x0,x1,*k(0,.11),z0+(z1-z0)*.72,z0+(z1-z0)*.72+.05)
def jdx(b,x,y0,y1,z0,z1,s_,rangka='putihcat'):
    k=lambda a,c:sorted((x+s_*a,x+s_*c)); b.box(rangka,*k(0,.06),y0-.1,y1+.1,z0-.1,z1+.1); b.box('kaca2',*k(0,.085),y0,y1,z0,z1); b.box(rangka,*k(0,.11),(y0+y1)/2-.03,(y0+y1)/2+.03,z0,z1)
def pn(b,x0,x1,y,z0,z1,baris,s_,u0=0,u1=1):   # papan nama dari atlas
    v0,v1=1-(baris+1)/4,1-baris/4; q=[(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)]; uv=[(u0,v0),(u1,v0),(u1,v1),(u0,v1)]
    if s_>0: uv=[(u1,v0),(u0,v0),(u0,v1),(u1,v1)]; b.add('papant',q,[(3,2,1,0)],[uv[::-1]])
    else: b.add('papant',q,[(0,1,2,3)],[uv])
def toren(b,x,y,z,c='oranyetua'):
    b.box('besi',x-.6,x+.6,y-.6,y+.6,z,z+.5); b.cyl(c,x,y,.55,.55,z+.5,z+1.6,16); b.cyl(c,x,y,.55,.12,z+1.6,z+1.85,16)
def ban(b,x,y,z=.3): cakram(b,'tyre',x,y,z+.02,.32,.11); cakram(b,'abu',x,y,z+.02,.17,.115)
for k_ in range(1,6): MT[f'isi{k_}']=mat(f'isi{k_}',(1,1,1),.6,tex=f'smk_{k_}',etex=f'smk_{k_}',ealways=.10)
def isitoko(b,x0,x1,y,z,h,s_,jenis,dalam=1.5):      # toko terbuka: dinding dalam bergambar rak, lantai, meja saji, barang
    q=y-s_*dalam; X=(x0,x1) if s_<0 else (x1,x0); k=lambda a,c:sorted((y+s_*a,y+s_*c)); b.quad(f'isi{jenis}',(X[0],q,z),(X[1],q,z),(X[1],q,h),(X[0],q,h),[(0,0),(abs(x1-x0)/6,0),(abs(x1-x0)/6,1),(0,1)]); b.box('beton2',x0,x1,*k(-dalam,0),z-.02,z+.02)
    [b.box('kremtua',*a,*k(-dalam,0),z,h) for a in ((x0-.04,x0),(x1,x1+.04))]; b.box('kremtua',x0,x1,*k(-dalam,0),h,h+.04)
    b.box('kayutua',x0+.2,x1-.9,*k(-.55,-.1),z,z+.85); b.box('putihcat',x0+.16,x1-.86,*k(-.6,-.05),z+.85,z+.9); [b.cyl(('rolbiru','oranyetua','hijaut')[i%3],x0+.35+i*.3,y-s_*.32,.07,.05,z+.9,z+1.14,9) for i in range(int((x1-x0-1.3)/.3))]
N=Batch()
def tanda(): return {m:len(d[0]) for m,d in N.d.items()}
def geser(t0,dx,dy):              # geser bangunan yang dibuat sejak tanda t0 supaya letaknya sama dengan foto Street View
    for m,d in N.d.items():
        for i in range(t0.get(m,0),len(d[0])): x,y,z=d[0][i]; d[0][i]=(x+dx,y+dy,z)
q0=tanda()
# ---- KIRI DEALER: ruko dua lantai pintu gulung biru muda, rumah krem atap abu, warung merah
N.box('cat',-29,-13.6,17.3,27,.1,4.3,top='beton'); N.box('cat',-29,-13.6,15.5,17.3,3.1,4.3,top='beton'); [N.box('cat',a_,c_,15.5,17.3,.1,3.1) for a_,c_ in ((-29,-28.4),(-25.95,-25.4),(-22.95,-22.4),(-19.95,-19.4),(-16.95,-16.4),(-13.95,-13.6))]; N.box('cat',-29.3,-13.3,13.4,15.7,3.42,3.72,top='beton'); N.box('cat',-29.0,-13.6,15.4,27.1,4.3,5.6,top='beton'); N.box('abu',-29.1,-13.5,15.3,27.2,5.6,5.7)
for i in range(5):
    x=-28.7+i*3.0; isitoko(N,x+.3,x+2.75,15.5,.18,3.1,-1,(1,5,3,2,1)[i]); N.box('rolbiru',x+.3,x+2.75,15.40,15.5,2.84,3.1); N.box('cat',x-.12,x+.18,13.7,14.05,.16,3.45)
N.box('cat',-14.0,-13.65,13.7,14.05,.16,3.45); toren(N,-26,24,5.6); [N.box('kayutua',x0_,x0_+1.3,14.6,15.0,.5,.56) for x0_ in (-28.4,)]
geser(q0,.6,6.2)
def rumahkrem(cx,cy):
    N.box('kremtua',cx-6.5,cx+6.5,cy-4,cy+4,0,3.0); N.box('hijaut',cx-6.55,cx+6.55,cy-4.04,cy+4.04,0,.5); pel(N,'gabu',cx,cy,13,8,3.0,1.9,'x',.9,'kremtua'); N.box('kremtua',cx-6.2,cx-2.6,cy-6.2,cy-4,0,2.7); pel(N,'gabu',cx-4.4,cy-5,3.6,2.6,2.7,1.0,'y',.6,'kremtua')
    [jdl(N,cx+q,cx+q+1.5,cy-4,.95,2.3,-1,'kayutua') for q in (-1.6,1.4,4.2)]; jdl(N,cx-5.4,cx-3.4,cy-6.2,.9,2.3,-1,'hijaut',3); jdx(N,cx+6.5,cy-1,cy+.6,.95,2.3,1,'kayutua'); N.box('batu',cx-8,cx+7.5,cy-8.4,cy-8.15,0,.45)
rumahkrem(-34.4,25); q0=tanda()
N.box('marun',-66,-61,9,14,0,2.6); pel(N,'gmerah',-63.5,11.5,5,5,2.6,1.6,'x',.9,'marun'); jdl(N,-65.3,-63.6,9,.9,2.1,-1); N.box('kayutua',-63,-62,8.93,9,.1,2.1); N.box('gmerah',-66.4,-60.6,7,9,2.35,2.45); [cap(N,'kayutua',(x,7.2,0),(x,7.2,2.4),.05,.05,6) for x in (-66,-63.5,-61)]
cap(N,'besi',(-58.6,6.9,0),(-58.6,6.9,3.2),.05,.05,8)
def bulat(b,x,y,z,r_,s_,m_='papant'):   # papan kopi bundar menghadap arah jalan (sumbu x)
    for k_ in (-1,1):
        V=[(x+k_*.07,y+r_*math.cos(i*math.pi/14),z+r_*math.sin(i*math.pi/14)) for i in range(28)]; U=[((.5+.5*math.cos(i*math.pi/14)*k_,.5+.5*math.sin(i*math.pi/14)) if m_!='papant' else (.875+.052*math.cos(i*math.pi/14)*k_,.125+.105*math.sin(i*math.pi/14))) for i in range(28)]; b.add(m_,V,[tuple(range(28))] if k_>0 else [tuple(range(28))[::-1]],[U] if k_>0 else [U[::-1]])
    for i in range(28): a_,c_=[(y+r_*math.cos(q*math.pi/14),z+r_*math.sin(q*math.pi/14)) for q in (i,i+1)]; b.quad('besi',(x-.07,*a_),(x+.07,*a_),(x+.07,*c_),(x-.07,*c_))
bulat(N,-58.6,6.9,3.75,.6,1)
geser(q0,19.0,2.2)
# ---- KANAN DEALER: kios hitam, papan bundar, rumah atap merah karat, warung
# kios hitam + kedai: lihat kedai.py
N.box('kremtua',19.5,33.5,17,26,0,3.3); pel(N,'gkarat',26.5,21.5,14,9,3.3,2.0,'x',.9,'kremtua'); [jdl(N,x,x+1.5,17,.95,2.3,-1) for x in (21,24,30)]; N.box('kayutua',27.4,28.4,16.93,17,.05,2.15)
N.box('kayutua',26.5,31.5,10.45,12,.1,2.5); isitoko(N,26.55,31.45,8.6,.12,2.45,-1,1,1.8); N.box('kayutua',26.5,31.5,8.55,8.62,2.3,2.55); N.box('sengb',26,32,7.4,12.4,2.6,2.68); [cap(N,'kayutua',(x,7.7,0),(x,7.7,2.6),.05,.05,6) for x in (26.3,31.7)]; N.box('kayutua',26.8,31.2,8.0,8.5,.8,.88)
N.box('lis',38,47,10,16,0,3.6); pel(N,'gmerah',42.5,13,9,6,3.6,1.4,'x',.7,'cat'); jdl(N,39,42,10,.8,2.6,-1,'putihcat',3); jdl(N,43,46,10,.8,2.6,-1,'putihcat',3)
# ---- SEBERANG: rumah kuning-hijau atap genteng merah, berteras
q0=tanda(); hx,hy=-15.6,-20; N.box('gading',hx-4.6,hx+4.6,hy-4,hy+4,.15,3.2); N.box('besi',hx-4.64,hx+4.64,hy-4.04,hy+4.04,0,.55); N.box('beton2',hx-5.4,hx+5.4,hy+4,hy+6.4,0,.18)
lim(N,'gmerah',hx,hy,9.2,8,3.3,2.5,.9); N.box('gading',hx-1.7,hx+1.7,hy+4,hy+5.6,2.7,3.25); lim(N,'gmerah',hx,hy+4.0,3.4,3.3,3.12,1.15,.55)
for x in (hx-1.6,hx+1.6): N.box('persik',x-.2,x+.2,hy+5.2,hy+5.6,.18,2.75); N.box('batu',x-.27,x+.27,hy+5.13,hy+5.67,.18,.9)
N.box('kayutua',hx-.5,hx+.5,hy+3.9,hy+4.06,.18,2.3)
for x in (hx-3.6,hx+2.2): jdl(N,x,x+1.4,hy+4,1.0,2.6,1,'putihcat',2); N.box('batu',x-.3,x+1.7,hy+4,hy+4.09,.15,.85); N.box('marun',x-.22,x+1.62,hy+4,hy+4.05,.86,2.78)
for s_ in (-1,1): jdx(N,hx+s_*4.6,hy-1,hy+.4,1,2.4,s_)
geser(q0,-1.5,2.2)
# toko kecantikan: atap datar berlis merah, papan pink
N.box('cat',-6.2,2.2,-25,-17.4,.1,3.7,top='beton'); N.box('lis',-6.9,2.9,-25.2,-15.9,3.62,3.95,top='beton'); N.box('besi',-6.95,2.95,-25.2,-15.85,3.55,3.64); pn(N,-5.9,1.9,-17.36,2.65,3.5,0,1); N.box('marun',-5.6,1.6,-17.4,-17.34,.15,2.55)
for k in range(4): jdl(N,-5.4+k*1.75,-3.9+k*1.75,-17.34,.3,2.4,1,'besi',2)
for x in (-6.5,2.5): N.box('cat',x-.13,x+.13,-16.2,-15.95,0,3.6)
toren(N,-4.4,-23,3.95,'rolbiru')
# gedung pelana persik, atap seng biru kehijauan, teras bertiang
N.box('persik',5.6,17.2,-36,-19.6,0,3.8); pel(N,'sengb',11.4,-27.8,11.6,16.4,3.8,3.6,'y',.9,'persik'); N.box('kayutua',4.9,17.9,-19.7,-16.6,3.35,3.75); N.box('beton2',5.2,17.6,-19.6,-16.6,0,.22)
for x in (5.7,8.5,14.2,17.0): N.box('persik',x-.18,x+.18,-17.1,-16.75,.2,3.4)
for x in (6.2,9.2,12.2,14.6): jdl(N,x,x+2.2,-19.6,.35,2.8,1,'besi',2)
pn(N,8.6,14.2,-19.52,4.1,5.5,2,1); pn(N,14.7,16.8,-16.55,2.2,3.3,3,1,0,.25); jdx(N,5.6,-30,-28.4,1,2.3,-1); jdx(N,5.6,-25,-23.4,1,2.3,-1)
for x in (18.2,23.4): cap(N,'putihcat',(x,-13.2,0),(x,-13.2,3.3),.05,.05,8); cap(N,'putihcat',(x,-17,0),(x,-17,3.3),.05,.05,8)
N.box('putihcat',18.1,23.5,-17.1,-13.1,3.28,3.36); pn(N,18.4,20.8,-13.1,2.3,3.2,3,1,.25,.5); pn(N,20.9,23.3,-13.1,2.3,3.2,3,1,.5,.75)
# deretan lanjut ke kanan: rumah atap karat, gedung abu dua lantai, warung atap cokelat
N.box('kremtua',19,30,-33,-22,0,4.4); pel(N,'gkarat',24.5,-27.5,11,11,4.4,2.2,'x',.7,'kremtua'); jdl(N,20.5,23.5,-22,.6,2.7,1,'besi',3); jdl(N,25.5,28.5,-22,.6,2.7,1,'besi',3)
N.box('abu',32,48,-32,-19,0,7.0,top='beton'); N.box('beton',31.7,48.3,-32.2,-18.0,3.4,3.7); N.box('beton',31.7,48.3,-32.2,-18.6,6.9,7.25); [jdl(N,x,x+2.2,-19,z,z+1.6,1,'putihcat',2) for x in (33,36.8,40.6,44.4) for z in (.9,4.5)]; toren(N,44,-28,7.25)
for i in range(3): x=52+i*9; N.box('kremtua' if i%2 else 'oranyetua',x,x+8,-20,-14,0,2.8); pel(N,'gcokelat',x+4,-17,8,6,2.8,1.5,'x',.8,'kremtua'); jdl(N,x+.8,x+3.4,-14,.4,2.3,1,'kayutua',3); jdl(N,x+4.4,x+7.2,-14,.4,2.3,1,'kayutua',3)
N.box('beton2',24,50,-12.2,-12,0,.7)
q0=tanda()
# ke kiri: rumah putih atap abu di belakang jalan masuk, bengkel ban, tembok oranye, gedung 3 lantai pink-krem
N.box('cat',-33.5,-24.5,-31,-23.5,0,3.2); lim(N,'gabu',-29,-27.2,9,7.5,3.25,1.9,.9); jdl(N,-32,-30,-23.5,1,2.3,1); jdl(N,-28,-26,-23.5,1,2.3,1); jdx(N,-24.5,-28,-26.6,1,2.3,1)
geser(q0,-5,0); q0=tanda()
N.box('kremtua',-46,-31,-25,-21.4,0,3.9); N.box('kremtua',-46,-31,-21.4,-19.5,3.0,3.9); [N.box('kremtua',a_,c_,-21.4,-19.5,0,3.0) for a_,c_ in ((-46,-45.4),(-42.2,-41.6),(-38.4,-37.8),(-34.6,-31))]; N.box('besi',-46.4,-30.6,-25.2,-14.6,3.75,3.9); N.box('kremtua',-34.2,-30.9,-19.6,-19.4,0,3.7); [cap(N,'besi',(x,-14.8,0),(x,-14.8,3.8),.05,.05,6) for x in (-46,-41,-36,-31)]
pn(N,-45.6,-35.4,-14.55,3.95,5.0,1,1); [N.box('besi',-34+k*.16,-33.96+k*.16,-19.38,-19.3,.1,3.3) for k in range(19)]; [isitoko(N,x,x+3.2,-19.5,.1,3.0,1,4,1.8) for x in (-45.4,-41.6,-37.8)]
N.box('marun',-31.8,-29.6,-16.6,-14.6,0,2.2); N.box('marun',-32,-29.4,-16.8,-14.3,2.2,2.3)
for x,y,z in ((-36,-14.2,.3),(-37,-14.2,.3),(-38,-14.2,.3),(-36.5,-14.2,.88),(-37.5,-14.2,.88),(-48,-13.3,.3),(-49,-13.3,.3),(-50,-13.3,.3),(-48.5,-13.3,.88),(-49.5,-13.3,.88)): ban(N,x,y,z)
geser(q0,0,3.6)
for x,u in ((-33.6,0),(-38.4,.5)): cap(N,'besi',(x,-8.2,0),(x,-8.2,1.9),.03,.03,6); cap(N,'besi',(x+1.6,-8.2,0),(x+1.6,-8.2,1.9),.03,.03,6); pn(N,x-.1,x+1.7,-8.15,.8,1.9,3,1,.25 if u==0 else .5,.5 if u==0 else .75)
q0=tanda(); N.box('oranyetua',-64,-46.6,-20,-14,0,3.1,top='beton'); N.box('beton',-64.3,-46.3,-20.2,-13.2,3.1,3.3); jdl(N,-51.5,-48,-14,.9,2.4,1,'besi',4); jdl(N,-57.5,-54,-14,.3,2.5,1,'besi',4); jdl(N,-62.5,-59.5,-14,.9,2.4,1,'besi',3)
geser(q0,0,3.6); q0=tanda()
gx0,gx1,gy0,gy1=-60,-46.5,-48,-25; N.box('pinkpucat',gx0,gx1,gy0,gy1,0,10.8,top='beton'); N.box('abu',gx0-.1,gx1+.1,gy0-.1,gy1+.1,10.8,10.95)
for z in (3.6,7.1): N.box('oranyetua',gx0-.04,gx1+.06,gy0-.05,gy1+.06,z,z+.32)
for y in (-48,-41,-34,-25.4): N.box('oranyetua',gx1,gx1+.08,y,y+.38,0,10.8)
for y in (-46,-44.4,-39,-37.4,-32,-30.4,-28.4): [N.box('besi',gx1,gx1+.05,y,y+.42,z,z+.42) for z in (5.6,9.2)]
for x in (gx0,-53.4,gx1-.38): N.box('oranyetua',x,x+.38,gy1,gy1+.08,0,10.8)
for x in (-58.6,-51.4):
    for z in (1.0,4.7,8.2): N.box('kayutua',x,x+2.8,gy1,gy1+.07,z,z+1.7); [N.box('oranyetua',x,x+2.8,gy1,gy1+.13,z+k*.34,z+k*.34+.06) for k in range(6)]
toren(N,-49,-44,10.9); toren(N,-51,-44,10.9)
for dx in (-.35,.35): [cap(N,'abu',(-57+dx,-30+dy,10.8),(-57+dx*.5,-30+dy*.5,15.2),.04,.03,5) for dy in (-.35,.35)]
for z in (13.4,14.3): [N.box('putihcat',-57+.55*math.cos(a_)-.1,-57+.55*math.cos(a_)+.1,-30+.55*math.sin(a_)-.1,-30+.55*math.sin(a_)+.1,z,z+.75) for a_ in (0,1.57,3.14,4.71)]
geser(q0,-11.5,7.4)
# halaman & bahu jalan rapi
for a in ((-6.8,17.8,-16.6,-5.9),(-27.2,-22.6,-24,-5.8),(-47,-29.5,-11,-5.9)): N.box('beton2',*a[:2],*a[2:],-.2,.09)
N.box('kerikil',-19.5,-10.4,-14,-5.8,-.2,.07); N.box('kerikil',18,50,-12,-5.8,-.2,.07); N.box('kerikil',17.8,48,3.9,8,-.2,.10); N.box('kerikil',-64,-47,-10.6,-5.8,-.2,.08); N.box('beton2',14,18.4,3.9,7,-.2,.12)
for i in range(4): N.box('kayutua',-70,-29,4.55+i*.14,4.66+i*.14,-.1,.14)
def rumah(cx,cy,w,d,h,c,rc,hadap=-1,hr=2.0,m='wall'):
    N.box(m,cx-w/2,cx+w/2,cy-d/2,cy+d/2,-.1,h,c); N.hip(cx,cy,w,d,h,hr,0,rc,.8); s=hadap
    for s_ in (-1,1):
        y=cy+s_*d/2
        for x in (cx-w*.32,cx+w*.32): N.box('putihcat',x-.75,x+.75,*sorted((y,y+s_*.06)),.8,2.3); N.box('kaca2',x-.65,x+.65,*sorted((y,y+s_*.10)),.9,2.2)
        xx=cx+s_*w/2; N.box('putihcat',*sorted((xx,xx+s_*.06)),cy-.8,cy+.8,.9,2.3); N.box('kaca2',*sorted((xx,xx+s_*.1)),cy-.7,cy+.7,1,2.2)
    y=cy+s*d/2; N.box('kayutua',cx-.45,cx+.45,*sorted((y,y+s*.09)),.1,2.2)
