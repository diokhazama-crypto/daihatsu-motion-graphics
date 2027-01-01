"""Bentuk tanah Gunung Boga dari data ketinggian asli. Sumbu: x = timur, y = utara (meter), z = ketinggian mdpl.
Titik 0,0 = penanda 'Take Off Paralayang Gunung Embun' di Google Maps."""
import numpy as np, math, os
from scipy.ndimage import spline_filter, map_coordinates, gaussian_filter, gaussian_filter1d, zoom
from scipy.spatial import cKDTree
_d=np.load(os.path.dirname(os.path.abspath(__file__))+'/medan.npz'); A=gaussian_filter(_d['a'].astype('f4')/4,1.0); A2=gaussian_filter(A,4.5)*1.0; B=_d['b'].astype('f4')/4; Ap,Bp=_d['ap'],_d['bp']
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((np.asarray(x,float)-a)/(b-a),0,1))
_SF={}
def _s(H,p,x,y):      # data ketinggian disaring sekali saja lalu disimpan (dulu tiap panggilan, lambat)
    c=[p[1]-np.asarray(y)/p[2],p[0]+np.asarray(x)/p[2]]
    if np.size(x)>4e6: return map_coordinates(H,c,order=1,mode='nearest')
    if id(H) not in _SF: _SF[id(H)]=spline_filter(np.pad(H,12,'edge').astype(float),3,mode='nearest')
    return map_coordinates(_SF[id(H)],[q+12 for q in c],order=3,mode='nearest',prefilter=False)
_r=np.random.default_rng(4); _N=[gaussian_filter(_r.normal(size=(512,512)),1.6,mode='wrap') for _ in range(5)]; _N=[n/n.std() for n in _N]
def derau(x,y,skala,okt=4,k=0):      # derau halus bertingkat, skala dalam meter
    o=0.; a=1.; x=np.asarray(x,float); y=np.asarray(y,float)
    for i in range(okt): q=skala/5/2**i; c,s=math.cos(i*1.1+k),math.sin(i*1.1+k); o=o+a*map_coordinates(_N[(i+k)%5],[(x*c-y*s)/q+37*i,(x*s+y*c)/q+91*k],order=1,mode='grid-wrap'); a*=.5
    return o/1.3
def asli(x,y):
    r=np.hypot(x,y); w=ss(4300,5600,r); k=ss(900,1500,r); bulat=16*np.exp(-((x+2462)**2+(y-230)**2)/300.**2); return (_s(A,Ap,x,y)*(1-k)+_s(A2,Ap,x,y)*k+bulat)*(1-w)+_s(B,Bp,x,y)*w      # bulat: puncak kubah dibulatkan sesuai foto (data satelit terlalu datar)
# jalan asli, dijiplak dari garis di Google Maps
JALAN=np.array([(300,620),(262,520),(215,420),(188,356),(217,296),(229,265),(232,243),(220,215),(182,185),(170,165),(169,112),(163,70),(134,60),(104,41),(92,22),(70,-23),(39,-47),(15,-73),(-7,-103),(-10,-169),(-15,-252),(-11,-288),(12,-348),(30,-425),(43,-475),(72,-514),(110,-580),(164,-675),(184,-717)],float)
def _halus(P,sg):
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; t=np.arange(0,d[-1],1.); Q=np.stack([np.interp(t,d,P[:,i]) for i in (0,1)],1); Q=gaussian_filter1d(Q,sg,axis=0,mode='nearest'); d=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))]; t=np.arange(0,d[-1],1.); return np.stack([np.interp(t,d,Q[:,i]) for i in (0,1)],1)
JL=_halus(JALAN,9); JZ=gaussian_filter1d(asli(*JL.T),16,mode='nearest')+.15; JK=cKDTree(JL); LJ=2.3
# sumbu pelataran: u = ke arah ujung (barat daya), v = ke kanan (sisi barat laut, menghadap kubah)
AU=np.array([-.866,-.5]); AV=np.array([-.5,.866]); P0=np.array([-24.,-13.]); ZP=250.6
uv=lambda x,y:((np.asarray(x)-P0[0])*AU[0]+(np.asarray(y)-P0[1])*AU[1],(np.asarray(x)-P0[0])*AV[0]+(np.asarray(y)-P0[1])*AV[1])
xy=lambda u,v:(P0[0]+u*AU[0]+v*AV[0],P0[1]+u*AU[1]+v*AV[1])
UP,VP,LB=27.,10.,2.6       # panjang pelataran, setengah lebar, setengah lebar jalur masuk
_u=np.arange(-170,61,1.); _za=gaussian_filter1d(asli(*xy(_u,0*_u)),10)
def zjalur(u):      # tinggi jalur masuk: rata di pelataran lalu mengikuti punggung bukit
    w=ss(-UP-26,-UP-2,u); return ZP*w+(np.interp(u,_u,_za)+.3)*(1-w)
PK=(-122.,-101.,-20.5,-6.8); ZPK=243.0      # parkiran (u0,u1,v0,v1) & tingginya
def tinggi(x,y,kasar=True):
    x=np.asarray(x,float); y=np.asarray(y,float); z=asli(x,y); r=np.hypot(x,y)
    if kasar: z=z+derau(x,y,46,4)*1.5*ss(0,300,r+60)*(1-.0*r)+derau(x,y,7,3,1)*.28*(1-ss(500,900,r))
    u,v=uv(x,y); lp=LB+(VP-LB)*ss(-UP-3.,-UP+.0,u); d=np.maximum(np.abs(v)-lp,np.maximum(u,-118-u)); w=1-ss(.9,15,d); 
    z=z*(1-w)+(zjalur(u)-.06-np.clip(d,0,9)*.10)*w
    w=1-ss(.6,6.5,np.maximum(np.maximum(PK[0]-u,u-PK[1]),np.maximum(PK[2]-v,v-PK[3]))); w=w*ss(LB+.5,LB+2.2,-v); z=z*(1-w)+ZPK*w
    q,i=JK.query(np.stack([x.ravel(),y.ravel()],1),distance_upper_bound=12); q=q.reshape(x.shape); i=np.minimum(i,len(JZ)-1).reshape(x.shape); w=1-ss(LJ+.5,LJ+6.5,np.minimum(q,99)); return z*(1-w)+(JZ[i]-.05)*w
ZA=172.     # permukaan rata-rata lautan awan
def awan(x,y):
    r=np.hypot(x,y); g=derau(x,y,900,2,2); p=1-np.abs(derau(x,y,230,4,3)); k=ss(6000,15000,r); return ZA+g*7*(1-k)+(p-.3)*13*(1-.7*k)+derau(x,y,42,3,1)*1.7*(1-ss(1500,3500,r))
