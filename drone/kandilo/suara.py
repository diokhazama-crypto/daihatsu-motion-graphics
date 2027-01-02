"""Efek suara video Kandilo (66 detik, tanpa musik): air sungai, burung, angin drone, lalu lintas, mobil/motor lewat stereo, klakson jauh, obrolan warga. python3 suara.py keluar.wav
Rekaman asli bebas pakai (bila ada) di suara/<nama>.wav menggantikan sintesis: sungai, burung, lalulintas, ramai"""
import os,sys,wave,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); from jalur import kamera,LAMA
SR=48000; N=int(LAMA*SR); t=np.arange(N)/SR; R=np.random.default_rng(12); K=np.array([kamera(q)[0] for q in np.arange(0,LAMA+.01,.25)]); tk=np.arange(len(K))*.25
v=np.interp(t,tk,np.r_[np.linalg.norm(np.diff(K,axis=0),axis=1)*4,0]); tg=np.interp(t,tk,K[:,2])
def saring(x,lo,hi,p=2):
    F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(F/np.sqrt(1+(f/hi)**(2*p))*np.sqrt((f/lo)**(2*p)/(1+(f/lo)**(2*p))),len(x))
def der(lo,hi): x=saring(R.normal(size=N),lo,hi); return x/x.std()
def env(*p): return np.interp(t,[a for a,_ in p],[b for _,b in p])
def acak(s,g): n=int(LAMA/s)+2; return np.interp(t,np.arange(n)*s,g(n))
def lambat(s,a,b): x=acak(s,lambda n:R.uniform(a,b,n)); return x      # naik-turun acak supaya tidak datar
mix=np.zeros((N,2)); ruang=np.zeros((N,2))
def taruh(x,g=1.,pan=0.,kirim=0.):
    p=np.clip(pan,-.95,.95); s=np.column_stack([x*np.cos((p+1)*np.pi/4),x*np.sin((p+1)*np.pi/4)])*(g if np.ndim(g)==0 else np.asarray(g)[:,None])*1.3; mix[:]+=s; ruang[:]+=s*kirim
def rekaman(n):
    f=f'{H}/suara/{n}.wav'
    if not os.path.exists(f): return None
    w=wave.open(f); x=np.frombuffer(w.readframes(-1),'<i2').reshape(-1,w.getnchannels()).astype(float)/32768; x=np.repeat(x,2,1) if x.shape[1]==1 else x[:,:2]; L=len(x); c=int(1.5*SR); o=np.zeros((N+L,2)); q=0; e=np.ones(L); e[:c]=np.sqrt(np.linspace(0,1,c)); e[-c:]=np.sqrt(np.linspace(1,0,c))
    while q<N: o[q:q+L]+=x*e[:,None]; q+=L-c
    return o[:N]/(o[:N].std()+1e-9)
SUNGAI=env((0,1),(8,.9),(14,.55),(20,.25),(26,.05),(66,.0)); KOTA=env((0,.16),(8,.3),(13,.6),(19,.85),(24,.55),(30,.5),(35,.9),(44,1),(58,1),(62,.75),(66,.6)); WARGA=env((0,.05),(9,.4),(14,1),(20,.8),(25,.9),(31,.8),(36,.35),(44,.55),(56,.5),(62,.45),(66,.5)); POHON=env((0,.8),(14,.8),(24,.7),(33,.4),(44,.3),(56,.35),(66,.6))
# --- angin drone: lembut, mengikuti laju & ketinggian
w=np.clip(v/16,0,1)
for p in (-.7,.7): taruh(der(70,420),(.005+.010*w)*lambat(1.7,.7,1.15),p); taruh(der(700,2600),.0035*w**1.5*lambat(.9,.6,1.3),p)
# --- sungai: riak rendah + kecipak acak
a=rekaman('sungai')
if a is not None: mix+=a*.050*SUNGAI[:,None]
else:
    for p in (-.6,.6): taruh(der(180,900),.020*SUNGAI*lambat(.6,.5,1.3),p); taruh(der(1200,4200),.006*SUNGAI*lambat(.25,.2,1.6),p)
    for q in np.sort(R.uniform(0,20,130)):
        L=int(SR*R.uniform(.03,.09)); i=int(q*SR); x=np.arange(L)/SR; f0=R.uniform(420,1300); s=np.zeros(N); s[i:i+L]=np.sin(2*np.pi*(f0*x+f0*R.uniform(2,6)*x*x))*np.sin(np.pi*np.arange(L)/L)**2; taruh(s,.010*R.uniform(.3,1)*np.interp(q,[0,8,14,20],[1,.9,.5,.15]),R.uniform(-.8,.8),.3)
# --- burung tropis: cucak/merbah (rentetan siulan), pipit (cicit pendek)
a=rekaman('burung')
if a is not None: mix+=a*.030*POHON[:,None]
else:
    def nada(i,f0,f1,d,g,p,lk=0):
        L=int(d*SR); x=np.arange(L)/SR
        if i+L<N: f=f0+(f1-f0)*(x/d)+lk*np.sin(2*np.pi*x/d*1.5); y=np.sin(2*np.pi*np.cumsum(f)/SR)+.12*np.sin(4*np.pi*np.cumsum(f)/SR); s=y*np.sin(np.pi*x/d)**1.4*g; c=np.column_stack([s*np.cos((p+1)*np.pi/4),s*np.sin((p+1)*np.pi/4)]); mix[i:i+L]+=c*.6; ruang[i:i+L]+=c*1.1
    q=.6
    while q<LAMA-2:
        g=float(np.interp(q,t[::4800],POHON[::4800]))*R.uniform(.25,1)*.060; p=R.uniform(-.85,.85); i=int(q*SR)
        if R.random()<.5:
            b=R.uniform(1900,2600)
            for k in range(R.integers(3,6)): r=R.choice((1.,1.12,1.26,1.5)); nada(i+int(k*.17*SR),b*r,b*r*R.uniform(.86,1.14),R.uniform(.09,.15),g,p,90)
        else:
            b=R.uniform(3600,5200)
            for k in range(R.integers(2,8)): nada(i+int(k*R.uniform(.075,.11)*SR),b*1.15,b*.86,.045,g*.6,p)
        q+=R.uniform(.5,2.4)
# --- lalu lintas jauh
a=rekaman('lalulintas')
if a is not None: mix+=a*.060*KOTA[:,None]
else:
    for p in (-.55,.55): taruh(der(45,210),.022*KOTA*lambat(1.3,.7,1.25),p); taruh(der(260,1100),.007*KOTA*lambat(.8,.6,1.3),p)
# --- kendaraan lewat: mesin + ban, efek Doppler, bergeser kiri-kanan
def lewat(a,sisi,jn,g,lama=.85):
    x=t-a; m=abs(x)<5; y=x[m]; r=np.sqrt(1+(y/lama)**2); dp=1-.045*np.tanh(y/lama*1.2); pan=sisi*(-np.tanh(y/lama*.7))*.85 if sisi else 0*y
    f0=dict(mobil=R.uniform(48,66),motor=R.uniform(92,128),pikap=R.uniform(38,48))[jn]; gas=1+.05*np.sin(2*np.pi*.13*y+R.uniform(0,6)); ph=2*np.pi*np.cumsum(f0*dp*gas)/SR; n=12 if jn=='motor' else 7
    s=sum(np.sin(ph*k+R.uniform(0,6))*(1/k**(.75 if jn=='motor' else 1.1)) for k in range(1,n)); s/=s.std(); s=np.tanh(s*.8)*(.42 if jn=='mobil' else .75); b=saring(R.normal(size=len(y)),350,1800); b/=b.std(); s=(s*.6+b*(.55 if jn!='motor' else .22))/r**1.5*np.clip((5-abs(y))/1.5,0,1)
    full=np.zeros(N); full[m]=s; pp=np.zeros(N); pp[m]=pan; taruh(full,.075*g,pp,.12)
for a,s,j,g in ((9.5,1,'mobil',.35),(13.2,-1,'motor',.5),(15.6,1,'pikap',.5),(17.4,-1,'mobil',.7),(19.3,1,'motor',.9),(21.0,-1,'mobil',.7),(29.,1,'motor',.4),(33.5,1,'mobil',.5),(36.2,-1,'motor',.7),(38.4,1,'pikap',.7),(40.1,-1,'mobil',.8),(42.,-1,'motor',1.),(43.8,-1,'mobil',1.),(45.9,-1,'mobil',.9),(47.5,-1,'motor',1.05),(49.2,-1,'mobil',.9),(51.,-1,'pikap',.8),(52.8,-1,'mobil',.8),(54.3,-1,'motor',.9),(56.1,-1,'mobil',.7),(58.,-1,'motor',.7),(60.4,-1,'mobil',.45),(63.,1,'motor',.35)): lewat(a,s,j,g)
# --- klakson jauh, pendek
for a,f,d,p,g in ((18.5,(415,520),.14,.5,.012),(37.1,(392,494),.16,-.5,.016),(37.4,(392,494),.12,-.5,.014),(44.6,(880,1100),.10,.4,.009),(53.4,(440,554),.14,.3,.011)):
    x=t-a; m=(x>0)&(x<d+.05); s=np.zeros(N); y=x[m]; s[m]=sum(np.tanh(2*np.sin(2*np.pi*q*y)) for q in f)*np.minimum(1,y/.008)*np.clip((d+.05-y)/.05,0,1); taruh(saring(s,300,2200),g,p,1.3)
# --- obrolan warga: suku kata berformant dari banyak orang, tidak bisa dikenali kata-katanya
a=rekaman('ramai')
if a is not None: mix+=a*.045*WARGA[:,None]
else:
    for o in range(26):
        f0=R.choice((R.uniform(105,150),R.uniform(180,250))); S=int(LAMA*4.6); tt=np.sort(R.uniform(0,LAMA,S)); e=np.zeros(N); aktif=acak(1.5,lambda n:(R.random(n)<.5).astype(float))
        for q in tt: i=int(q*SR); L=int(R.uniform(.09,.2)*SR); e[i:i+L]=np.maximum(e[i:i+L],np.hanning(L)[:len(e[i:i+L])]*R.uniform(.4,1))
        fr=f0*(1+.10*acak(.3,lambda n:R.uniform(-1,1,n))); ph=np.cumsum(fr)/SR; src=2*(ph%1)-1; F1,F2=R.uniform(380,750),R.uniform(1000,1900); s=saring(src,F1*.75,F1*1.25,2)+.5*saring(src,F2*.85,F2*1.15,2); taruh(s/s.std()*e*aktif,.0075*WARGA,R.uniform(-.9,.9),.9)
# --- gema luar ruang yang tipis
L=int(1.1*SR); ir=np.column_stack([R.normal(size=L),R.normal(size=L)])*np.exp(-np.arange(L)/SR*5.5)[:,None]; ir/=np.sqrt((ir**2).sum(0))
n=1<<int(np.ceil(np.log2(N+L)))
for c in (0,1): g=np.fft.irfft(np.fft.rfft(ruang[:,c],n)*np.fft.rfft(saring(ir[:,c],250,4500),n),n)[:N]; mix[:,c]+=g*.5
mix*=np.minimum(1,np.minimum(t/1.2,(LAMA-t)/3.5))[:,None]; print('puncak',abs(mix).max().round(3),'rms tiap 6 dtk',[round(float(20*np.log10(mix[int(q*SR):int((q+6)*SR)].std()+1e-9)),1) for q in range(0,66,6)])
mix*=.8/max(.8,abs(mix).max())
with wave.open(sys.argv[1],'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((mix*32767).astype('<i2').tobytes())
