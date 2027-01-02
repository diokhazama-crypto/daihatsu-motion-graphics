"""Jalur kamera Kawasan Kandilo: satu gerakan halus jembatan -> MTQ -> bundaran -> Kandilo Plaza -> Masjid Agung. kamera(t) -> (posisi, sasaran, lensa)"""
import numpy as np
LAMA=84.
# detik, posisi kamera, titik yang dilihat, lensa
T=[(0,(-512,-322,5.5),(-570,-322,13),21),(6,(-505,-298,13),(-560,-284,11),21),(12,(-480,-258,17),(-505,-190,6),21),(18,(-430,-218,15),(-412,-158,7),21),(23,(-408,-188,13),(-413,-130,7),21),(28,(-414,-140,20),(-414,-62,4),21),
 (33,(-415,-98,18),(-402,-15,6),21),(37,(-413,-64,13),(-397,-6,7),21),(41,(-392,-31,10),(-346,-1,7),21),(45.5,(-340,-12.5,8.3),(-285,-3,6.5),21),(50,(-272,-16,11),(-200,-10,10),21),(54.5,(-208,-18.5,11.5),(-146,-10,8.5),21),(59,(-160,-26,15),(-112,-8,9),21),(62.5,(-127,-38,25),(-40,2,13),21),(66,(-102,-56,34),(-10,0,14),21.5),(70,(-78,-96,37),(-4,0,13),21),(74,(-42,-130,37),(-1,0,13),21),(77.3,(-10,-160,45),(6,0,13),19),(80,(6,-176,50),(9,0,13),18),(84,(10,-182,52),(10,0,13),17.6)]      # penutup: memutar ke depan masjid, mundur sampai jalan raya kelihatan (permintaan pengguna)
_t=np.array([a[0] for a in T],float); _v=np.array([(*a[1],*a[2],a[3]) for a in T],float)
def _gr():      # kemiringan monoton per sumbu (PCHIP): halus, tidak melewati titik
    h=np.diff(_t)[:,None]; d=np.diff(_v,axis=0)/h; m=np.zeros_like(_v); w1=2*h[1:]+h[:-1]; w2=h[1:]+2*h[:-1]
    with np.errstate(divide='ignore',invalid='ignore'): k=(w1+w2)/(w1/d[:-1]+w2/d[1:])
    m[1:-1]=np.where(d[:-1]*d[1:]>0,k,0); m[0]=d[0]; m[-1]=d[-1]*.4; return m
_m=_gr()
def _mentah(t):
    t=min(LAMA,max(0.,t)); i=min(len(_t)-2,int(np.searchsorted(_t,t,'right')-1)); h=_t[i+1]-_t[i]; s=(t-_t[i])/h
    return (2*s**3-3*s*s+1)*_v[i]+(s**3-2*s*s+s)*h*_m[i]+(3*s*s-2*s**3)*_v[i+1]+(s**3-s*s)*h*_m[i+1]
# letak garis langit di layar (0 = tepi atas): awal masih tinggi supaya lengkung jembatan utuh, lalu menunduk ke jalan & keramaian
_UFUK=((0,6,12,18,28,33,45.5,59,66,74,80,84),(.53,.43,.32,.27,.25,.25,.27,.27,.28,.31,.33,.33)); _wu=np.exp(-(np.linspace(-4,4,33)/2)**2); _wu/=_wu.sum()
def kamera(t):      # dihaluskan dengan jendela Gauss +-2 detik supaya percepatan lembut
    e=np.linspace(-2,2,17); w=np.exp(-(e/.95)**2); w/=w.sum(); p=sum(q*_mentah(t+a) for a,q in zip(e,w)); d=p[3:5]-p[:2]; L=float(np.hypot(*d))
    f=sum(q*np.interp(t+a,*_UFUK) for a,q in zip(np.linspace(-4,4,33),_wu)); z=p[2]-L*(1-2*f)*18/p[6]      # kamera menunduk: garis langit di f dari atas layar
    return tuple(map(float,p[:3])),(float(p[3]),float(p[4]),float(z)),float(p[6])
if __name__=='__main__':
    P=np.array([kamera(t)[0] for t in np.arange(0,LAMA+.01,.5)]); A=np.array([np.degrees(np.arctan2(k[1][1]-k[0][1],k[1][0]-k[0][0])) for k in map(kamera,np.arange(0,LAMA+.01,.5))]); A=np.unwrap(A,period=360)
    v=np.linalg.norm(np.diff(P,axis=0),axis=1)*2; w=np.diff(A)*2; print('laju m/dtk',v.round(1)[::4],'maks',v.max().round(1)); print('putar drj/dtk',w.round(1)[::4],'maks',abs(w).max().round(1))
    Z=np.array([np.degrees(np.arctan2(k[1][2]-k[0][2],np.hypot(k[1][0]-k[0][0],k[1][1]-k[0][1]))) for k in map(kamera,np.arange(0,LAMA+.01,.5))]); g=np.diff(Z)*2; print('tunduk drj',Z.round(0)[::8],'laju maks',abs(g).max().round(1),'percepatan maks',abs(np.diff(g)*2).max().round(1))
