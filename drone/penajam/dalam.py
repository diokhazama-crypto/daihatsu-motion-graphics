# Isi showroom menurut foto dalam: keramik mengilap, latar merah DAIHATSU, meja sales, tangga, tiang, kipas, rak brosur
def keramik():
    s=M('keramik'); b=s.n("ShaderNodeBsdfPrincipled"); g=s.n("ShaderNodeNewGeometry").outputs[0]; n=s.n("ShaderNodeTexNoise"); n.inputs['Scale'].default_value=2.2; n.inputs['Detail'].default_value=5; s.l(g,n.inputs['Vector']); sn=s.n("ShaderNodeVectorMath",operation='SNAP'); sn.inputs[1].default_value=(.4,.4,9); of=s.n("ShaderNodeVectorMath",operation='SUBTRACT'); of.inputs[1].default_value=(dx0%.4,(YG+.05)%.4,0); s.l(g,of.inputs[0]); s.l(of.outputs[0],sn.inputs[0]); wn=s.n("ShaderNodeTexWhiteNoise"); s.l(sn.outputs[0],wn.inputs['Vector']); s.l(s.mixc(s.math('ADD',s.math('MULTIPLY',n.outputs[0],.65),s.math('MULTIPLY',wn.outputs[0],.35)),(.57,.552,.515),(.72,.705,.67)),b.inputs['Base Color']); b.inputs['Roughness'].default_value=.07; b.inputs['Specular IOR Level'].default_value=.7; return s.finish(b.outputs[0])
dx0,dx1=XL+.75,-1.75
MT.update(keramik=keramik(), natk=mat('natk',(.20,.18,.15),.6), latar=mat('latar',(1,1,1),.28,tex='pnj_latar',etex='pnj_latar',ealways=.02,coat=.3), dputih=halus_mat('dputih',(.86,.86,.85),(.83,.83,.82),.6,.5), dplafon=mat('dplafon',(.72,.72,.72),.8), mejak=mat('mejak',(.50,.30,.15),.35,coat=.3), krm=mat('krm',(.75,.76,.78),.15,metal=1), balok=mat('balok',(.62,.80,.84),.15,ealways=.35,ecol=(.75,.92,1)))
D=Batch(); Z=H0+.05; dx0,dx1,dyb=XL+.75,-1.75,YG+8.6; HP=F1-H0
D.box('keramik',dx0,dx1,YG+.05,YB-.3,H0,Z)
for x in np.arange(dx0+.4,dx1,.4): D.box('natk',x-.0025,x+.0025,YG+.05,YB-.3,Z,Z+.0012)
for y in np.arange(YG+.45,YB-.3,.4): D.box('natk',dx0,dx1,y-.0025,y+.0025,Z,Z+.0012)
D.box('dputih',dx0,dx0+.04,YG+.3,YB-.3,Z,F1-.05); D.box('dputih',dx1-.04,dx1,YG+.3,YB-.3,Z,F1-.05); D.box('dputih',dx0,dx1,YB-.36,YB-.3,Z,F1-.05); D.box('dplafon',dx0,dx1,YG+.3,YB-.3,F1-.07,F1-.05)
for x in (dx0+.04,dx1-.06): D.box('abu',x,x+.02,YG+.3,dyb,Z,Z+.10)
# dua tiang + balok, garis putih di lantai di antara keduanya
for y in (YG+3.3,): D.box('dputih',-7.08,-6.72,y-.18,y+.18,Z,F1-.05); D.box('abu',-7.09,-6.71,y-.19,y+.19,Z,Z+.08); D.box('putihcat',-6.725,-6.715,y-.05,y+.05,Z+1.2,Z+1.32)
D.box('dputih',-7.05,-6.75,YG+.3,dyb,F1-.40,F1-.06); D.box('putihcat',-6.99,-6.81,YG+.4,dyb-.2,Z,Z+.004)
# sekat belakang + latar merah (kiri) + latar Daifest (kanan), tangga di kedua pojok
sx0,sx1=dx0+2.1,dx1-1.36
D.box('dputih',sx0,sx1,dyb,dyb+.14,Z,F1-.06); D.box('dputih',-6.02,-5.68,dyb-.22,dyb+.02,Z,F1-.05)
D.quad('latar',(sx0+.12,dyb-.03,Z+.02),(-6.06,dyb-.03,Z+.02),(-6.06,dyb-.03,Z+2.62),(sx0+.12,dyb-.03,Z+2.62),UVF); D.box('krm',sx0+.12,-6.06,dyb-.05,dyb,Z+2.62,Z+2.65)
D.quad('latar2',(-5.56,dyb-.05,Z+.05),(sx1-.10,dyb-.05,Z+.05),(sx1-.10,dyb-.05,Z+2.62),(-5.56,dyb-.05,Z+2.62),UVF); [D.box('krm',*a) for a in ((-5.59,sx1-.07,dyb-.07,dyb,Z+2.62,Z+2.65),(-5.59,-5.56,dyb-.07,dyb,Z+.05,Z+2.62),(sx1-.10,sx1-.07,dyb-.07,dyb,Z+.05,Z+2.62))]
def tangga(a,c,rel):      # a..c lebar anak tangga, rel = sisi pegangan
    for k in range(14): D.box('putihcat',a,c,dyb-1.2+k*.27,dyb-1.2+(k+1)*.27+.02,Z,Z+(k+1)*.19); D.box('keramik',a-.01,c+.01,dyb-1.23+k*.27,dyb-.93+k*.27,Z+(k+1)*.19,Z+(k+1)*.19+.025); D.box('lismerah',a,c,dyb-1.204+k*.27,dyb-1.2+k*.27,Z+(k+1)*.19-.022,Z+(k+1)*.19)
    if rel is None: return
    for k in range(0,14,2): y=dyb-1.05+k*.27; cap(D,'besi',(rel,y,Z+(k+1)*.19),(rel,y,Z+(k+1)*.19+.88),.012,.012,6)
    for h in (.45,.88): cap(D,'besi',(rel,dyb-1.05,Z+.19+h),(rel,dyb-1.05+13*.27,Z+14*.19+h),.022,.022,8)
MT['lismerah']=mat('lismerah',(.30,.03,.04),.4)
tangga(dx0+.06,dx0+1.35,dx0+1.32); tangga(sx1+.06,dx1-.06,None)
D.box('dputih',dx0+1.45,sx0,dyb,dyb+.14,Z+2.15,F1-.06)
# spanduk besar Xenia & Terios (dinding kiri), Ayla & Sigra (dinding kanan), kolom putih di antaranya, AC
MT.update({n:mat(n,(1,1,1),.34,tex='pnj_'+n,etex='pnj_'+n,ealways=.03,spec=.35) for n in ('xenia','terios','sigra','ayla','latar2','xbanner')})
PW,PZ0,PZ1=2.88,.92,3.32; lx,rx=dx0+.07,dx1-.07
def spanduk(n,x,sg,y0,sd):
    r_=random.Random(sd); f1,f2,p1,p2=r_.uniform(2.2,3.4),r_.uniform(5,8),r_.uniform(0,6),r_.uniform(0,6); N1,N2=48,20; V=[];UV=[];F=[]
    for i in range(N1+1):
        for j in range(N2+1):
            u,v=i/N1,j/N2; w=.010*math.sin(f1*6.28*u+p1+v*1.4)+.005*math.sin(f2*6.28*u+p2-v*2)+.006*math.sin(v*9+p2); w*=(.35+.65*(1-v)); yy_=y0+PW*u if sg>0 else y0+PW*(1-u); V.append((x+sg*(.022+w),yy_,Z+PZ0+(PZ1-PZ0)*v))
    for i in range(N1):
        for j in range(N2): a=i*(N2+1)+j; F.append((a,a+N2+1,a+N2+2,a+1)); UV.append([(i/N1,j/N2),((i+1)/N1,j/N2),((i+1)/N1,(j+1)/N2),(i/N1,(j+1)/N2)])
    D.add(n,V,F,UV)
    for k in range(7): D.cyl('krm',x+sg*.03,y0+.06+k*(PW-.12)/6,.012,.012,Z+PZ1-.045,Z+PZ1-.02,10)
spanduk('xenia',lx,1,YG+.52,1); spanduk('terios',lx,1,YG+3.86,2); spanduk('ayla',rx,-1,YG+.52,3); spanduk('sigra',rx,-1,YG+3.86,4)
for x0,x1 in ((dx0,dx0+.20),(dx1-.20,dx1)): D.box('dputih',x0,x1,YG+3.46,YG+3.80,Z,F1-.05)
def bulat(m,x,y,z,r,sz=1.,n=12):
    V=[(x+r*math.sin(math.pi*i/8)*math.cos(2*math.pi*k/n),y+r*math.sin(math.pi*i/8)*math.sin(2*math.pi*k/n),z+r*sz*math.cos(math.pi*i/8)) for i in range(9) for k in range(n)]
    D.add(m,V,[(i*n+k,i*n+n+k,i*n+n+(k+1)%n,i*n+(k+1)%n) for i in range(8) for k in range(n)])
def ac(x,sg,y):
    pr=[(0,0),(.17,.03),(.215,.09),(.215,.24),(.19,.285),(0,.285)]; zz=Z+3.36
    for (a_,b_),(c_,d_) in zip(pr,pr[1:]): D.quad('acputih',(x+sg*a_,y,zz+b_),(x+sg*a_,y+.98,zz+b_),(x+sg*c_,y+.98,zz+d_),(x+sg*c_,y,zz+d_))
    for yy in (y,y+.98): D.add('acputih',[(x+sg*a_,yy,zz+b_) for a_,b_ in pr],[tuple(range(6))])
    for q_ in range(5): D.box('abu',min(x+sg*(.04+q_*.03),x+sg*(.055+q_*.03)),max(x+sg*(.04+q_*.03),x+sg*(.055+q_*.03)),y+.05,y+.93,zz+.286,zz+.289)
    D.box('lamphijau',min(x+sg*.212,x+sg*.218),max(x+sg*.212,x+sg*.218),y+.80,y+.815,zz+.12,zz+.135); D.box('abu',min(x+sg*.214,x+sg*.217),max(x+sg*.214,x+sg*.217),y+.10,y+.22,zz+.15,zz+.175)
    D.box('abu',min(x+sg*.10,x+sg*.20),max(x+sg*.10,x+sg*.20),y+.06,y+.92,zz+.012,zz+.02)
MT['lamphijau']=mat('lamphijau',(.1,.9,.3),.4,ealways=2,ecol=(.2,1,.4)); MT['acputih']=mat('acputih',(.84,.84,.81),.3,coat=.3); ac(dx0+.05,1,YG+4.3); ac(dx1-.05,-1,YG+4.6)
# balok plafon bersilang + lampu bohlam di tiap petak
for y in (YG+3.3,YG+6.6): D.box('dputih',dx0,dx1,y-.13,y+.13,F1-.385,F1-.064)
BOH=[(x,y) for x in (-9.3,-4.3) for y in (YG+1.75,YG+4.95,YG+7.55)]
for x,y in BOH: D.cyl('putihcat',x,y,.075,.055,F1-.11,F1-.07,16); D.cyl('krm',x,y,.022,.022,F1-.15,F1-.10,10); bulat('lampud',x,y,F1-.20,.055,1.2); D.add('putihcat',[(x+.075*math.cos(k*.3927),y+.075*math.sin(k*.3927),F1-.1101) for k in range(16)],[tuple(range(16))])
# karpet merah di bawah mobil
MT['karpet']=halus_mat('karpet',(.55,.018,.04),(.46,.012,.03),60,.9)
D.box('karpet',-10.78,-8.32,YG+.75,YG+5.25,Z+.001,Z+.008); D.box('karpet',-5.45,-3.05,YG+.75,YG+5.0,Z+.001,Z+.008)
# sofa merah melengkung: penampang disapu sepanjang jalur (sisi kiri jalur = tempat duduk)
MT['sofa']=halus_mat('sofa',(.40,.012,.045),(.31,.008,.032),55,.85)
def sofa(P,n=36):
    P=[Vector((*p,0)) for p in P]; L=[]
    def cr(a,b,c,d,t): return .5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)
    Q=[P[0]*2-P[1]]+P+[P[-1]*2-P[-2]]; m_=len(P)-1
    for i in range(n+1): u=i/n*m_; k=min(int(u),m_-1); L.append(cr(*Q[k:k+4],u-k))
    pr=[(0,.10),(0,.80),(.03,.86),(.10,.88),(.16,.85),(.20,.78),(.25,.48),(.29,.455),(.62,.455),(.69,.43),(.72,.38),(.70,.10)]; S_=[]
    for i,p in enumerate(L): t=(L[min(i+1,n)]-L[max(i-1,0)]).normalized(); nn=Vector((-t.y,t.x,0)); S_.append([tuple(p+nn*a+Vector((0,0,Z+b))) for a,b in pr])
    k=len(pr); V=[v for r in S_ for v in r]; D.add('sofa',V,[(i*k+j,i*k+j+1,i*k+k+j+1,i*k+k+j) for i in range(n) for j in range(k-1)])
    for r in (S_[0],S_[-1]): D.add('sofa',r,[tuple(range(k))])
    for i in (1,n//2,n-1):
        for q in (.10,.58): t=(L[min(i+1,n)]-L[i-1]).normalized(); c_=L[i]+Vector((-t.y,t.x,0))*q; D.cyl('hitamk2',c_.x,c_.y,.03,.03,Z,Z+.11,8)
sofa([(-9.15,dyb-1.75),(-10.2,dyb-1.80),(-11.05,dyb-2.25),(-11.42,dyb-3.2),(-11.45,dyb-4.3)][::1]); sofa([(-2.72,YG+.42),(-2.16,YG+.80),(-1.98,YG+1.6),(-1.98,YG+3.2)])
# layar proyektor di belakang sofa kiri
D.box('putihcat',-10.95,-9.35,dyb-1.58,dyb-1.565,Z+1.05,Z+2.55); D.box('hitamk2',-11.0,-9.3,dyb-1.60,dyb-1.54,Z+2.55,Z+2.61); D.box('hitamk2',-10.95,-9.35,dyb-1.585,dyb-1.56,Z+1.03,Z+1.055); cap(D,'hitamk2',(-10.15,dyb-1.53,Z),(-10.15,dyb-1.53,Z+2.6),.016,.016,8)
MT['rolbirux']=mat('rolbirux',(.05,.18,.45),.4)
# meja, kursi, komputer
def kursi(x,y,a):
    c,q=math.cos(a),math.sin(a); f=lambda u,v,z:(x+u*c-v*q,y+u*q+v*c,Z+z)     # menghadap +u
    D.obox('hitamk2',*f(0,0,0)[:2],.46,.48,Z+.43,Z+.50,a); D.obox('hitamk2',*f(-.24,0,0)[:2],.06,.46,Z+.52,Z+.98,a)
    for s_ in (-.25,.25):
        P=[f(-.24,s_,.62),f(.22,s_,.62),f(.26,s_,.03),f(-.26,s_,.03)]
        for p_,r_ in zip(P,P[1:]): cap(D,'besi',p_,r_,.016,.016,6)
MT['hitamk2']=mat('hitamk2',(.022,.022,.026),.6)
def meja(cx):
    y=dyb-1.55; D.box('mejak',cx-.75,cx+.75,y-.36,y+.36,Z+.71,Z+.75); D.box('mejak',cx-.72,cx+.72,y-.30,y-.27,Z+.12,Z+.71); [D.box('mejak',x,x+.04,y-.34,y+.34,Z,Z+.71) for x in (cx-.74,cx+.70)]
    D.box('hitamk2',cx+.12,cx+.62,y+.02,y+.05,Z+.88,Z+1.18); D.box('hitamk2',cx+.33,cx+.41,y+.03,y+.06,Z+.75,Z+.9); D.box('putihcat',cx-.45,cx-.15,y-.22,y+.0,Z+.75,Z+.765)
    kursi(cx-.22,y+.80,-math.pi/2); D.box('hitamk2',cx-.42,cx-.04,y+.10,y+.22,Z+.75,Z+.768); D.box('hitamk2',cx+.02,cx+.07,y+.12,y+.20,Z+.75,Z+.775); kursi(cx-.60,y-.80,math.pi/2-.22); kursi(cx+.46,y-.82,math.pi/2+.18)
meja(-6.75)
def kursi2(x,y,a,m):      # kursi tamu: busa membulat, rangka krom melengkung
    c,q=math.cos(a),math.sin(a); f=lambda u,v,z:(x+u*c-v*q,y+u*q+v*c,Z+z)
    for u0,u1,z0,z1 in ((-.22,.24,.43,.50),): 
        for d_,h_ in ((0,0),(.018,.018)): D.obox(m,*f((u0+u1)/2,0,0)[:2],u1-u0-d_*2,.48-d_*2,Z+z0-h_,Z+z1+h_,a)
    B=[(-.20,.56),(-.235,.72),(-.27,.90),(-.29,1.0)]
    for w_,t_ in ((.44,0),(.40,.02)):
        F_=[f(u+.035+t_,s_*w_/2,z) for u,z in B for s_ in (-1,1)]; R_=[f(u-.035-t_,s_*w_/2,z) for u,z in B for s_ in (-1,1)]; D.add(m,F_+R_,[(i,i+1,i+3,i+2) for i in (0,2,4)]+[(8+i,10+i,11+i,9+i) for i in (0,2,4)]+[(i,i+2,i+10,i+8) for i in (0,2,4)]+[(i+1,i+9,i+11,i+3) for i in (0,2,4)]+[(6,7,15,14),(0,8,9,1)])
    for s_ in (-.26,.26):
        P=[f(-.25,s_,.80),f(-.20,s_,.68),f(.16,s_,.66),f(.24,s_,.60),f(.27,s_,.10),f(.22,s_,.025),f(-.26,s_,.025)]
        for p_,r_ in zip(P,P[1:]): cap(D,'krm',p_,r_,.013,.013,8)
    cap(D,'krm',f(-.26,-.26,.025),f(-.26,.26,.025),.013,.013,8); cap(D,'krm',f(.24,-.26,.40),f(.24,.26,.40),.011,.011,6); cap(D,'krm',f(-.2,-.26,.68),f(-.2,.26,.68),.011,.011,6)
MT.update(kmerah=halus_mat('kmerah',(.66,.03,.03),(.56,.02,.025),50,.8), khitam=halus_mat('khitam',(.02,.02,.024),(.03,.03,.034),50,.8), kayut=mat('kayut',(.62,.48,.32),.3,coat=.4), mputih=mat('mputih',(.80,.80,.80),.2,coat=.6), antra=mat('antra',(.075,.085,.095),.35,coat=.3), abum=mat('abum',(.42,.43,.44),.35,coat=.3), galon=mat('galon',(.05,.20,.50),.08,coat=1))
def mejab(x,y,r,m): D.cyl(m,x,y,r-.012,r,Z+.715,Z+.735,48); D.cyl(m,x,y,r,r-.008,Z+.735,Z+.75,48); D.cyl('krm',x,y,.035,.035,Z+.03,Z+.715,16); D.cyl('krm',x,y,.27,.24,Z,Z+.03,32)
mejab(-8.05,YG+5.55,.50,'kayut'); kursi2(-8.70,YG+5.95,-.5,'kmerah'); kursi2(-7.55,YG+6.25,-2.1,'kmerah')
mejab(-2.62,YG+5.15,.50,'mputih'); kursi2(-2.55,YG+5.95,-math.pi/2,'khitam'); kursi2(-2.60,YG+4.32,math.pi/2,'khitam')
D.cyl('botol',-2.72,YG+5.10,.03,.03,Z+.75,Z+.93,14); D.cyl('putihcat',-2.50,YG+5.05,.028,.036,Z+.75,Z+.84,14); MT['botol']=mat('botol',(.35,.62,.42),.05,coat=1)
# meja resepsionis abu dengan muka melengkung
rx0,rx1,ry=-9.05,-7.55,dyb-1.02; N_=14; yy=lambda x:ry-.18*math.sin(math.pi*(x-rx0)/(rx1-rx0))
for i in range(N_):
    a_,b_=rx0+(rx1-rx0)*i/N_,rx0+(rx1-rx0)*(i+1)/N_; p_,q_=yy(a_),yy(b_)
    D.quad('antra',(a_,p_,Z+.08),(b_,q_,Z+.08),(b_,q_,Z+1.0),(a_,p_,Z+1.0)); D.quad('abum',(a_,p_-.004,Z+.62),(b_,q_-.004,Z+.62),(b_,q_-.004,Z+.66),(a_,p_-.004,Z+.66))
    D.quad('abum',(a_,p_-.05,Z+1.045),(b_,q_-.05,Z+1.045),(b_,ry+.36,Z+1.045),(a_,ry+.36,Z+1.045)); D.quad('abum',(a_,p_-.05,Z+1.0),(b_,q_-.05,Z+1.0),(b_,q_-.05,Z+1.045),(a_,p_-.05,Z+1.045)); D.quad('krm',(a_,p_+.02,Z),(b_,q_+.02,Z),(b_,q_+.02,Z+.08),(a_,p_+.02,Z+.08))
for x in (rx0,rx1): D.box('abum',x-.02,x+.02,ry-.01,ry+.36,Z,Z+1.045)
D.box('hitamk2',-8.75,-8.25,ry+.12,ry+.15,Z+1.12,Z+1.42); D.box('hitamk2',-8.54,-8.46,ry+.13,ry+.16,Z+1.045,Z+1.14); D.box('putihcat',-8.05,-7.85,ry+.05,ry+.09,Z+1.045,Z+1.30)
# X-banner selamat datang + dispenser di samping tiang
xb,yb_=-7.72,YG+3.10; D.quad('xbanner',(xb-.36,yb_-.02,Z+.10),(xb+.36,yb_-.02,Z+.10),(xb+.36,yb_+.10,Z+1.92),(xb-.36,yb_+.10,Z+1.92),UVF)
for a_,b_ in (((-.36,.10,1.92),(.36,-.02,.10)),((.36,.10,1.92),(-.36,-.02,.10))): cap(D,'hitamk2',(xb+a_[0],yb_+a_[1]+.02,Z+a_[2]),(xb+b_[0],yb_+b_[1]+.02,Z+b_[2]),.008,.008,6)
cap(D,'hitamk2',(xb,yb_+.05,Z+1.0),(xb,yb_+.42,Z),.008,.008,6); [cap(D,'hitamk2',(xb+q,yb_-.02,Z+.10),(xb+q*1.12,yb_-.10,Z),.008,.008,6) for q in (-.36,.36)]
QX,QY=-5.85,dyb-.235      # dispenser merapat ke kolom belakang, tidak menghalangi kamera
D.box('mputih',QX-.16,QX+.16,QY-0.320,QY-0.000,Z+.02,Z+.98); D.box('abu',QX-.14,QX+.14,QY-0.325,QY-0.320,Z+.60,Z+.86); D.box('krm',QX-.09,QX-.06,QY-0.360,QY-0.320,Z+.76,Z+.80); D.box('lis',QX+.04,QX+.07,QY-0.360,QY-0.320,Z+.76,Z+.80); D.cyl('galon',QX,QY-0.160,.05,.135,Z+.98,Z+1.06,24); [D.cyl('galon',QX,QY-0.160,.135-(.008 if i%2 else 0),.135-(0 if i%2 else .008),Z+1.06+i*.04,Z+1.10+i*.04,24) for i in range(8)]; D.cyl('galon',QX,QY-0.160,.135,.10,Z+1.38,Z+1.42,24)
# perlengkapan kecil: stopkontak, saklar, pengumuman, brosur, berkas, tanaman (posisi & isi berbeda)
def tempel(m,x,y,z,w,h): D.box(m,x-w/2,x+w/2,y-.008,y,z,z+h)
yt=YG+3.12
tempel('putihcat',-6.90,yt-.001,Z+1.30,.085,.085); D.box('abu',-6.925,-6.875,yt-.012,yt-.008,Z+1.32,Z+1.365); tempel('putihcat',-6.96,yt-.001,Z+1.62,.15,.21); tempel('rolbirux',-6.96,yt-.010,Z+1.77,.13,.045); [tempel('abu',-6.96+(.01 if k%2 else 0),yt-.010,Z+1.64+k*.022,.10+(.02 if k%3 else 0),.006) for k in range(5)]
tempel('galon',-6.80,yt-.001,Z+1.58,.12,.17); tempel('kuningx',-6.80,yt-.010,Z+1.68,.10,.05)
for x,z,w in ((-5.96,1.62,.10),(-5.78,1.62,.08)): tempel('putihcat',x,dyb-.22,Z+z,w,.08)
MT['kuningx']=mat('kuningx',(.90,.60,.04),.4)
rb=random.Random(9)
for x,n_,m_ in ((-8.95,9,'putihcat'),(-7.72,5,'rolbirux')): [D.obox(m_ if k%3 else 'putihcat',x+.03,ry+.12,.15,.21,Z+1.046+k*.004,Z+1.0496+k*.004,rb.uniform(-.12,.12)) for k in range(n_)]
D.cyl('hitamk2',-6.30,dyb-1.62,.035,.04,Z+.75,Z+.85,16); [cap(D,('lis','rolbirux','hitamk2')[k%3],(-6.30+rb.uniform(-.015,.015),dyb-1.62,Z+.78),(-6.30+rb.uniform(-.04,.04),dyb-1.62+rb.uniform(-.03,.03),Z+.93),.004,.004,6) for k in range(5)]
[D.obox('putihcat' if k%2 else 'kuningx',-7.22,dyb-1.65,.22,.30,Z+.7505+k*.006,Z+.756+k*.006,rb.uniform(-.2,.2)) for k in range(6)]
D.quad('lis',(-8.2,YG+5.45,Z+.752),(-8.0,YG+5.40,Z+.752),(-7.94,YG+5.68,Z+.752),(-8.14,YG+5.73,Z+.752)); D.quad('rolbirux',(-8.05,YG+5.35,Z+.753),(-7.86,YG+5.42,Z+.753),(-7.95,YG+5.68,Z+.753),(-8.14,YG+5.61,Z+.753))
# lampu di ujung atas kedua tangga: plafon tangga + lampu bulat, supaya tidak gelap
TGL=[(dx0+.70,dyb+1.75),((sx1+dx1)/2,dyb+1.75)]
for x,y in TGL: D.cyl('putihcat',x,y,.10,.08,F1-.13,F1-.07,20); bulat('lampud',x,y,F1-.19,.085,1.0)
D.build('dalam',True,('xenia','terios','ayla','sigra','alum','besi','sofa','krm','galon','lampud','mputih','acputih'))
put_car(-9.55,YG+3.0,-math.pi/2+.06,Z+.008,'rocky',(.88,.89,.90)); put_car(-4.25,YG+2.9,-math.pi/2-.05,Z+.008,'ayla',(.50,.006,.016)); hidup('cs',-6.97,dyb-1.55+.77,Z,0,'layani'); hidup('p6',-7.95,YG+1.35,Z,1.4,'dengar'); hidup('w3',-6.75,YG+1.45,Z,-1.5,'bicara'); hidup('w4',-3.02,YG+3.62,Z,-.45,'sambut')
for x in (-9.3,-4.2):
    d=bpy.data.lights.new('dl','AREA'); d.shape='RECTANGLE'; d.size,d.size_y=3.6,2.4; d.energy=75; d.color=(1,.97,.93); q=bpy.data.objects.new('dl',d); q.location=(x,dyb-2.0,F1-.18); q.visible_camera=False; COL.objects.link(q)
    q.data.energy=120
for x,y in BOH:
    d=bpy.data.lights.new('bh','POINT'); d.energy=26; d.shadow_soft_size=.06; d.color=(1,.95,.87); q=bpy.data.objects.new('bh',d); q.location=(x,y,F1-.34); q.visible_camera=False; COL.objects.link(q)
# sorot ke tiap mobil + sorot ke latar merah
for x,y,tx,ty,en in ((-8.6,YG+.9,-9.5,YG+2.9,170),(-5.0,YG+.9,-4.0,YG+2.9,170),(-8.3,dyb-1.7,-8.3,dyb,70),(-4.1,dyb-1.7,-4.1,dyb,70)):
    d=bpy.data.lights.new('sr','SPOT'); d.energy=en; d.spot_size=1.5 if en>100 else 1.7; d.spot_blend=.7; d.shadow_soft_size=.12; d.color=(1,.96,.90); q=bpy.data.objects.new('sr',d); q.location=(x,y,F1-.2); q.rotation_euler=(Vector((tx,ty,Z+(.6 if en>100 else 1.6)))-Vector(q.location)).to_track_quat('-Z','Y').to_euler(); q.visible_camera=False; q.visible_glossy=False; COL.objects.link(q)

for x,y in TGL:
    d=bpy.data.lights.new('tg','POINT'); d.energy=48; d.shadow_soft_size=.10; d.color=(1,.95,.87); q=bpy.data.objects.new('tg',d); q.location=(x,y-.15,F1-.42); q.visible_camera=False; COL.objects.link(q)
    d=bpy.data.lights.new('tg2','POINT'); d.energy=20; d.shadow_soft_size=.25; d.color=(1,.96,.90); q=bpy.data.objects.new('tg2',d); q.location=(x,dyb+.35,F1-.75); q.visible_camera=False; q.visible_glossy=False; COL.objects.link(q)
