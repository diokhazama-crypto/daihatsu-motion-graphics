import os
# Penyesuaian kota.json untuk kawasan Jembatan Kandilo - siring - MTQ - Kandilo Plaza (diukur dari citra satelit Google Maps zoom 20, hanya angka)
import math, numpy as np
TEPI=[(-800,-510),(-740,-445),(-700,-402),(-650,-367),(-605,-332),(-584,-304),(-560,-281),(-540,-267),(-520,-256),(-500,-241.5),(-480,-231),(-450,-217),(-420,-206.5),(-400,-199.5),(-380,-190),(-363,-182.5)]      # garis tepi siring sisi kota
SUNGAI=[(-822,-640,88),(-772,-550,95),(-715,-488,97),(-672,-443,97),(-623,-402,89),(-580,-364,81),(-562,-339,82),(-518,-303,84.5),(-481,-280,84.5),(-433,-253,80),(-384,-233,76.5),(-342,-219.5,79)]
RUAS=[(-236,-132),(-268,-140.3),(-300,-149),(-350,-162),(-400,-177),(-450,-195),(-500,-213.5),(-560,-242),(-600,-257.5),(-640,-279),(-680,-308),(-740,-368),(-800,-432),(-860,-490)]      # median jalan tepi sungai
SIMPANG=[(-437,-36),(-400,-60),(-388,-50),(-391,-38),(-384,-24),(-368,-8),(-366,4),(-384,14),(-393,70),(-403,70),(-406,8),(-428,-4),(-438,-14)]      # aspal simpang bundaran: tanpa garis & trotoar
TAMAN=[(-386,-68),(-390.5,-56),(-391,-44),(-387,-35),(-379,-27),(-371,-22),(-364,-20.5),(-357,-24),(-352,-48),(-353,-56),(-361,-57),(-373,-64)]      # Taman Simpang Lima Putri Petong (batas pagar dari satelit)
JA,JB=np.array((-665.5,-130.)),np.array((-494.5,-510.))      # pangkal tanjakan kota & seberang (titik turun ke tanah)
def halus(P,st=6):
    P=np.array(P,float); Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); o=[]
    for i in range(1,len(Q)-2):
        n=max(2,int(np.linalg.norm(Q[i+1,:2]-Q[i,:2])/st))
        for t in np.arange(n)/n: o.append(.5*(2*Q[i]+(Q[i+1]-Q[i-1])*t+(2*Q[i-1]-5*Q[i]+4*Q[i+1]-Q[i+2])*t*t+(3*Q[i]-Q[i-1]-3*Q[i+1]+Q[i+2])*t**3))
    return np.array(o+[P[-1]])
def di(P,x,y):      # titik di dalam poligon
    c=False
    for (a,b),(d,e) in zip(P,P[1:]+P[:1]):
        if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a: c=not c
    return c
def jgaris(P,x,y):
    P=np.asarray(P,float)[:,:2]; a,b=P[:-1],P[1:]; e=b-a; t=np.clip(((x-a[:,0])*e[:,0]+(y-a[:,1])*e[:,1])/(e**2).sum(1),0,1); return np.hypot(x-a[:,0]-t*e[:,0],y-a[:,1]-t*e[:,1]).min()
DERET=[((-556,-64.5),(-500,-47),15,'A'),((-498,-46),(-437,-20),15,'B'),((-379.5,-74),(-360.5,-150),16,'C'),((-205,-26),(-268,-23.5),14,'D'),((-325.5,-19.5),(-344,-19),14,'D'),((-364,76),(-361,53),21,'E'),((-340,130),(-353,80),16,'G'),((-590,-238),(-512,-204.5),15,'F'),((-344,-145.5),(-242,-118),14,'G'),((-434,14),(-458,76),21,'D')]      # garis muka bangunan (kanan = jalan), kedalaman
def _petak(A,B,D): A,B=np.array(A,float),np.array(B,float); t=(B-A)/np.linalg.norm(B-A); n=np.array((t[1],-t[0])); return [tuple(p) for p in (A-t+n*4,B+t+n*4,B+t-n*(D+4),A-t-n*(D+4))]
KOSONG=[*[_petak(A,B,D) for A,B,D,_ in DERET],[(-428,8),(-370,8),(-378,85),(-436,85)],TAMAN,[(-545,-82),(-476,-40),(-430,-36),(-400,15),(-372,2),(-372,-60),(-350,-172),(-384,-196),(-500,-248),(-590,-305),(-596,-250),(-500,-205)],      # lapangan, MTQ, bundaran, siring
 [(-384,54),(-198,48),(-198,-16),(-384,-14)],[(-545,-372),(-500,-345),(-380,-285),(-365,-320),(-440,-385),(-515,-455)],[(-745,-335),(-745,-285),(-700,-285),(-692,-330)],[(-660,-340),(-606,-290),(-600,-325),(-665,-372)],[(-436,10),(-404,10),(-392,74),(-440,80)],[(-386,-22),(-352,-22),(-345,-64),(-384,-66)]]
SPUR=[(-430,34),(-409,-2)]
JKN=[(-388,2),(-390,20),(-384,40),(-378.5,60),(-372,84),(-366,103),(-359,123),(-352,145),(-343,168),(-331,193)]; JKR=[(-497,195),(-485,160),(-474,130),(-463,103),(-454,80),(-446.5,61),(-437.5,40),(-431.5,29),(-425.5,17),(-416,0)]      # median jalan kanan & kiri tugu (citra satelit)
LR=[(-401,-22),(-396,-60),(-386,-100),(-376,-140),(-367,-166)]      # jalan di sisi kanan MTQ
YU,YS=-20.6,-30.2      # sumbu jalur kiri & kanan jalan Plaza - masjid (median di tengah)
PETAK_R=[(-268,-180,-112,-56),(-172,-84,-98,-53),(-360,-320,-84,-20),(-618,-588,-252,-204),(-664,-626,-292,-252),(-179,-77,-37,30),(-184,-77,-62,-30),(-206,-180,-58,-4),(-322,-270,-62,-22)]      # lahan yang dibangun ruas.py
def ubah(K):
    s=np.array(K['sungai'][0]); k=[i for i,p in enumerate(s) if p[1]<-650 and p[0]<-700]; l=[i for i,p in enumerate(s) if p[0]>-310 and p[1]>-260]; K['sungai'][0]=[*s[:k[-1]].tolist(),*halus(SUNGAI,12).tolist(),*s[l[0]:].tolist()]
    Kj=K['jalan']; r0=np.array(Kj[0][0]); R0=halus(RUAS[::-1],10); Kj[0][0]=[*R0.tolist(),*r0[r0[:,0]>-229].tolist()]; S=np.array(SUNGAI)
    k=np.array(Kj[9][0]); Kj[9]=[[*halus(JKN,10).tolist(),*k[k[:,1]>210].tolist()],17]; k=np.array(Kj[13][0]); Kj[13]=[[*k[k[:,1]>240].tolist(),*halus(JKR,10).tolist()],10]
    k=np.array(Kj[3][0]); Kj[3]=[[[-198.5,-17.2],*k[k[:,0]<-201].tolist()],10]; k=np.array(Kj[4][0]); k=k[np.argsort(k[:,1])]; Kj[4]=[[[-184.5,-2.5],*k[k[:,1]>4].tolist()],9]; Kj.append([[*k[k[:,1]<-46].tolist(),[-184.5,-41.5]],9])      # simpang Plaza dipotong, aspalnya dicor di ruas.py
    Kj+=[[[[x,YU] for x in np.linspace(-163,-76,12).tolist()],7.2],[[[x,YS] for x in np.linspace(-163,-76,12).tolist()],7.2]]; Kj[2][0]=[[x-7.5,y] if -95<y<-18 and -90<x<-50 else [x,y] for x,y in Kj[2][0]]
    def boleh(x,y,r):
        if -670<x<-60 and any(a_-r<x<c_+r and d_-r<y<e_+r for a_,c_,d_,e_ in PETAK_R): return False
        if not(-900<x<-180 and -720<y<150): return True
        if any(di(P,x+a*r,y+b*r) for P in KOSONG for a,b in ((0,0),(1,0),(-1,0),(0,1),(0,-1))): return False
        if jgaris(JKN,x,y)<11+r or jgaris(JKR,x,y)<8+r: return False
        if x<-225 and jgaris(RUAS,x,y)<11+r: return False
        q=(np.array((x,y))-JA)@(JB-JA)/np.linalg.norm(JB-JA)**2
        if -.06<q<1.06 and jgaris([JA,JB],x,y)<12.5+r: return False
        d=np.hypot(S[:,0]-x,S[:,1]-y); return jgaris(S,x,y)>np.interp(0,[0,1],[S[d.argmin(),2]/2]*2)+r
    if os.environ.get('CEPAT'): K['rumah']=[h for h in K['rumah'] if -640<h[0]<70 and -260<h[1]<130]; K['pohon']=[h for h in K['pohon'] if -640<h[0]<70 and -300<h[1]<160]      # uji cepat: kota jauh dilewati
    K['rumah']=[h for h in K['rumah'] if boleh(h[0],h[1],min(h[2],h[3])*.45)]; K['pohon']=[p for p in K['pohon'] if boleh(p[0],p[1],1.5)]; return K
