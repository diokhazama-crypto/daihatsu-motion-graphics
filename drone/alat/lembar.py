# lembar.py <grade.txt|-> <hasil.jpg> <foto...> : susun banyak foto jadi satu lembar kecil berlabel (hemat: satu gambar, bukan banyak)
import sys,subprocess,os,tempfile,cv2,numpy as np
g,o,*f=sys.argv[1:]; g=open(g).read() if g!='-' and os.path.exists(g) else 'null'; a=[]; L=330 if len(f)>4 else 400
with tempfile.TemporaryDirectory() as d:
    for i,x in enumerate(f):
        subprocess.run(['ffmpeg','-v','error','-y','-i',x,'-filter_complex',g,'-frames:v','1',f'{d}/{i}.png'],check=True); m=cv2.imread(f'{d}/{i}.png'); m=cv2.resize(m,(L,round(L*m.shape[0]/m.shape[1])),interpolation=3)
        cv2.putText(m,os.path.basename(x)[:-4],(6,26),0,.8,(0,0,255),2); a.append(m)
k=min(len(a),6); a+=[np.zeros_like(a[0])]*(-len(a)%k); cv2.imwrite(o,np.vstack([np.hstack(a[i:i+k]) for i in range(0,len(a),k)]),[1,85]); print(o)
