# terapkan SELISIH potongan (out/tambal = lantai baru, out/tambal_lama = lantai lama) ke out/frames60; asli disimpan di out/f60_lantai_lama
# potongan: KOTAK=0,0.4444444,0.3333333,0.5208333 -> mulai piksel (0,1472) di frame 1728x3072
import cv2,glob,os,shutil,sys,numpy as np
uji='uji' in sys.argv; os.makedirs('out/f60_lantai_lama',exist_ok=True); Y=1472
for p in sorted(glob.glob('out/tambal/?????.jpg')):
    n=os.path.basename(p); q='out/frames60/'+n; asli='out/f60_lantai_lama/'+n; l='out/tambal_lama/'+n
    if not os.path.exists(l): continue
    d=cv2.imread(p).astype(np.float32)-cv2.imread(l).astype(np.float32); h,w=d.shape[:2]
    b=cv2.imread(asli if os.path.exists(asli) else q).astype(np.float32)
    t=np.abs(d).max(2); k=cv2.GaussianBlur(cv2.dilate((t>8).astype(np.float32),np.ones((9,9))),(0,0),3); d*=np.minimum(k*2,1)[...,None]
    print(n,'berubah',int((t>12).sum()),'di tepi',int((np.concatenate([t[:4].ravel(),t[-4:].ravel(),t[:,-4:].ravel()])>8).sum()),flush=True)
    if not os.path.exists(asli) and not uji: shutil.copy2(q,asli)
    b[Y:Y+h,:w]+=d; o=('out/tambal_uji/' if uji else 'out/frames60/')+n; os.makedirs(os.path.dirname(o),exist_ok=True)
    cv2.imwrite(o+'.t.jpg',b.round().clip(0,255).astype(np.uint8),[1,96]); os.replace(o+'.t.jpg',o)
