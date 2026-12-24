"""Suara video BekasJerawat: suara narator + musik lembut + efek; gerak mulut dari suara.
Masukan: assets/bekas_voice.flac -> public/bekas_audio.wav, src/bekas/mulut.json"""
import os, json, wave, numpy as np
from build_animasi import ROOT, SR, load, pluck, bass, shaker, whoosh, pop, ding, thud, down, noise, tt, hz
FPS=30; NF=1698; DUR=NF/FPS; N=int(DUR*SR)
v=load(os.path.join(ROOT,'assets','bekas_voice.flac')); v=np.pad(v,(0,max(0,N-len(v))))[:N]
# ---- mulut: keras-lemah + warna vokal dari pita frekuensi (a i u e o)
hop=SR//FPS; W=2048; win=np.hanning(W); fr=np.fft.rfftfreq(W,1/SR); band=lambda P,a,b:P[(fr>=a)&(fr<b)].mean()+1e-9
env=[];vow=[]
for i in range(NF):
    c=i*hop+hop//2; x=v[max(0,c-W//2):c+W//2]; x=np.pad(x,(0,W-len(x)))*win; P=np.abs(np.fft.rfft(x))**2
    env.append(np.sqrt((x**2).mean())); f1=band(P,600,1000)/band(P,250,500); f2=band(P,1800,2700)/band(P,800,1300)
    vow.append((np.log10(f1),np.log10(f2)))
env=np.array(env);env=np.clip((20*np.log10(env+1e-6)-20*np.log10(np.percentile(env,95))+24)/24,0,1);env=np.convolve(env,[.25,.5,.25],'same')
V=np.array(vow);on=env>.4;f1=(V[:,0]-np.median(V[on,0]))/V[on,0].std();f2=(V[:,1]-np.median(V[on,1]))/V[on,1].std()
w=np.stack([np.exp(-((f1-a)**2+(f2-b)**2)/.9) for a,b in((1,-.2),(-.7,1.1),(-1,-.9),(.1,.7),(.1,-1))],1);w/=w.sum(1,keepdims=True)
w=np.stack([np.convolve(w[:,k],[.25,.5,.25],'same') for k in range(5)],1)*env[:,None]
os.makedirs(os.path.join(ROOT,'src','bekas'),exist_ok=True);json.dump(np.round(w,2).tolist(),open(os.path.join(ROOT,'src','bekas','mulut.json'),'w'))
# ---- efek khusus
def nada(f0,f1,d,h=.3,vib=0):
    t=tt(d);f=f0*(f1/f0)**(t/d)*(1+vib*np.sin(2*np.pi*11*t));p=2*np.pi*np.cumsum(f)/SR;return (np.sin(p)+h*np.sin(2*p)+h*.4*np.sin(3*p))*np.minimum(1,t/.01)*np.minimum(1,(d-t)/(d*.4))
def boing(f=170,d=.42): return nada(f,f*2.5,d,.35,.07)*np.exp(-tt(d)*5)
def cemplung(d=.22): return nada(620,150,d,.2)*np.exp(-tt(d)*9)+noise(d,500,2600)*np.hanning(int(d*SR))*.35          # squish
def sirene(d):
    t=tt(d);f=720+190*np.sin(2*np.pi*1.0*t-1.57);p=2*np.pi*np.cumsum(f)/SR;return (np.sin(p)+.3*np.sin(3*p))*np.minimum(1,t/.25)*np.minimum(1,(d-t)/.35)
def kring(d=.55):
    t=tt(d);return (np.sin(2*np.pi*1980*t)+.6*np.sin(2*np.pi*2950*t))*(.5+.5*np.sign(np.sin(2*np.pi*22*t)))*np.exp(-t*3.2)*np.minimum(1,(d-t)/.05)
def kempis(d=1.5): t=tt(d);return noise(d,900,5200)*np.exp(-t*1.4)*np.minimum(1,t/.06)*np.minimum(1,(d-t)/.3)+.5*nada(420,95,d,.2,.05)*np.exp(-t*1.2)
def dentang(d=.8): t=tt(d);return sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,a,k in((312,1,6),(498,.7,7),(871,.45,9),(1490,.25,12)))
def peluit(d=.45): t=tt(d);return nada(2350,2300,d,.1,.03)+.25*noise(d,2000,4000)*np.minimum(1,(d-t)/.1)
def sret(d=.3): return noise(d,1500,7000)*np.linspace(0,1,int(d*SR))**1.5*np.minimum(1,(d-tt(d))/.03)
def meluncur(d=2.4): return nada(980,300,d,.15,.012)*np.sin(np.pi*tt(d)/d)
def dengkur(d=1.1): t=tt(d);return noise(d,90,420)*np.sin(np.pi*t/d)**2*(.6+.4*np.sin(2*np.pi*27*t))
# ---- musik + efek
m=np.zeros(N);s=np.zeros(N)
def put(b,t,x,g):
    i=max(0,int(t*SR));x=x[:max(0,N-i)]*g;b[i:i+len(x)]+=x
def pad(ns,d):
    t=tt(d);e=np.minimum(1,t/1.2)*np.minimum(1,(d-t)/1.2);return sum(np.sin(2*np.pi*hz(n)*t*(1+k*.0008))+.25*np.sin(4*np.pi*hz(n)*t) for k,n in enumerate(ns))*e/len(ns)
def gosok(d): return noise(d,1800,6500)*np.hanning(int(d*SR))
CH=[(41,(57,60,64,67)),(43,(59,62,64,67)),(40,(55,59,62,67)),(45,(57,60,64,67))];st=.3
for k in range(int(DUR/st)-3):
    t=k*st;r,tr=CH[(k//8)%4];e=k%8;sains=9.4<=t<27.4
    if 35.2<=t<36.9: continue  # hening sebentar waktu palang jatuh
    put(m,t,pluck(tr[[0,2,1,3,2,1,3,2][e]]+(12 if sains and e%2 else 0),1.1),.08)
    if e in(0,5):put(m,t,bass(r),.12)
    if not sains:put(m,t,shaker(),.017)
    if e==0:put(m,t,pad(tr,2.9),.05 if sains else .025)
L=[] # (detik, bunyi, keras, aksi) - waktu sama dengan animasinya
def fx(t,x,g,aksi): put(s,t,x,g); L.append((round(t,2),aksi))
fx(0,pop(76),.16,'jerawat melambai');fx(0,ding(),.05,'balon DADAH');fx(.5,pop(72),.07,'lambai')
for a in(1.35,1.72,2.06):fx(a,boing(190),.13,'jerawat lompat');fx(a+.33,pop(58),.09,'mendarat')
fx(2.2,whoosh(),.12,'jerawat keluar layar')
fx(1.78,cemplung(),.14,'bekas muncul');fx(2.75,sret(),.09,'kain tenda');fx(2.95,thud(),.22,'tenda berdiri');fx(3.35,ding(),.06,'lentera');fx(3.75,pop(79),.11,'balon Aku betah')
fx(5.95,whoosh(),.12,'bingkai diangkat');fx(6.6,pop(67),.1,'bingkai siap');fx(7.5,down(),.05,'sedih')
fx(9.3,whoosh(),.17,'masuk ke kulit');fx(9.75,kring(),.05,'sirene muncul');fx(9.8,sirene(3.4),.022,'alarm radang')
for i in range(6):
    a=12.35+i*.42;fx(a,pop(74+i),.08,'kurir muncul');fx(a+.75,meluncur(),.016,'kurir meluncur');fx(a+3.8,pop(64+i%3),.07,'kurir mendarat')
for a in(13.4,14.9):fx(a,dengkur(),.09,'melanosit tidur')
fx(16.7,kring(.4),.06,'melanosit bangun');fx(16.75,boing(150),.14,'melanosit terlonjak');fx(17.15,whoosh(),.07,'helm turun');fx(17.52,thud(),.24,'helm terpasang');fx(17.55,ding(),.04,'helm')
fx(17.38,pop(55),.12,'mesin muncul');fx(18.55,kring(.35),.05,'papan LEMBUR');fx(18.6,pop(80),.1,'papan LEMBUR')
for i in range(17):fx(17.95+i*.2,pop(60+(i*5)%12),.05,'butir melanin keluar')
for i in range(9):fx(17.9+i*.4,thud(),.07,'mesin memompa')
fx(21.85,kempis(),.1,'jerawat mengempis');fx(23.5,cemplung(.35),.09,'noda melebar')
for i in range(3):fx(24.12+i*.22,pop(63+i*3),.12,'pigmen betah muncul')
fx(27.05,whoosh(),.15,'kembali ke pipi');fx(27.75,sret(.25),.08,'kartu masuk');fx(27.95,thud(),.2,'kartu menempel');fx(28.05,pop(72),.07,'nama 1');fx(28.65,pop(76),.07,'nama 2')
fx(30.62,whoosh(),.18,'sapuan ke dunia jari');fx(31.0,down(),.09,'jari raksasa datang');fx(31.35,thud(),.4,'jari datang');fx(31.4,kring(),.06,'sirene');fx(31.45,sirene(3.75),.034,'alarm berbunyi')
fx(33.12,cemplung(.28),.24,'dipencet 1');fx(33.8,cemplung(.28),.24,'dipencet 2');fx(34.2,boing(110,.6),.2,'membengkak')
for i in range(5):fx(34.57+i*.09,pop(60+i*2),.08,'bekas bermunculan')
fx(34.12,pop(76),.05,'tolok 1');fx(34.77,pop(79),.05,'tolok 2')
fx(35.1,whoosh(),.12,'palang jatuh');fx(35.36,thud(),.55,'palang mendarat');fx(35.36,dentang(),.13,'palang mendarat');fx(35.3,boing(230),.14,'jari terpental');fx(35.75,pop(70),.1,'jerawat lega');fx(36.05,ding(),.05,'aman')
fx(36.55,whoosh(),.17,'sapuan kembali');fx(37.35,pop(74),.09,'telunjuk')
fx(40.5,boing(260),.11,'niacinamide muncul');fx(40.6,ding(),.06,'label');fx(41.65,boing(300),.11,'alpha arbutin muncul');fx(41.75,ding(),.06,'label')
fx(41.95,sret(.4),.07,'tenda dilipat');fx(42.5,pop(56),.07,'bekas mengecil')
fx(43.05,whoosh(),.16,'masuk meja produk');fx(43.5,whoosh(),.09,'botol turun');fx(44.15,thud(),.36,'botol mendarat');fx(44.2,ding(),.1,'botol berkilau');fx(44.17,pop(60),.1,'delima 1');fx(44.32,pop(64),.1,'delima 2')
for i in range(10):fx(44.45+i*.1,pop(74+(i*3)%10),.035,'biji delima')
fx(48.25,whoosh(),.14,'kembali');fx(48.6,ding(),.06,'matahari terbit');fx(49.0,pop(70),.13,'tabir surya');fx(49.45,nada(500,1250,.6,.15)*np.hanning(int(.6*SR)),.05,'kubah pelindung');fx(49.6,pop(79),.08,'label pagi')
fx(51.6,pop(66),.11,'jerawat baru');fx(52.15,down(),.05,'tangan mendekat');fx(52.98,peluit(),.05,'peluit STOP');fx(53.0,thud(),.32,'papan JANGAN');fx(53.2,whoosh(),.1,'tangan ditarik')
fx(54.4,pop(60),.07,'jerawat pergi')
for a in(55.0,55.18):fx(a,pop(76),.13,'tombol')
print('\n'.join(f'{a:6.2f} {b}' for a,b in sorted(L)))
d=np.convolve(np.repeat(env,hop)[:N],np.ones(SR//5)/(SR//5),'same');d=np.pad(d,(0,N-len(d)))
x=np.tanh(v/np.abs(v).max()*.92+m*(1-.45*d)+s*(1-.3*d));k=SR//4;x[-k:]*=np.linspace(1,0,k)**.7;x*=.9/np.abs(x).max()
with wave.open(os.path.join(ROOT,'public','bekas_audio.wav'),'wb') as o:
    o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((x*32767).astype('<i2').tobytes())
print('ok',NF,DUR)
