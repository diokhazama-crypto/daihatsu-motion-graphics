import json,math,io,sys,os,numpy as np,concurrent.futures as cf
from PIL import Image; import gm
P={r[0]:r for r in json.load(open('ref/pano.json'))}
LA0,LO0=-1.9105,116.19905
def xy(la,lo): return (lo-LO0)*111320*math.cos(math.radians(LA0)),(la-LA0)*110574
def load(pid,z=5):
    f=f'ref/p5_{pid}.jpg'
    if os.path.exists(f): return Image.open(f)
    nx,ny=2**z,2**(z-1); im=Image.new('RGB',(512*nx,512*ny))
    def g(a):
        for _ in range(3):
            try: return im.paste(Image.open(io.BytesIO(gm.get(f"https://streetviewpixels-pa.googleapis.com/v1/tile?cb_client=maps_sv.tactile&panoid={pid}&x={a[0]}&y={a[1]}&zoom={z}"))),(512*a[0],512*a[1]))
            except Exception: pass
        print('gagal',pid,a)
    with cf.ThreadPoolExecutor(10) as p: list(p.map(g,[(i,j) for i in range(nx) for j in range(ny)]))
    im.save(f,quality=92); return im
def view(pid,yaw,pitch,fov,w,h,out):
    a=np.asarray(load(pid)); H,W=a.shape[:2]; hd=P[pid][4]; f=w/2/math.tan(math.radians(fov/2))
    x,y=np.meshgrid(np.arange(w)-w/2,h/2-np.arange(h)); p=math.radians(pitch); Y=f*math.cos(p)-y*math.sin(p); Z=f*math.sin(p)+y*math.cos(p)
    az=np.degrees(np.arctan2(x,Y))+yaw-hd; el=np.arctan2(Z,np.hypot(x,Y)); u=((az/360+.5)%1*W).astype(int)%W; v=np.clip((.5-el/math.pi)*H,0,H-1).astype(int)
    Image.fromarray(a[v,u]).save(out,quality=90)
if __name__=='__main__':
    def j(a): pid,yaw,pitch,fov,out=a; view(pid,yaw,pitch,fov,1100,800,f'ref/{out}.jpg')
    J=[]
    for l in sys.argv[1:]:
        k,pt,fov,out=l.split(',')[:4]; pid=[p for p in P if p.startswith(k)][0]; x,y=xy(P[pid][2],P[pid][3]); yaw=math.degrees(math.atan2(-x,-y)); yaw+=float(l.split(',')[4]) if l.count(',')>3 else 0
        J.append((pid,yaw,float(pt),float(fov),out)); print(out,pid,'xy',round(x),round(y),'yaw',round(yaw),P[pid][5])
    with cf.ThreadPoolExecutor(3) as p: list(p.map(j,J))
