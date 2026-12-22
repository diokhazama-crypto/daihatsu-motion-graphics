"""Ambil waktu tiap kata dari caption video acuan + gerak mulut dari suaranya + musik latar.
Masukan: assets/skincare_ref.mp4 -> src/skincare/data.json, public/skincare_audio.wav"""
import os
from build_animasi import ROOT, SR, load, noise, pluck, pop, shaker, tt, whoosh, ding, thud, down, bass, hz
import wave
REF=os.path.join(ROOT,'assets','skincare_ref.mp4')
import subprocess,sys,json,numpy as np
from collections import deque
W,H=270,60
T="""Pengen punya kulit sehat?|Tapi gaji belum mendukung|skincare sepuluh langkah?|Tenang.|Kamu nggak harus menghabiskan|jutaan rupiah setiap bulan.|Untuk kamu yang sibuk bekerja,|antar anak, belanja,|sampai panas-panasan di jalan,|cukup fokus pada|tiga kebutuhan dasar kulit.|Pagi hari,|bersihkan wajah secara lembut.|Gunakan pelembap|sesuai jenis kulit,|lalu sunscreen|sebelum beraktivitas.|Malam hari,|bersihkan sisa makeup,|sunscreen, minyak, dan kotoran,|kemudian gunakan pelembap.|Tapi bagaimana dengan toner,|serum, essence,|dan masker wajah?|Produk tambahan boleh digunakan|sesuai kebutuhan kulit|dan anggaran kamu.|Yang penting adalah konsisten|menjalankan perawatan dasarnya.|Jangan sampai wajah glowing,|tapi dompet mengalami dehidrasi.|Kok baru ngeh, kan?|Jangan lupa follow dan share|untuk tips kecantikan hemat lainnya."""
words=[(i,w) for i,l in enumerate(T.split('|')) for w in l.split()]
raw=subprocess.run(['ffmpeg','-v','error','-i',REF,'-vf',f'crop=1080:240:0:1460,scale={W}:{H}:flags=area,format=gray','-f','rawvideo','-'],capture_output=True).stdout
a=np.frombuffer(raw,np.uint8).reshape(-1,H,W); seq=[]
for f,im in enumerate(a):
    d=im<90; best=None
    for r in (0,1):                      # dua baris caption
        b=d[r*21+0:r*21+30] if r==0 else d[27:52]
        c=b.mean(0)>.42; xs=np.where(c)[0]   # kolom pil solid
        if len(xs)>6:
            sp=(r,int(xs[0]),int(xs[-1])); n=len(xs)
            if best is None or n>best[1]: best=(sp,n)
    seq.append(best[0] if best else None)
ev=[];cur=None
for f,s in enumerate(seq):
    if s is None: continue
    if cur is None or s[0]!=cur[0] or abs(s[1]-cur[1])>5 and abs(s[2]-cur[2])>5: ev.append([f,s]); cur=s
    else: cur=s

assert len(ev)==len(words),(len(ev),len(words))
FPS=60;NF=len(a);DUR=NF/FPS
ts=[f/FPS for f,_ in ev]+[DUR]
W_=[{"w":w,"l":l,"s":round(ts[i],3),"e":round(min(ts[i+1],DUR-.05),3)} for i,(l,w) in enumerate(words)]
v=load(REF);v=np.pad(v,(0,max(0,int(DUR*SR)-len(v))))[:int(DUR*SR)]
hop=SR//FPS;env=np.array([np.sqrt((v[max(0,i*hop-hop):i*hop+hop*2]**2).mean()) for i in range(NF)])
env=np.clip((20*np.log10(env+1e-6)+38)/22,0,1)
env=np.convolve(env,[.2,.6,.2],'same')
VO={'a':0,'i':1,'u':2,'e':3,'o':4};mouth=[]
for f in range(NF):
    t=f/FPS;w=next((x for x in W_ if x['s']<=t<x['e']),None)
    if not w: mouth.append([0,0]);continue
    s=[c for c in w['w'].lower() if c.isalpha()];k=(t-w['s'])/(w['e']-w['s'])*len(s)
    vs=[(j+.5,c) for j,c in enumerate(s) if c in VO] or [(0,'a')];j,c=min(vs,key=lambda q:abs(q[0]-k))
    near=max(0,1-abs(j-k)/1.6);mouth.append([VO[c],round(float(env[f]*(.35+.65*near)),2)])
json.dump({"fps":FPS,"frames":NF,"words":W_,"mouth":mouth},open(os.path.join(ROOT,'src','skincare','data.json'),'w'))
# --- audio: suara asli + musik lembut yang mengecil saat bicara
N=len(v);m=np.zeros(N)
def put(t,x,g):
    i=max(0,int(t*SR));x=x[:max(0,N-i)]*g;m[i:i+len(x)]+=x
ch=[(41,(57,60,64,67)),(43,(59,62,64,67)),(40,(55,59,62,67)),(45,(57,60,64,67))]
for k in range(int(DUR/.3)-3):
    r,tr=ch[(k//8)%4];e=k%8;put(k*.3,pluck(tr[[0,2,1,3,2,1,3,2][e]],1.1),.10)
    if e in(0,5):put(k*.3,bass(r),.16)
    put(k*.3,shaker(),.02)
for t in(4.58,7.85,9.0,9.98,12.28,14.95,17.43,19.55,21.7,25.78,27.8,33.38,37.03,39.83,43.43):put(t-.25,whoosh(),.10)
for t in(5.95,6.2,6.62,13.07,13.53,14.02,29.23,29.7,30.47,31.95,34.6,37.4,37.95,38.5,39.05,45.0,45.52):put(t,pop(79),.13)
put(2.7,thud(),.2);put(41.62,down(),.12);put(42.83,thud(),.25);put(44.0,ding(),.1)
vv=v/np.abs(v).max()*.9;d=np.convolve(np.repeat(env,hop)[:N] if NF*hop>=N else np.pad(np.repeat(env,hop),(0,N-NF*hop)),np.ones(SR//5)/(SR//5),'same')
x=np.tanh(vv+m*(1-.45*d));x[-SR//4:]*=np.linspace(1,0,SR//4);x*=.9/np.abs(x).max()
with wave.open(os.path.join(ROOT,'public','skincare_audio.wav'),'wb') as w:
    w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('<i2').tobytes())
print('ok',NF,DUR)
