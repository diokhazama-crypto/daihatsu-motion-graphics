"""Suara suasana buatan sendiri (sintesis, tanpa musik & tanpa rekaman orang lain): angin mengikuti laju drone, mesin & ban Terios mengikuti jaraknya, kendaraan lewat, burung, serangga rumput, gumam keramaian lapangan.  python3 suara.py keluar.wav"""
import sys,wave,numpy as np
import kamera as K
SR=48000; DUR=K.DUR; N=int(DUR*SR); t=np.arange(N)/SR; R=np.random.default_rng(17); mix=np.zeros((N,2))
def filt(x,lo,hi): F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(F/(1+(f/hi)**4)*(1-1/(1+(f/max(lo,1))**4)),len(x))
def nz(lo,hi): q=filt(R.normal(size=N),lo,hi); return q/q.std()
def env(*p): return np.interp(t,[a for a,_ in p],[b for _,b in p])
def st(x,pan=0.): mix[:,0]+=x*np.sqrt((1-pan)/2)*1.41; mix[:,1]+=x*np.sqrt((1+pan)/2)*1.41
g=np.arange(0,DUR+.05,.05); C=np.array([K.cam(a)[0] for a in g]); L=np.array([K.cam(a)[1] for a in g]); ke=lambda v:np.interp(t,g,v)
laju=np.linalg.norm(np.gradient(C,.05,axis=0),axis=1); w=ke(np.clip(laju/40,0,1)**.7)
# angin
for p in (-.6,.6): st(nz(110,650)*(.006+.019*w),p); st(nz(800,3200)*.006*w**1.6,p)
# Terios: mesin + ban, keras menurut jarak kamera
m=np.array([K.terios_m(a) for a in g]); v=np.clip(np.gradient(m,.05),0,16); i=np.clip((m/.5).astype(int),0,len(K.TP)-1); P=K.TP[i]; T3=np.c_[P,np.zeros(len(P))]; d=np.hypot(C[:,0]-P[:,0],C[:,1]-P[:,1]); d=np.hypot(d,C[:,2]-L[:,2].clip(None,C[:,2]))
dk=ke(1/(1+(d/14)**1.5)); vv=ke(v/15.5); fr=34+30*vv; ph=2*np.pi*np.cumsum(fr)/SR; mes=sum(np.sin(ph*k+k*k)/k**1.25 for k in range(1,11)); hidup=1-env((0,0),(58.5,0),(60,1),(67,1)) if vv[-1]<.05 else 1
st(mes*.030*dk*(.45+.55*vv)*hidup); st(nz(300,1900)*.055*dk*vv**1.3)
# lalu lintas jalan raya + kendaraan yang berpapasan (lajur kanan)
j=env((0,.8),(7,1),(12.5,.9),(18,.45),(25,.22),(30,.14),(44,.18),(67,.12)); st(nz(55,240)*.026*j,-.15); st(nz(300,1100)*.009*j,.2)
for a,p,f0,q in ((2.2,1,96,.6),(5.4,1,128,.9),(8.1,1,88,1.),(9.6,1,150,.8),(11.6,1,104,.9),(13.6,-1,140,.5),(17.2,1,92,.45)):
    x=t-a; e=np.exp(-(x/.5)**2); ph=2*np.pi*np.cumsum(f0*(1-.09*np.tanh(x*3)))/SR; s=(sum(np.sin(ph*k+k)/k for k in range(1,9))*.014+nz(450,2300)*.016)*e*q*2.2; u=np.clip(p*.5+x*.3,-.9,.9); mix[:,0]+=s*np.sqrt((1-u)/2)*1.41; mix[:,1]+=s*np.sqrt((1+u)/2)*1.41
# lewat bawah gapura: ruang menutup sebentar
k=np.exp(-((t-6.75)/.28)**2); st(nz(90,420)*.045*k)
# burung & serangga rumput
al=env((0,.5),(6,.5),(9,1),(14,.7),(19,1),(28,.9),(32,.45),(67,.45)); st(filt(R.normal(size=N),5200,7600)*(.5+.5*np.sin(2*np.pi*17*t)**2)*.010*al,.4)
def kicau(a,f,p,g0):
    n=R.integers(2,6); x0=a
    for _ in range(n):
        l=R.uniform(.05,.13); i0=int(x0*SR); x=np.arange(int(l*SR))/SR
        if i0+len(x)>=N: return
        s=np.sin(2*np.pi*(f*x+R.uniform(-900,1300)*x*x/l/1.5+18*np.sin(2*np.pi*28*x)/28))*np.sin(np.pi*x/l)**2*g0; mix[i0:i0+len(x),0]+=s*np.sqrt((1-p)/2)*1.41; mix[i0:i0+len(x),1]+=s*np.sqrt((1+p)/2)*1.41; x0+=l+R.uniform(.03,.12)
a=.8
while a<DUR-3: kicau(a,R.uniform(2300,4300),R.uniform(-.8,.8),R.uniform(.018,.05)); a+=R.exponential(1.5)+.3
# gumam keramaian: banyak 'orang' dari nada suara berharmonik dengan vokal acak
VO=((730,1090),(530,1840),(300,2250),(570,840),(330,870),(640,1190))
def orang(f0,dt):
    o=np.zeros(N); a=R.uniform(26,30)
    while a<DUR-.5:
        for _ in range(R.integers(3,10)):
            l=R.uniform(.10,.23); x=np.arange(int(l*SR))/SR; i0=int(a*SR); a+=l*R.uniform(.9,1.25)
            if i0+len(x)>=N: return o
            f1,f2=VO[R.integers(6)]; ff=f0*R.uniform(.9,1.15); pj=2*np.pi*np.cumsum(ff*(1-.12*x/l))/SR; s=np.zeros(len(x))
            for h in range(1,int(3000/ff)): q=h*ff; s+=np.sin(pj*h+h)*(1/(1+((q-f1)/110)**2)+.5/(1+((q-f2)/150)**2)+.02)
            o[i0:i0+len(x)]+=s*np.sin(np.pi*x/l)**.8*R.uniform(.5,1)
        a+=R.uniform(.3,1.8)
    return o
ram=env((0,0),(27,0),(33,.45),(40,.6),(44.8,1.),(49,.75),(53,.6),(58,.75),(61.5,1.),(67,1.)); B=[np.zeros(N),np.zeros(N),np.zeros(N)]
for n in range(33): B[n%3]+=orang(R.uniform(105,165) if n%2 else R.uniform(190,290),0)
for q,p in zip(B,(-.65,0,.65)):
    q=filt(q,180,2600); e=np.zeros(N)
    for tl in (.031,.067,.113,.19): k=int(tl*SR); e[k:]+=q[:-k]*.5
    q=q+e; q/=q[int(40*SR):].std(); st(q*.042*ram,p)
st(nz(250,1400)*.007*ram)
mix*=(np.minimum(1,t/.7)*np.clip((DUR-t)/3.5,0,1)**1.3)[:,None]; mix=np.tanh(mix*.55/np.percentile(abs(mix),99.9)); print('puncak',abs(mix).max().round(2),'rms per 5 dtk',[round(float(20*np.log10(mix[int(a*SR):int((a+5)*SR)].std()+1e-9)),1) for a in range(0,65,5)])
with wave.open(sys.argv[1],'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(mix,-1,1)*32767).astype('<i2').tobytes())
