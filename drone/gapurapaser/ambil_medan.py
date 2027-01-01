"""Tinggi tanah (ubin terrarium Amazon S3 elevation-tiles-prod) + tutupan lahan (kelas dari citra satelit, resolusi 4 m) -> medan.npz
python ambil_medan.py <mosaik satelit 0,5 m/px, E -260..560 N 130..-1330>   Titik nol = Gapura Tana Paser (-1.860268, 116.174265); x = timur, y = utara, meter."""
import sys,math,io,urllib.request,numpy as np; from PIL import Image,ImageFilter
LA,LO=-1.860268,116.174265; z=14; n=2**z
def px(x,y): la,lo=LA+y/110574,LO+x/111320; return (lo+180)/360*n*256,(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*n*256
C={}
def tinggi(px_,py_):
    k=(int(px_//256),int(py_//256))
    if k not in C: a=np.array(Image.open(io.BytesIO(urllib.request.urlopen(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{k[0]}/{k[1]}.png',timeout=30).read())).convert('RGB'),float); C[k]=a[...,0]*256+a[...,1]+a[...,2]/256-32768
    return C[k][int(py_%256),int(px_%256)]
X=np.arange(-800,1001,10); Y=np.arange(-2100,701,10); H=np.array([[tinggi(*px(x,y)) for x in X] for y in Y])
s=4; k=np.exp(-.5*(np.arange(-14,15)/s)**2); k/=k.sum(); f=lambda a,ax:np.apply_along_axis(lambda v:np.convolve(np.pad(v,14,'edge'),k,'valid'),ax,a); H=f(f(H,0),1)      # haluskan 40 m: buang tajuk pohon dari data
im=Image.open(sys.argv[1]).convert('RGB').filter(ImageFilter.MedianFilter(5)); w,h=im.width//8,im.height//8; a=np.array(im.resize((w,h),Image.BOX),float); r,g,b=a[...,0],a[...,1],a[...,2]; L=a.mean(2)
K=np.zeros((h,w),'u1'); K[(g-r>14)&(L<98)]=2; K[(g-r>5)&(K==0)&(L<125)]=1; K[(b-g>1)&(g-r>18)]=3      # 0 terbuka, 1 semak, 2 hutan, 3 air
np.savez_compressed('medan.npz',H=H.astype('f4'),hx=X,hy=Y,K=K); print(H.min(),H.max(),[(K==i).mean().round(2) for i in range(4)]); Image.fromarray(np.array([[170,140,110],[120,170,80],[20,90,30],[40,90,200]],'u1')[K]).resize((w*3,h*3),0).save(sys.argv[1]+'.kelas.png')
