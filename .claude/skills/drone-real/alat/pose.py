"""Hitung posisi kamera foto dari titik yang dikenal: pose.py titik.json pose.npy. Hasil: x,y,z,arah,tunduk,miring,fokus(x1000px)"""
import sys,json,numpy as np
J=json.load(open(sys.argv[1])); P=np.array([t['xyz'] for t in J['titik']],float); Q=np.array([t['px'] for t in J['titik']],float); W,H=J['ukuran']; h0=J.get('tinggi',1.7); m=P.mean(0)
def proj(v):
    c=v[:3]; y,p,r,f=v[3:]; F=np.array([np.sin(y)*np.cos(p),np.cos(y)*np.cos(p),np.sin(p)]); R=np.array([np.cos(y),-np.sin(y),0]); U=np.cross(R,F); R,U=R*np.cos(r)+U*np.sin(r),U*np.cos(r)-R*np.sin(r); d=P-c; z=d@F
    return np.stack([W/2+1000*f*(d@R)/z,H/2-1000*f*(d@U)/z],1)
w=50*np.array([0,0,.5,0,0,3,.5]); ww=np.array([0,0,h0,0,0,0,.75*W/1600]); biaya=lambda e,v: e@e+(w*(v-ww)**2).sum(); best=None
A0=[J['awal']] if 'awal' in J else [(m[0]+a,m[1]-b) for a in (-15,-6,0,6,15) for b in (10,18,28)]
for cx,cy in A0:
    for f in (.7,1.1):
        v=np.array([cx,cy,h0,np.arctan2(m[0]-cx,m[1]-cy),.2,0,f*W/1600]); lam=1e-2; e=(proj(v)-Q).ravel()
        for _ in range(300):
            Jc=np.stack([((proj(v+h)-Q).ravel()-e)/1e-5 for h in np.eye(7)*1e-5],1); A=Jc.T@Jc+np.diag(w); s=np.linalg.solve(A+lam*np.diag(np.diag(A)+1e-6),-(Jc.T@e+w*(v-ww))); nv=v+s; en=(proj(nv)-Q).ravel()
            if biaya(en,nv)<biaya(e,v): v,e,lam=nv,en,lam*.5
            else: lam*=4
            if lam>1e9: break
        if ((P-v[:3])@np.array([np.sin(v[3]),np.cos(v[3]),0])>0).all() and (best is None or e@e<best[0]): best=(e@e,v)
np.save(sys.argv[2],best[1]); print('selisih rata-rata px:',round(float(np.sqrt(best[0]/len(P))),1),'| kamera:',best[1].round(3)); print('titik hasil:',proj(best[1]).round().tolist())
