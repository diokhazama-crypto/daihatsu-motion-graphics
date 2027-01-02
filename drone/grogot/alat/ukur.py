import json,math,numpy as np,sys,concurrent.futures as cf
from PIL import Image, ImageDraw; import pers
# ubah lat/lon -> meter kerangka masjid; O ditentukan dari piksel satelit z20 (1215,922) relatif titik (1023.2,929.3)
La,Lo=-1.9104533,116.1989583; B=math.radians(23.3)
def lok(pid):
    r=pers.P[pid]; E=(r[3]-Lo)*111320*math.cos(math.radians(La))-(1215-1023.2)*.1492; N=(r[2]-La)*110574+(922-929.3)*.1492
    return E*math.sin(B)+N*math.cos(B),-E*math.cos(B)+N*math.sin(B)
def muka(k,arah,bid,u0,u1,z0,z1,ppm,out,tc=2.4,g=5):   # bidang tegak: arah 'y' (lihat +y), 'x-' (lihat -x), 'x+', 'y-'
    pid=[p for p in pers.P if p.startswith(k)][0]; x,y=lok(pid); a=np.asarray(pers.load(pid)); H,W=a.shape[:2]; r=pers.P[pid]
    w,h=int((u1-u0)*ppm),int((z1-z0)*ppm); U,Z=np.meshgrid(u0+np.arange(w)/ppm,z1-np.arange(h)/ppm)
    X,Y={'y':(U,0*U+bid),'y-':(-U,0*U+bid),'x-':(0*U+bid,U),'x+':(0*U+bid,-U)}[arah]; dx,dy=X-x,Y-y
    brg=np.degrees(np.arctan2(dx*math.sin(B)-dy*math.cos(B),dx*math.cos(B)+dy*math.sin(B)))
    hd=r[4]; az=brg-hd; el=np.arctan2(Z-tc,np.hypot(dx,dy))
    im=Image.fromarray(a[np.clip((.5-el/math.pi)*H,0,H-1).astype(int),((az/360+.5)%1*W).astype(int)%W]); d=ImageDraw.Draw(im)
    for q in range(math.ceil(u0/g),int(u1//g)+1): p=(q*g-u0)*ppm; d.line((p,0,p,h),fill=(255,0,0) if q%2==0 else (255,160,160)); d.text((p+2,2),str(q*g),fill=(200,0,0))
    for q in range(math.ceil(z0/g),int(z1//g)+1): p=(z1-q*g)*ppm; d.line((0,p,w,p),fill=(0,0,255) if q%2==0 else (150,150,255)); d.text((2,p+2),str(q*g),fill=(0,0,200))
    im.save(f'ref/u_{out}.jpg',quality=92); print(out,pid,'kamera',round(x,1),round(y,1),pers.P[pid][5])
if __name__=='__main__':
    J=[('sJQl','y',2,-42,42,-2,46,20,'depan'),('P4pS','x-',26,-8,62,-2,46,18,'samping'),('Hm7A','y',-41,-75,-30,-1,16,26,'gapuraL'),('pNCQ','y',-41,-75,45,-1,20,14,'gapura2'),('T8Kv','y-',-128,-45,45,-10,10,16,'sungai')]
    with cf.ThreadPoolExecutor(3) as p: [f.result() for f in [p.submit(muka,*j) for j in J]]
    im=Image.new('RGB',(1680,1560)); a,b=Image.open('ref/u_gapura2.jpg'),Image.open('ref/u_sungai.jpg'); c=Image.open('ref/u_gapuraL.jpg'); im.paste(a,(0,0)); im.paste(b,(0,300)); im.paste(c,(0,630)); im.crop((0,0,1680,1080)).save('ref/u_lain.jpg',quality=92)
