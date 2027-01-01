# JALUR=penuh python3 mulus.py drone/<proyek>/kamera.py : kecepatan, putaran, dan lonjakan kamera (angka, tanpa render)
import sys,os,numpy as np; os.environ.setdefault('JALUR','penuh'); exec(open(sys.argv[1]).read())
tt=np.arange(-AWAL_,DUR_,1/60); C=[cam10(t) for t in tt]; P=np.array([c[0] for c in C],float); F=np.array([c[1] for c in C],float)-P
r=np.diff(np.degrees(np.unwrap(np.arctan2(F[:,1],F[:,0]))))*60; v=np.linalg.norm(np.diff(P,axis=0),axis=1)*60
print('kecepatan maks',v.max().round(1),'| putaran maks',abs(r).max().round(1),'der/dtk di detik',tt[abs(r).argmax()].round(1),'| lonjakan',abs(np.diff(v)).max().round(3),abs(np.diff(r)).max().round(3))
