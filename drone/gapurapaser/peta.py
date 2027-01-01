"""Peta ruas Gapura Tana Paser -> Tugu Jam, dijiplak dari citra satelit (titik nol = gapura, x timur, y utara, meter)."""
import os,numpy as np
D2=os.path.dirname(os.path.abspath(__file__)); _m=np.load(D2+'/medan.npz'); HX,HY,KL=_m['hx'].astype(float),_m['hy'].astype(float),_m['K']
# sumbu jalan: utara gapura (satu jalur lebar) lalu dua jalur bermedian sampai lewat tugu
JL=np.array([(-60,420),(-47,300),(-40,230),(-33,150),(-26,100),(-19,65),(-12,40),(-4,16),(0,0),(9,-28),(20,-62),(31,-100),(43,-145),(54,-195),(60,-250),(65.5,-300),(71,-360),(78,-420),(84,-480),(89,-520),(96,-556),(106,-582),(119,-604),(142,-641),(158,-681),(167,-721),(175,-761),(182,-801),(190,-841),(197,-901),(203,-961),(208,-1021),(214,-1101),(219,-1181),(230,-1330),(246,-1500)],float)
def _hal(P,it=3):
    for _ in range(it): Q=np.empty((2*len(P)-2,2)); Q[0::2]=P[:-1]*.75+P[1:]*.25; Q[1::2]=P[:-1]*.25+P[1:]*.75; P=np.vstack([P[:1],Q,P[-1:]])
    return P
_p=_hal(JL); _d=np.r_[0,np.cumsum(np.hypot(*np.diff(_p,axis=0).T))]; _s=np.arange(0,_d[-1],1.); JX=np.interp(_s,_d,_p[:,0]); JY=np.interp(_s,_d,_p[:,1]); S0=int(np.argmin(np.hypot(JX,JY)))      # s=0 di gapura
def _k(v,s): n=int(3*s); k=np.exp(-.5*(np.arange(-n,n+1)/s)**2); return np.convolve(np.pad(v,n,'edge'),k/k.sum(),'valid')
_TX,_TY=np.gradient(_k(JX,4)),np.gradient(_k(JY,4)); _L=np.hypot(_TX,_TY); _TX/=_L; _TY/=_L
_H=_m['H'].astype(float)
def H0(x,y):
    i=np.clip((np.asarray(x,float)+800)/10,0,len(HX)-1.001); j=np.clip((np.asarray(y,float)+2100)/10,0,len(HY)-1.001); a,b=i.astype(int),j.astype(int); u,v=i-a,j-b
    return _H[b,a]*(1-u)*(1-v)+_H[b,a+1]*u*(1-v)+_H[b+1,a]*(1-u)*v+_H[b+1,a+1]*u*v
_g=float(H0(0,0)); JZ=_k(H0(JX,JY),55)-_g; JZ-=JZ[S0]
def jalan(s,o=0.):      # titik di jalan: s meter dari gapura ke arah kota, o meter ke kiri (timur)
    i=np.clip(np.asarray(s,float)+S0,0,len(JX)-1.001); a=i.astype(int); f=i-a; q=lambda v:v[a]*(1-f)+v[a+1]*f; tx,ty=q(_TX),q(_TY); return q(JX)-ty*o,q(JY)+tx*o,q(JZ),np.arctan2(ty,tx)
_J=np.stack([JX,JY],1)[::4]
def dekat(x,y):      # jarak ke sumbu jalan, indeks
    x,y=np.atleast_1d(x),np.atleast_1d(y); best=np.full(x.shape,1e9); idx=np.zeros(x.shape,int)
    for i,(a,b) in enumerate(_J): d=np.hypot(x-a,y-b); m=d<best; best[m]=d[m]; idx[m]=i*4
    return best,idx
TUGU=(304.,-951.); SP=int(np.argmin(abs(JY+900)))-S0; ZP=float(jalan(SP)[2])-.05      # tinggi lapangan = jalan di dekatnya
WL=ZP-2.6
DANAU=[np.array([(258,-1010),(275,-1004),(300,-1007),(350,-1007),(385,-1020),(398,-1045),(400,-1100),(399,-1200),(398,-1300),(390,-1340),(290,-1340),(262,-1250),(260,-1150),(255,-1070)],float),
 np.array([(201,-798),(203,-745),(222,-720),(236,-690),(226,-660),(204,-645),(200,-628),(235,-632),(262,-652),(273,-655),(262,-615),(258,-588),(262,-500),(252,-420),(243,-350),(236,-322),(246,-322),(268,-420),(290,-440),(330,-500),(335,-560),(322,-620),(326,-690),(322,-735),(306,-770),(297,-800),(250,-802)],float),
 np.array([(684,-938),(700,-984),(745,-986),(800,-1000),(838,-990),(900,-985),(900,-925),(830,-930),(785,-934),(765,-962),(735,-962),(705,-945)],float)]      # telaga di timur kantor
def dalam(x,y,P):
    x,y=np.asarray(x,float),np.asarray(y,float); r=np.zeros(x.shape,bool); a=P; b=np.roll(P,-1,0)
    for (x0,y0),(x1,y1) in zip(a,b): c=((y0>y)!=(y1>y)); r^=c&(x<(x1-x0)*(y-y0)/((y1-y0) or 1e-9)+x0)
    return r
def jtepi(x,y,P):
    x,y=np.asarray(x,float),np.asarray(y,float); best=np.full(x.shape,1e9)
    for (x0,y0),(x1,y1) in zip(P,np.roll(P,-1,0)): u=np.clip(((x-x0)*(x1-x0)+(y-y0)*(y1-y0))/((x1-x0)**2+(y1-y0)**2),0,1); best=np.minimum(best,np.hypot(x-x0-u*(x1-x0),y-y0-u*(y1-y0)))
    return best
ss=lambda a,b,v:(lambda u:u*u*(3-2*u))(np.clip((v-a)/(b-a),0,1))
def kotak(x,y,x0,x1,y0,y1): return np.maximum(np.maximum(x0-x,x-x1),np.maximum(y0-y,y-y1))      # jarak ke persegi (negatif = di dalam)
RATA=[(205,436,-992,-797,ZP),(436,640,-1010,-800,ZP+.3),(436,790,-1560,-1010,ZP+.3)]      # lapangan tugu, perkantoran
ZTM=float(jalan(188)[2]); RATA.append((0,43,-244,-184,ZTM)); RATA.append((66,84,-212,-192,ZTM))      # terminal & Indomaret rata dengan jalan
STAD=(-24.,-622.); ZS=float(H0(*STAD))-_g; RATA.append((-140,128,-772,-490,ZS))
ZSP=float(jalan(-62)[2]); RATA.append((-10,46,48,92,ZSP-.38))      # halaman SPBU Km 7 rata dengan jalan
def tinggi(x,y):
    x,y=np.atleast_1d(np.asarray(x,float)),np.atleast_1d(np.asarray(y,float)); z=np.maximum(H0(x,y)-_g,WL+.5)
    for x0,x1,y0,y1,zz in RATA: z=z+(zz-z)*(1-ss(0,26,kotak(x,y,x0,x1,y0,y1)))
    d,i=dekat(x,y); z=z+(JZ[i]-z)*(1-ss(10,36,d))
    for P in DANAU:
        t=jtepi(x,y,P); m=dalam(x,y,P); z=np.where(m,np.minimum(z,WL-.3-1.2*ss(0,8,t)),np.where(t<9,np.minimum(z,WL+.15+(np.maximum(z,WL)-WL)*ss(0,9,t)),z))
    return z
def kelas(x,y):      # 0 terbuka, 1 semak, 2 hutan
    i=((np.asarray(x,float)+260)/4).astype(int); j=((130-np.asarray(y,float))/4).astype(int); ok=(i>=0)&(j>=0)&(i<KL.shape[1])&(j<KL.shape[0]-22); k=np.where(ok,KL[np.clip(j,0,KL.shape[0]-1),np.clip(i,0,KL.shape[1]-1)],2); return np.minimum(k,2)
if __name__=='__main__':
    print('panjang gapura-tugu',int(np.argmin(np.hypot(JX-TUGU[0]+100,JY-TUGU[1])))-S0,'m; ZP',ZP,'WL',WL,'ZS',ZS); print([(s,round(float(jalan(s)[2]),1)) for s in range(-200,1200,100)])
