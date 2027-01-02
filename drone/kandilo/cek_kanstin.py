# Hitungan otomatis sebelum render: mobil/motor di layar yang menyentuh kanstin (petak, jumlah contoh per 0,4 detik); tidak mengubah kota
import collections as _c
_KK=[]
for P in KB_:
    q=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; w=np.arange(0,q[-1],.4); _KK.append(np.column_stack([np.interp(w,q,P[:,k]) for k in (0,1)]))
_KK=np.vstack(_KK); print('titik kanstin',len(_KK)); _tt=np.arange(0,84.1,.4)
from jalur import kamera as _km
for nm,L_,hw,pl in (('mobil',JP,.95,2.1),('motor',JMR,.4,.9)):
    buruk=_c.Counter(); nb=set()
    for i,(o,Pj,s,s0,v,lat) in enumerate(L_):
        q=s0+v*_tt; d=[np.array([np.interp(q+e,s,Pj[:,k]) for k in (0,1)]).T for e in (-1.,1.)]; t=d[1]-d[0]; t/=np.linalg.norm(t,axis=1)[:,None]+1e-9; m=(d[0]+d[1])/2; lb=np.array([lebar_(Pj,p,lat) for p in m]); c=m-np.column_stack([-t[:,1],t[:,0]])*lb[:,None]
        for j in np.where((q>4)&(q<s[-1]-4))[0]:
            D=_KK-c[j]; al=abs(D@t[j]); la=abs(D[:,0]*t[j][1]-D[:,1]*t[j][0]); h=(al<pl)&(la<hw+.12)
            if h.any():
                cm,tg,ln=_km(float(_tt[j])); f=np.array(tg)-cm; f/=np.linalg.norm(f); P3=np.array([*c[j],.5])-cm; dp=P3@f; r=np.cross(f,(0,0,1)); r/=np.linalg.norm(r); u=np.cross(r,f); sx,sy=.5+P3@r/dp*ln/36*16/9,.5-P3@u/dp*ln/36
                if dp>0 and -.05<sx<1.05 and 0<sy<1.1: buruk[(int(c[j][0]//15*15),int(c[j][1]//15*15),int(dp//40*40))]+=1; nb.add(i)
    print('LINDAS',nm,len(nb),'dari',len(L_),sorted(buruk.items(),key=lambda a:-a[1])[:25])
