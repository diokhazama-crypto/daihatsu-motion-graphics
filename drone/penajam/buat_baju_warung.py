# baju biasa untuk penjual & pengunjung kedai: warna kaus diganti, logo & lis dihapus. pakai: python buat_baju_warung.py <data makehuman> <folder tx>
import cv2,numpy as np,sys,glob
D,TX=sys.argv[1:3]
def kaus(sumber,hasil,warna):
    i=cv2.resize(cv2.imread(glob.glob(f'{D}/clothes/{sumber}/*diffuse*')[0])[...,:3],(1536,1536),interpolation=cv2.INTER_AREA); h=cv2.cvtColor(i,cv2.COLOR_BGR2HSV); g=cv2.cvtColor(i,cv2.COLOR_BGR2GRAY).astype('f4')
    biru=(abs(h[...,0].astype(int)-107)<9)&(h[...,1]>130); md=float(np.median(g[:600][biru[:600]])); g[~biru]=md; g=cv2.bilateralFilter(g,7,30,5); r=np.clip(1+(g/md-1)*.8,.6,1.25)[...,None]; o=i.copy(); m=np.zeros(i.shape[:2],bool); m[:622]=1
    m[:,1150:]=1; o[m]=(r*np.array(warna[::-1],'f4')).clip(0,255).astype('u1')[m]; cv2.imwrite(f'{TX}/{hasil}.jpg',o,[1,94])
def geser(sumber,hasil,dh,ks,kv):
    h=cv2.cvtColor(cv2.imread(f'{TX}/{sumber}.jpg'),cv2.COLOR_BGR2HSV).astype('f4'); a=(np.arange(h.shape[0])[:,None]<h.shape[0]*.41)|((h[...,0]<22)&(h[...,1]>25)); h[a,0]=(h[a,0]+dh)%180; h[a,1]*=ks; h[a,2]*=kv; cv2.imwrite(f'{TX}/{hasil}.jpg',cv2.cvtColor(h.clip(0,255).astype('u1'),cv2.COLOR_HSV2BGR),[1,94])
kaus('male_casualsuit04','v1',(86,98,70)); kaus('male_casualsuit04','v2',(172,92,58)); kaus('male_casualsuit04','v3',(222,214,198)); geser('f2','v4',55,1.1,.85); geser('m3','v5',0,1,1)
