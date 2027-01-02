import sys,json,time;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import ayla as A,numpy as np,copy
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as Ro
C0=A.Q['foto'];ks=['pf','pr','pb'];Q0=copy.deepcopy(A.Q)
SIL={'pf':[(250,803),(230,822),(212,848),(200,868),(185,900),(152,985),(141,1020),(137,1050),(350,784),(400,780),(450,777),(520,777),(600,782),(700,790),(780,800),(1100,995),(1150,1010),(1200,1033),(1250,1060),(1288,1092),(1342,1118),(1357,1150),(1384,1215)],
'pr':[(560,836),(600,834),(700,832),(800,835),(900,838),(1000,848),(1050,862),(1100,880),(1150,908),(1200,947),(1310,1035),(1340,1048),(1383,1120),(1385,1160),(175,995),(200,965),(240,915),(119,1040),(100,1150),(102,1200),(107,1260)],
'pb':[(400,715),(380,735),(350,775),(320,850),(300,900),(272,960),(227,1050),(215,1150),(200,1200),(188,1260),(185,1320),(188,1400),(195,1470),(550,664),(650,657),(1092,735),(1140,800),(1175,880),(1212,960),(1266,1050),(1280,1150),(1300,1260),(1305,1330),(1298,1470)]}
# titik sama terlihat di >1 foto (bebas 3D, di permukaan)
PT=[dict(pr=(228,1084),pb=(750,1052),x0=(0,-1.71,.9),c=1),dict(pr=(703,1008),pf=(222,912),x0=(.74,-1.05,1.07)),dict(pr=(1026,1308),pf=(267,1226),x0=(.80,-.22,.32)),dict(pr=(1228,1030),pf=(465,1050),x0=(.79,.83,.96)),dict(pr=(928,855),pf=(340,797),x0=(.60,-.2,1.4)),
dict(pr=(535,1182),pb=(1272,1150),x0=(.72,-1.55,.74),w=.3),dict(pr=(378,1212),pb=(1140,1170),x0=(.60,-1.66,.70)),dict(pr=(458,1062),pb=(1157,965),x0=(.60,-1.6,1.0)),dict(pr=(190,1003),pb=(343,965),x0=(-.60,-1.6,1.0)),dict(pr=(996,1038),pf=(283,963),x0=(.77,-.22,1.02)),dict(pr=(1260,1240),pf=(435,1255),x0=(.8,.8,.36)),
dict(pr=(340,1298),pb=(1095,1305),x0=(.5,-1.74,.60)),dict(pr=(150,1172),pb=(345,1180),x0=(-.55,-1.73,.70),w=.3)]
PT+=[dict(pf=(1201,1286),x0=(0,1.96,.67),c=1),dict(pf=(1185,1520),x0=(0,1.97,.27),c=1)]
W={'pf':[((.777,A.AF,A.RW),(548,1468)),((.777,A.AR,A.RW),(172,1185)),((.74,A.AF,0),(572,1638)),((.74,A.AR,0),(196,1278))],'pr':[((.777,A.AR,A.RW),(693,1462)),((.777,A.AF,A.RW),(1317,1225)),((.74,A.AR,0),(655,1620)),((.74,A.AF,0),(1300,1332))],'pb':[((.72,A.AR-.05,0),(1190,1560)),((-.72,A.AR-.05,0),(290,1560))]}
SY=[('pf',(465,820),(835,815),(.545,.305,1.4)),('pf',(590,1025),(1065,985),(.64,1.0,1.0)),('pf',(1002,1250),(1333,1180),(.39,1.93,.77))]   # pasangan kiri-kanan
names=['zc','wz','yf','yr','c'];Q0.pop('foto',None);N=[len(Q0[n]) for n in names];nq=sum(N);prior=np.concatenate([np.full(N[0],.03),np.full(N[1],.03),np.full(N[2],.03),np.full(N[3],.035),np.array([.03,.04,.04,.03,.03,.05,.06,.04,.05,.04,.03,.03,.03,.05])])
def setq(d):
    i=0
    for n,k in zip(names,N):A.Q[n]=(np.array(Q0[n])+d[i:i+k]).tolist();i+=k
    A.curves()
def cam(q,i):return q[:3]*.05+C0[ks[i]]['p'],Ro.from_rotvec(q[3:6]*.02).as_matrix()@np.array(C0[ks[i]]['M'])
def pj(X,p,M,f):c=(np.atleast_2d(X)-p)@M.T;return np.stack([750+f*c[:,0]/c[:,2],1000+f*c[:,1]/c[:,2]],1)
L=np.linspace(-1.9,1.9,150)
def split(v):return v[:nq]*prior,1617*(1+.05*v[nq]),[cam(v[nq+1+6*i:nq+7+6*i],i) for i in range(3)],v[nq+19:].reshape(-1,3)
X0=np.array([d['x0'] for d in PT]+[s[3] for s in SY],float)
def res(v,full=False):
    d,f,cs,X=split(v);setq(d);X=X0+X*.05;o=[v[:nq]*.6, v[nq:nq+1]];D={}
    for a,b in zip(np.cumsum([0]+N[:3]),N[:4]):o.append(np.diff(d[a:a+b])/.012)
    for i,k in enumerate(ks):
        p,M=cs[i];u=np.array(SIL[k],float);r=np.stack([(u[:,0]-750)/f,(u[:,1]-1000)/f,np.ones(len(u))],1)@M;t0=-p@r.T/(r**2).sum(1);P=p+r*t0[:,None];n=np.linalg.norm(r,axis=1)
        q=P[:,None]+(r/n[:,None])[:,None]*L[None,:,None];g=A.G(q[...,0].ravel(),q[...,1].ravel(),q[...,2].ravel()).reshape(len(u),-1);mi=g.min(1);o.append(mi/.006);D[k]=mi
        x,uu=zip(*W[k]);o.append((pj(x,p,M,f)-np.array(uu)).ravel()/5)
    for j,e in enumerate(PT):
        for i,k in enumerate(ks):
            if k in e:o.append((pj(X[j],*cs[i],f)[0]-e[k])/3*e.get('w',1))
        if e.get('c'):o.append([X[j,0]/.005])
    for j,(k,a,b,_) in enumerate(SY):
        Y=X[len(PT)+j];i=ks.index(k);o+=[(pj(Y,*cs[i],f)[0]-a)/4,(pj(Y*[-1,1,1],*cs[i],f)[0]-b)/4]
    gg=A.G(*X.T);o.append(gg/.006);D['pt']=gg;D['X']=X
    o=np.concatenate([np.ravel(q) for q in o]);return (o,D) if full else o
v=np.zeros(nq+19+3*len(X0));t=time.time();o,D=res(v,1);print('t',time.time()-t,'cost',(o**2).sum())
s=least_squares(res,v,loss='soft_l1',max_nfev=int(sys.argv[1]),verbose=0);o,D=res(s.x,1);print('cost',(o**2).sum(),round(time.time()-t))
d,f,cs,X=split(s.x);print('f',f)
for k in ks:print(k,'mm',(D[k]*1000).round().astype(int).tolist())
print('pt',(D['pt']*1000).round().tolist());print(D['X'].round(3).tolist())
for n in names:print(n,np.round(A.Q[n],3).tolist())

z=A.Q['zc'];z[11:17]=(np.array(z[11:17])*.4+.6*np.array([1.464,1.474,1.468,1.458,1.442,1.392])).tolist();A.Q['c'][1]=max(A.Q['c'][1],.015);A.Q['c'][9]=max(A.Q['c'][9],-.04)
fo={k:dict(f=f,p=cs[i][0].tolist(),M=cs[i][1].tolist()) for i,k in enumerate(ks)};json.dump({**{n:np.round(A.Q[n],4).tolist() for n in names},'foto':fo},open(A._f,'w'))