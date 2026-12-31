# potongan foto samping motor asli -> alfa + peta tebal (npz) untuk dibentuk jadi benda 3D di motor.py
import cv2,numpy as np,sys
SRC,OUT=sys.argv[1:3]
#  nama: (berkas, poros belakang, poros depan, jari-jari roda px, jarak sumbu m, batas atas setang px, menghadap kanan?)
M=dict(scoopy=('scoopy_8209038-1',(657,472),(205,472),82,1.251,None,False),nmax=('nmax_8746016-1',(157,462),(786,462),106,1.340,None,True),vario=('vario_7868662-4',(711,512),(231,512),82,1.278,None,False),stylo=('stylo_8064118-0',(250,430),(700,430),86,1.275,None,True))
def tepi(rgba,m):                      # tepi siluet foto gelap/tipis: di bidang lebar pakai warna bagian dalamnya supaya tidak jadi garis hitam saat dibentuk 3D
    bk=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(61,61))); inti=cv2.erode(bk,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(35,35))); _,lab=cv2.distanceTransformWithLabels(1-inti,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); ys,xs=np.where(inti>0); L=np.zeros((lab.max()+1,3),np.uint8); hal=cv2.GaussianBlur(rgba[...,:3],(0,0),2); L[lab[ys,xs]]=hal[ys,xs]
    isi=cv2.GaussianBlur(L[lab],(0,0),2.5); k=cv2.GaussianBlur((cv2.dilate(bk,np.ones((9,9)))-inti).clip(0,1).astype(np.float32),(0,0),2)[...,None]*(cv2.dilate(bk,np.ones((9,9)))[...,None]); o=rgba.copy(); o[...,:3]=(o[...,:3]*(1-k)+isi*k).astype('uint8'); return o
for n,(f,rb,rd_,R,wb,_,kn) in M.items():
    im=cv2.imread(f'{SRC}/{f}.jpg'); im=cv2.resize(im,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC); H,W=im.shape[:2]; rb,rd_=np.array(rb)*2,np.array(rd_)*2; R*=2
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)[int(rb[1])-int(R*1.25):int(rb[1])+int(R*1.25)]
    bg=np.median(np.concatenate([im[:,4:60],im[:,-60:-4]],1),1)[:,None]; bg=cv2.GaussianBlur(bg.astype(np.float32),(1,0+31),0); df=np.abs(im.astype(float)-bg).max(2); sat=im.max(2).astype(int)-im.min(2)
    m=(df>34)|((sat>26)&(df>18)); yb=max(rb[1],rd_[1])+R
    yy,xx=np.mgrid[:H,:W]; roda=[np.hypot(xx-c[0],yy-c[1]) for c in (rb,rd_)]; dkt=(roda[0]<R*1.03)|(roda[1]<R*1.03)
    m&=~((yy>yb-R*.42)&~dkt); m&=yy<yb+4; m=cv2.morphologyEx(m.astype('uint8'),cv2.MORPH_OPEN,np.ones((3,3))); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5)))
    k,l,s,_c=cv2.connectedComponentsWithStats(m); m=(l==1+np.argmax(s[1:,4])).astype('uint8')
    lub=1-m; k,l,s,_c=cv2.connectedComponentsWithStats(lub,connectivity=4)
    for i in range(1,k):
        if s[i,4]<260: m[l==i]=1
    px=wb/abs(rb[0]-rd_[0]); a=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.1); d=cv2.distanceTransform(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((25,25))),cv2.DIST_L2,5)*px
    ro=np.minimum(roda[0],roda[1])<R*1.02; ban=ro&(yy>rb[1]-R*.25)
    lebar=np.full((H,W),.165,np.float32); lebar[ban]=.058; lebar=cv2.GaussianBlur(lebar,(0,0),16); r=np.where(ban,.035,.13); t=np.clip(d/r,0,1); w=lebar*np.sqrt(np.clip(1-(1-t)**2,0,1)); w=cv2.GaussianBlur(w.astype(np.float32),(0,0),3)
    # tebal bodi dari persamaan Poisson bertapis: kubah mulus tanpa rusuk di tengah (bodi tidak bergelombang)
    q=4; mk=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((25,25)))[::q,::q].astype(np.float32); L_=cv2.GaussianBlur(np.where(ban,.020,.055).astype(np.float32),(0,0),14)[::q,::q]/(px*q); u=np.zeros_like(mk); k_=1/L_**2
    for _ in range(2600): u=(np.roll(u,1,0)+np.roll(u,-1,0)+np.roll(u,1,1)+np.roll(u,-1,1)+1)/(4+k_)*mk
    w=cv2.GaussianBlur(cv2.resize(lebar[::q,::q]*np.sqrt(np.clip(u*k_,0,1)),(W,H),interpolation=cv2.INTER_CUBIC),(0,0),5)
    rgb=im.copy(); isi=cv2.inpaint(cv2.resize(im,None,fx=.5,fy=.5),cv2.resize((1-cv2.erode(m,np.ones((5,5)))),None,fx=.5,fy=.5,interpolation=cv2.INTER_NEAREST),3,cv2.INPAINT_TELEA); isi=cv2.resize(isi,(W,H)); e=cv2.erode(m,np.ones((3,3)))[...,None]; rgb=np.where(e>0,im,isi)
    ys,xs=np.where(m); y0,y1,x0,x1=ys.min()-6,ys.max()+6,xs.min()-6,xs.max()+6; out=np.dstack([rgb,(a*255).astype('uint8')])[y0:y1,x0:x1]; rodam=(np.minimum(roda[0],roda[1])<R*1.06).astype('uint8'); mt=(m*(1-rodam))[y0:y1,x0:x1]; out=tepi(out,mt); hl=cv2.bilateralFilter(cv2.bilateralFilter(out[...,:3].copy(),13,34,11),13,30,11); kr_=cv2.GaussianBlur(((out[...,:3].max(2).astype(int)-out[...,:3].min(2)>70)).astype(np.float32),(0,0),3)[...,None]*.8; out[...,:3]=(out[...,:3]*(1-kr_)+hl*kr_).astype('uint8'); bk=cv2.dilate(cv2.morphologyEx(mt,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41))),np.ones((19,19))); dr=np.minimum(roda[0],roda[1])[y0:y1,x0:x1]; bn=(dr>R*.80)&(dr<R+9)&(m[y0:y1,x0:x1]>0)|(dr>R*.93)&(dr<R+9)&(yy[y0:y1,x0:x1]>rb[1]-R*.2)&(cv2.dilate(m,np.ones((9,9)))[y0:y1,x0:x1]>0); out[...,:3][(dr>R*.985)&bn]=(24,24,25); out[...,3]=np.maximum(out[...,3],np.where((bk>0)|bn,255,0).astype('uint8')); print(n,'potong',x0,y0); st=4; w=np.where(m>0,w,0); np.savez_compressed(f'{OUT}/motor_{n}.npz',w=w[y0:y1:st,x0:x1:st].astype('f2'),px=px*st,cx=((rb[0]+rd_[0])/2-x0)*px,base=(yb-y0)*px,kanan=kn,size=out.shape[:2]); 
    # tekstur ganda: kiri = foto, kanan = sisi seberang (tulisan merek dibalik lagi supaya tetap terbaca); + varian warna resmi
    TL=dict(scoopy=[(1088,488,88,30,-3)],nmax=[(372,449,84,34,19),(1306,403,30,30,0)],stylo=[(506-x0,620-y0,82,28,8)],vario=[(1064,373,112,34,-27),(319,396,46,22,-10)])[n]; bal=out.copy()
    for cx_,cy_,a_,b_,sd in TL:
        t=np.radians(sd); u=np.array([np.cos(t),np.sin(t)]); yy2,xx2=np.mgrid[:out.shape[0],:out.shape[1]].astype(np.float32); dx,dy=xx2-cx_,yy2-cy_; p1=dx*u[0]+dy*u[1]; p2=-dx*u[1]+dy*u[0]; mx,my=xx2-2*p1*u[0],yy2-2*p1*u[1]; ref=cv2.remap(out,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR); k_=np.clip(np.minimum((a_-abs(p1))/8,(b_-abs(p2))/8),0,1)[...,None]; bal=(bal*(1-k_)+ref*k_).astype('uint8'); bal[...,3]=out[...,3]
    cv2.imwrite(f'{OUT}/motor_{n}2.png',np.hstack([out,bal]))
    if n=='nmax':
        def biru(q):
            v=q[...,:3].max(2).astype(float)/255; yy3,xx3=np.mgrid[:q.shape[0],:q.shape[1]]; ok=np.minimum(np.hypot(xx3+x0-rb[0],yy3+y0-rb[1]),np.hypot(xx3+x0-rd_[0],yy3+y0-rd_[1]))>R*1.05; hv=cv2.cvtColor(q[...,:3],cv2.COLOR_BGR2HSV); mk=(np.clip((v-.27)/.12,0,1)*ok*(hv[...,1]<70)*(v<.75)).astype(np.float32); mk=cv2.GaussianBlur(mk,(0,0),2)[...,None]; o=q.copy(); o[...,:3]=np.clip(q[...,:3]*(1-mk)+255*mk*v[...,None]*np.array((.62,.40,.24))*1.45,0,255); return o
        A,B_=biru(out),biru(bal)
    elif n=='stylo': print(n); continue
    else:                             # varian warna dari foto resmi warna lain dengan bingkai yang sama
        im2=cv2.imread(SRC+'/'+dict(scoopy='scoopy_8209038-2',vario='vario_7868662-3')[n]+'.jpg'); im2=cv2.resize(im2,(W,H),interpolation=cv2.INTER_CUBIC)[y0:y1,x0:x1]; m2=cv2.erode(m,np.ones((5,5)))[y0:y1,x0:x1]; A=np.dstack([im2,out[...,3]]); A[...,:3][m2==0]=(A[...,:3][m2==0]*.55).astype('uint8'); A=tepi(A,mt); B_=A.copy()
        for cx_,cy_,a_,b_,sd in TL:
            t=np.radians(sd); u=np.array([np.cos(t),np.sin(t)]); yy2,xx2=np.mgrid[:A.shape[0],:A.shape[1]].astype(np.float32); p1=(xx2-cx_)*u[0]+(yy2-cy_)*u[1]; p2=-(xx2-cx_)*u[1]+(yy2-cy_)*u[0]; ref=cv2.remap(A,(xx2-2*p1*u[0]).astype(np.float32),(yy2-2*p1*u[1]).astype(np.float32),cv2.INTER_LINEAR); k_=np.clip(np.minimum((a_-abs(p1))/8,(b_-abs(p2))/8),0,1)[...,None]; B_=(B_*(1-k_)+ref*k_).astype('uint8')
    cv2.imwrite(f'{OUT}/motor_{n}b2.png',np.hstack([A,B_])); print(n,out.shape,'panjang',round((x1-x0)*px,2),'tinggi',round((yb-y0)*px,2))
