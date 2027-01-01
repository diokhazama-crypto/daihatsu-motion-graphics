"""Denah kawasan Istana Garuda IKN digambar sendiri dari titik-titik yang dibaca pada citra satelit (lihat SUMBER.md).
Sumbu: x = kanan bila menghadap istana, y = menjauhi pengamat ke arah istana (azimut 320), meter; (0,0) = balkon Istana Garuda.
Keluaran: tex/ikn_denah.png (warna) + tex/ikn_jenis.png (R aspal, G rumput, B lantai)."""
import os, math, numpy as np
from PIL import Image, ImageDraw
X0,X1,Y0,Y1=-340,340,-1060,170; PX=6
def kurva(P,n=14,tutup=False):   # Catmull-Rom
    P=[np.array(p,float) for p in P]; N=len(P); o=[]
    g=(lambda i:P[i%N]) if tutup else (lambda i:P[min(max(i,0),N-1)])
    for i in range(N if tutup else N-1):
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        for k in range(n): t=k/n; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    if not tutup: o.append(P[-1])
    return np.array(o)
def cermin(P): return [(-x,y) for x,y in reversed(P) if abs(x)>1e-6]+list(P)   # P mulai dari x=0
_dal=[(0,-100),(36,-106),(66,-126),(89,-160),(100,-200),(103,-240),(101,-282),(88,-328),(58,-366),(0,-388)]
DALAM=kurva(_dal+[(-x,y) for x,y in reversed(_dal[1:-1])],tutup=True)
LUAR=kurva([(-102,-335),(-112,-290),(-118,-235),(-118,-120),(-117,0),(-112,62),(-88,108),(-50,134),(0,143),(50,134),(88,108),(112,62),(117,0),(118,-120),(118,-235),(112,-290),(102,-335)])
JALAN=[(DALAM,17),(LUAR,15),(np.array([(-340,-434),(340,-434)]),33),(np.array([(214,170),(214,-430),(216,-620),(226,-800),(250,-985),(262,-1060)]),29),(kurva([(-275,-430),(-272,-520),(-290,-640),(-330,-760),(-372,-860)]),29),(kurva([(-340,-990),(-240,-985),(-120,-974),(-20,-972),(90,-982),(250,-1000),(340,-1004)]),32),
 (np.array([(-100,-262),(-42,-262)]),16),(np.array([(42,-262),(160,-262)]),16),(np.array([(-46,-388),(-46,-420)]),15),(np.array([(46,-388),(46,-420)]),15),(kurva([(0,143),(-4,110),(0,62)]),22)]
KOLAM=[kurva([(-75,-466),(-10,-468),(66,-468),(64,-484),(20,-492),(0,-510),(-40,-512),(-74,-500)],tutup=True),kurva([(-40,-722),(-18,-728),(-14,-770),(-28,-812),(-62,-838),(-92,-866),(-100,-850),(-70,-806),(-52,-770)],tutup=True),kurva([(100,-395),(160,-395),(174,-380),(174,-336),(160,-330),(140,-356),(112,-372)],tutup=True)]
# gedung Kemenko bertingkat: pusat, lebar, dalam, sudut derajat, kelompok (p = putih, m = bata)
KEMENKO=[(158,-486,58,30,-5,'p'),(117,-535,27,52,3,'p'),(121,-610,27,58,8,'p'),(160,-655,62,34,-18,'p'),(162,-765,62,34,6,'p'),(122,-815,27,55,3,'p'),(124,-890,27,60,3,'p'),(180,-925,36,58,20,'p'),
 (-172,-487,68,25,-2,'p'),(-132,-590,25,62,-20,'p'),(-202,-660,66,32,-32,'p'),(-144,-672,24,60,2,'p'),(-214,-775,70,34,-32,'p'),(-218,-850,27,60,8,'p'),(-175,-880,27,66,-22,'p'),(-268,-905,64,32,10,'p'),
 (300,-350,34,54,6,'m'),(302,-510,36,62,0,'m')]
RUMPUT=(84,116,48); LAPANG=(98,140,52); ASPAL=(92,94,97); LANTAI=(196,194,184); PUTIH=(226,224,216); HUTAN=(34,52,18)
def gambar(out):
    W,H=(X1-X0)*PX,(Y1-Y0)*PX; im=Image.new('RGB',(W,H),RUMPUT); jn=Image.new('RGB',(W,H),(0,255,0)); d,j=ImageDraw.Draw(im),ImageDraw.Draw(jn); f=lambda P:[((x-X0)*PX,(Y1-y)*PX) for x,y in P]
    J=dict(a=(255,0,0),r=(0,255,0),l=(0,0,255))
    def pol(P,c,k): d.polygon(f(P),fill=c); j.polygon(f(P),fill=J[k])
    def kot(a,b,c_,e,c,k): pol([(a,c_),(b,c_),(b,e),(a,e)],c,k)
    def pita(P,w,c,k):
        q=f(P); d.line(q,fill=c,width=int(w*PX),joint='curve'); j.line(q,fill=J[k],width=int(w*PX),joint='curve')
    def putus(P,a,b,w=.16,c=(225,225,220),geser=0):   # garis marka
        P=np.asarray(P,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; t=np.arange(0,s[-1],.8); Q=np.stack([np.interp(t,s,P[:,i]) for i in(0,1)],1); T=np.gradient(Q,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; Q=Q+np.stack([-T[:,1],T[:,0]],1)*geser
        k=max(1,int((a+b)/.8)); n=max(1,int(a/.8))
        for i in range(0,len(Q)-1,k): d.line(f(Q[i:i+n+1]),fill=c,width=max(1,round(w*PX)))
    # lapangan & promenade Plaza Seremoni
    kot(58,86,-1060+80,-452,LANTAI,'l'); kot(-108,-92,-700,-452,LANTAI,'l'); pita(kurva([(-100,-690),(-104,-760),(-112,-820),(-140,-880),(-158,-965)]),14,LANTAI,'l')
    kot(-64,56,-690,-576,LAPANG,'r'); pita(kurva([(-90,-545),(-60,-530),(-10,-520),(30,-534),(72,-528)]),20,PUTIH,'l')
    for c_ in((-68,-560),(50,-562)): pita(kurva([(c_[0]+20*math.cos(a),c_[1]+24*math.sin(a)) for a in np.arange(0,6.28,.6)],tutup=True),3.2,LANTAI,'l')
    kot(-8,0,-800,-675,LANTAI,'l'); pita(kurva([(-4,-800),(14,-812),(22,-826),(12,-842),(-4,-850)]),7,LANTAI,'l'); kot(-8,2,-955,-850,LANTAI,'l')
    for P in([(-66,-690),(-30,-680),(0,-682),(40,-694),(70,-690)],[(0,-738),(20,-736),(55,-734)]): pita(kurva(P),3.6,(104,62,40),'l')
    d.ellipse([*f([(64,-700)])[0],*f([(82,-728)])[0]],fill=PUTIH)
    # jalan
    for P,w in JALAN: pita(P,w+4.4,LANTAI,'l')
    for P,w in JALAN: pita(P,w,ASPAL,'a')
    for n,(P,w) in enumerate(JALAN[:6]):
        for g in(-(w/2-.5),w/2-.5): putus(P,1e5,0,geser=g)
        if w>25: pita(P,2.2,RUMPUT,'r'); [putus(P,3,5,geser=s_*g) for s_ in(-1,1) for g in(5,8.6,12.2) if g<w/2-1.5]
        else: [putus(P,3,5,geser=g) for g in(-3.5,0,3.5)]
    for x_ in(-62,62):     # zebra
        for k in range(18): kot(x_-1.8,x_+1.8,-449+k*1.8,-448.1+k*1.8,(225,225,220),'a')
    # dalam oval: halaman istana & lapangan upacara (bentuk bertingkat di kiri-kanan rumput)
    kot(-92,92,-310,-299,LANTAI,'l'); kot(-41,41,-312,-250,LANTAI,'l')
    ov=[(x,y) for x,y in DALAM if y<-299]; oc=np.array([0,-245.]); pol([tuple(oc+(np.array(p)-oc)*(1-11.5/np.linalg.norm(np.array(p)-oc))) for p in ov],LANTAI,'l')
    kot(-58,58,-334,-312,LAPANG,'r'); kot(-62,62,-342,-317,LAPANG,'r'); kot(-56,56,-350,-330,LAPANG,'r'); kot(-49,49,-368.5,-340,LAPANG,'r')
    for s_ in(-1,1):
        for k in range(11):
            a_=70-max(0,k-5)*4; b_=(88 if k<5 else 86-(k-5)*5.5)
            if k%2==0 and b_>a_: kot(*sorted((s_*a_,s_*b_)),-314-k*3.1-2.2,-314-k*3.1,LAPANG,'r')
        kot(*sorted((s_*40,s_*69)),-294,-273,LAPANG,'r')
    d.ellipse([*f([(-4.6,-353.4)])[0],*f([(4.6,-362.6)])[0]],fill=PUTIH); j.ellipse([*f([(-4.6,-353.4)])[0],*f([(4.6,-362.6)])[0]],fill=J['l'])
    # ubin: garis nat tipis pada lantai
    A=np.array(im); B=np.array(jn)[:,:,2]>128; yy,xx=np.mgrid[0:H,0:W]; nat=B&(((xx%(4*PX))==0)|((yy%(4*PX))==0)); A[nat]=(A[nat]*.86).astype('uint8'); im=Image.fromarray(A); d=ImageDraw.Draw(im)
    # lereng Istana Garuda: jalan setapak putih berkelok, jalan servis, teras belakang
    pita(kurva([(-113,-56),(-104,-70),(-107,-92),(-90,-104),(-75,-92),(-79,-74),(-70,-66),(-60,-72),(-50,-84),(-24,-78)]),2.6,PUTIH,'l'); pita(kurva([(50,-8),(54,-18),(66,-26),(74,-38),(75,-70),(77,-108)]),5,(196,184,160),'l'); pol(kurva([(40,-10),(48,1),(60,-10),(66,-20),(56,-27),(44,-24)],tutup=True),(196,184,160),'l')
    pita(kurva([(-36,90),(-28,78),(-40,68),(-62,55),(-66,44)]),5,(196,184,160),'l'); kot(-20,18,55,72,ASPAL,'a')
    im.save(out+'/ikn_denah.png'); jn.save(out+'/ikn_jenis.png'); return im
if __name__=='__main__':
    o=os.path.dirname(os.path.abspath(__file__))+'/tex'; os.makedirs(o,exist_ok=True); gambar(o)
