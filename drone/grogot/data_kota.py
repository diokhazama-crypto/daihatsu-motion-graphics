"""Tata letak kota Tanah Grogot -> kota.json (posisi, ukuran, kelompok warna atap rumah; posisi pohon; jalan; sungai).
Hanya angka tata letak yang disimpan, citra satelit tidak dipakai di video. python data_kota.py <b18.jpg> <b17.jpg>"""
import sys, json, math, numpy as np
from PIL import Image
B=math.radians(23.3); sB,cB=math.sin(B),math.cos(B); R=np.random.default_rng(4)
def lk(E,N): return E*sB+N*cB,-E*cB+N*sB
def dp(*P): return [tuple(round(v,1) for v in lk((a-1101.6)*1.898,-(b-1078.7)*1.898)) for a,b in P]      # titik di peta 1932 px -> meter
def rapat(P,st=12):       # kurva halus lewat titik
    P=np.array(P,float); Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); o=[]
    for i in range(1,len(Q)-2):
        n=max(2,int(np.linalg.norm(Q[i+1,:2]-Q[i,:2])/st))
        for t in np.arange(n)/n: o.append(.5*(2*Q[i]+(Q[i+1]-Q[i-1])*t+(2*Q[i-1]-5*Q[i]+4*Q[i+1]-Q[i+2])*t*t+(3*Q[i]-Q[i-1]-3*Q[i+1]+Q[i+2])*t**3))
    return np.array(o+[P[-1]])
w=lambda P,l:[(*p,l) for p in P]
K=w(dp((1375,1960),(1345,1760)),60)+w(dp((1290,1660),(1230,1610),(1170,1520),(1145,1420),(1140,1310)),82)+[(-300,-208,80),(-200,-180,79),(-120,-166,82),(-60,-164,84),(0,-165.5,83),(60,-174,78),(140,-190,76),(200,-213,80),(260,-240,80),(330,-275,80),(400,-330,80)]+w(dp((1420,915),(1550,850),(1700,795),(1932,795),(2300,850)),85)
K2=w(dp((1262,1640),(1270,1760),(1255,1850),(1150,1910),(900,1880),(610,1850),(380,1800),(210,1700),(165,1600),(230,1480),(310,1330),(390,1130),(400,950),(310,770),(200,620),(90,470),(0,340),(-200,60)),40)
SG=[rapat(K),rapat(K2)]
JL=[([(-420,-178),(-300,-148),(-200,-124),(-120,-113),(-60,-109),(0,-111),(60,-121),(140,-135),(200,-153),(260,-176),(330,-206),(400,-255)]+dp((1420,870),(1600,765),(1932,700)),11),([(52,-118),(48,-20),(60,30),(78,100),(90,200),(98,300),(112,395)]+dp((880,840),(1010,740)),9),([(-68,-106),(-72,-20)],7),([(-62,-20),(-185,-18),(-395,-8)],10),([(-185,-122),(-182,0),(-160,130),(-150,240),(-110,400)],9),([(-275,310),(-100,250),(90,215)],7),([(112,395),(250,388),(420,385),(620,370)],9),([(45,-32),(150,-30),(260,-30),(420,-38)],7),([(280,-30),(310,90),(360,220),(420,340),(470,460)],8)]
JL+=[(dp(*p),l) for p,l in (([(1030,1270),(850,1110),(700,950),(540,780),(430,690),(210,500),(190,250),(100,180)],15),([(625,1180),(615,1500),(610,1932)],10),([(1025,1270),(1020,1650)],9),([(340,1410),(1100,1428),(1160,1428),(1500,1418),(1932,1413)],10),([(400,1270),(700,1272),(1025,1275)],10),([(1010,740),(1280,640),(1560,450),(1932,230)],9),([(1280,650),(1190,500),(1160,170)],8),([(1210,1410),(1195,1240),(1290,1110),(1400,990),(1560,905),(1750,860),(1932,868)],6),([(570,620),(760,400),(790,100)],7),([(730,1280),(735,1640)],6),([(620,1645),(1020,1650),(1150,1840)],7),([(800,930),(900,1000),(1010,1110)],7))]
JL=[(rapat(p),l) for p,l in JL]
def jarak(X,Y,G,lebar):      # jarak ke tepi jalur (negatif = di dalam)
    d=np.full(X.shape,1e9)
    for P,l in G:
        for a,b in zip(P[:-1],P[1:]):
            ex,ey=b[0]-a[0],b[1]-a[1]; L=ex*ex+ey*ey+1e-9; t=np.clip(((X-a[0])*ex+(Y-a[1])*ey)/L,0,1); ll=l if lebar else a[2]+(b[2]-a[2])*t; np.minimum(d,np.hypot(X-a[0]-t*ex,Y-a[1]-t*ey)-ll/2,out=d)
    return d
H=[];T=[]
def proses(src,sc,c,r0,r1,ppm):
    im=np.asarray(Image.open(src).convert('RGB'),float); n=int(2*r1*ppm); g=(np.arange(n)+.5)/ppm-r1; X,Y=np.meshgrid(g,g); E=X*sB-Y*cB; N=X*cB+Y*sB
    u=np.clip(c[0]+E/sc,0,im.shape[1]-1).astype(int); v=np.clip(c[1]-N/sc,0,im.shape[0]-1).astype(int); A=im[v,u]; r,gg,b=A[...,0],A[...,1],A[...,2]
    k=8 if r1<700 else 6; gx,gy=X[::k,::k],Y[::k,::k]; bes=lambda a:np.repeat(np.repeat(a,k,0),k,1)[:n,:n]
    ds,dj=bes(jarak(gx,gy,[(s,0) for s in SG],0)),bes(jarak(gx,gy,JL,1))
    luar=(np.abs(X)<r0)&(np.abs(Y)<r0) if r0 else np.zeros_like(X,bool); masj=(X>-76)&(X<47)&(Y>-112)&(Y<67); hijau=gg-r>10
    tutup=(ds<3)|(dj<1.2)|luar|masj|((np.hypot(X,Y)>r1)&(r0>0)); pakai=tutup.copy()
    abu=(np.abs(r-gg)<9)&(np.abs(gg-b)<10)&(A.mean(2)<125)
    idx=np.argwhere(~tutup&~hijau&~abu); R.shuffle(idx); idx=idx[::5 if r1<700 else 2]; coba=np.zeros_like(pakai); mn=int(5*ppm); mk=int(15*ppm)
    for y,x in idx:
        if pakai[y,x] or coba[y,x]: continue
        y0,y1,x0,x1=y,y+1,x,x+1; ref=A[y,x].copy(); hid=[1,1,1,1]
        while any(hid):
            for q in range(4):
                if not hid[q]: continue
                sl=((y0-1,y0,x0,x1),(y1,y1+1,x0,x1),(y0,y1,x0-1,x0),(y0,y1,x1,x1+1))[q]
                if min(sl)<0 or sl[1]>n or sl[3]>n or (y1-y0 if q<2 else x1-x0)>=mk: hid[q]=0; continue
                P=A[sl[0]:sl[1],sl[2]:sl[3]].reshape(-1,3)
                if pakai[sl[0]:sl[1],sl[2]:sl[3]].mean()>.12 or (np.abs(P-ref).max(1)>30).mean()>.35: hid[q]=0; continue
                if q==0:y0-=1
                elif q==1:y1+=1
                elif q==2:x0-=1
                else:x1+=1
            ref=A[y0:y1,x0:x1].reshape(-1,3).mean(0)
        if min(y1-y0,x1-x0)<mn: coba[y0:y1,x0:x1]=True; continue
        pakai[max(0,y0-1):y1+1,max(0,x0-1):x1+1]=True; m=np.median(A[y0:y1,x0:x1].reshape(-1,3),0); H.append([round(float(X[0,x0]+X[0,x1-1])/2,1),round(float(Y[y0,0]+Y[y1-1,0])/2,1),round((x1-x0)/ppm,1),round((y1-y0)/ppm,1),*[int(q) for q in m]])
    st=6.5 if r1<700 else 11; m=int(2*r1/st); px=(np.arange(m)+.5)*st-r1; PX,PY=np.meshgrid(px,px); PX=PX+R.uniform(-.45,.45,PX.shape)*st; PY=PY+R.uniform(-.45,.45,PX.shape)*st; ix=np.clip(((PX+r1)*ppm).astype(int),0,n-1); iy=np.clip(((PY+r1)*ppm).astype(int),0,n-1)
    ok=(gg-r>4)[iy,ix]&~pakai[iy,ix]&(ds[iy,ix]>4)&(dj[iy,ix]>2.5); gelap=A[iy,ix].sum(-1)
    for a,b_,c_ in zip(PX[ok],PY[ok],gelap[ok]):
        if c_<330: T.append([round(float(a),1),round(float(b_),1),int(c_<190)])      # gelap = rimbun
    return A,hijau
def kerja(k):
    global R; R=np.random.default_rng(4+k); H.clear(); T.clear(); A,_=proses(sys.argv[1],.5968,(1456,1382.25),0,620,1.9) if k==0 else proses(sys.argv[2],1.1937,(1752,1715),620,1750,.84); return list(H),list(T),A if k else None
from multiprocessing import Pool
with Pool(2) as p: (H0,T0,_),(H1,T1,A)=p.map(kerja,[0,1])
nh=len(H0); H=H0+H1; T=T0+T1
# warna tanah kasar tiap 20 m: hijau / sawah kering / tanah kota
k=int(20*.84); q=A[:A.shape[0]//k*k,:A.shape[1]//k*k].reshape(A.shape[0]//k,k,-1,k,3).mean((1,3)); tn=np.where((q[...,1]-q[...,0]>6),0,np.where(q[...,0]-q[...,2]>22,1,2)).astype(int)
json.dump(dict(rumah=H,pohon=T,sungai=[np.round(s,1).tolist() for s in SG],jalan=[[np.round(p,1).tolist(),l] for p,l in JL],tanah=dict(sel=k/.84,r=1750,k=["".join(map(str,r)) for r in tn])),open('kota.json','w'),separators=(',',':')); print('rumah',nh,len(H),'pohon',len(T))
