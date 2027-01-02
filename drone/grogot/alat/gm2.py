import re,json,sys,concurrent.futures as cf
import gm
from PIL import Image; import io
gm_get=gm.get
def sat(lat,lon,z,n,out):
    import math
    k=2**z; x=(lon+180)/360*k; y=(1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*k; x0,y0=int(x)-n//2,int(y)-n//2; im=Image.new("RGB",(256*n,256*n)); bad=0
    def f(a):
        d=gm_get(f"https://www.google.com/maps/vt?lyrs=s&x={x0+a[0]}&y={y0+a[1]}&z={z}")
        try: im.paste(Image.open(io.BytesIO(d)).convert("RGB"),(256*a[0],256*a[1])); return 0
        except Exception: return 1
    with cf.ThreadPoolExecutor(8) as p: bad=sum(p.map(f,[(i,j) for i in range(n) for j in range(n)]))
    im.save(out); print(out,"gagal",bad,"m/px",round(156543.03*math.cos(math.radians(lat))/k,4),"titik",round((x-x0)*256),round((y-y0)*256),flush=True)
def si(a):
    la,lo,t2=a
    u=f'https://www.google.com/maps/photometa/si/v1?pb=!1m4!1smaps_sv.tactile!11m2!2m1!1b1!2m4!1m2!3d{la}!4d{lo}!2d35!3m10!2m2!1sid!2sid!9m1!1e2!11m4!1m3!1e{t2}!2b1!3e2!4m10!1e1!1e2!1e3!1e4!1e8!1e6!5m1!1e2!6m1!1e2'
    t=gm_get(u).decode('utf8','ignore')
    try: j=json.loads(t[t.index('\n')+1:])
    except Exception: return None
    try:
        r=j[1] if isinstance(j[1][0],list) and len(j[1])>5 else j[1][0]
        pos=r[5][0][1]; d=r[6][7] if len(r)>6 and r[6] and len(r[6])>7 else None
        return r[1][1],r[1][0],pos[0][2],pos[0][3],round(pos[2][0],1),d,r[2][2]
    except Exception as e: return None
if __name__=="__main__":
    c=(-1.9104533,116.1989583)
    jobs=[(round(c[0]+a*.00035,6),round(c[1]+b*.00035,6),t) for a in range(-4,7) for b in range(-5,6) for t in (2,10)]
    with cf.ThreadPoolExecutor(12) as p:
        f=[p.submit(sat,*c,20,6,'ref/sat20.jpg'),p.submit(sat,*c,18,6,'ref/sat18.jpg'),p.submit(sat,*c,16,4,'ref/sat16.jpg')]
        R={r[0]:r for r in p.map(si,jobs) if r}
        [x.result() for x in f]
    json.dump(list(R.values()),open('ref/pano.json','w'))
    for r in sorted(R.values(),key=lambda r:(r[1],-r[2])): print(*r)
