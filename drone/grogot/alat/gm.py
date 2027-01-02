import sys,math,io,json,re,subprocess,concurrent.futures as cf
U="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36"
def get(u): return subprocess.run(["curl","-sS","-m","30","-A",U,u],capture_output=True).stdout
from PIL import Image
def sat(lat,lon,z,n,out):
    k=2**z; x=(lon+180)/360*k; y=(1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*k
    x0,y0=int(x)-n//2,int(y)-n//2; im=Image.new("RGB",(256*n,256*n))
    def f(a):
        i,j=a; d=get(f"https://mt{(i+j)%4}.google.com/vt/lyrs=s&x={x0+i}&y={y0+j}&z={z}")
        try: im.paste(Image.open(io.BytesIO(d)).convert("RGB"),(256*i,256*j))
        except Exception as e: print("x",i,j,d[:80])
    with cf.ThreadPoolExecutor(8) as p: list(p.map(f,[(i,j) for i in range(n) for j in range(n)]))
    im.save(out); print(out,"m/px",156543.03*math.cos(math.radians(lat))/k,"titik di",(x-x0)*256,(y-y0)*256)
def pano(lat,lon,r=60):
    u=f"https://maps.googleapis.com/maps/api/js/GeoPhotoService.SingleImageSearch?pb=!1m5!1sapiv3!5sUS!11m2!1m1!1b0!2m4!1m2!3d{lat}!4d{lon}!2d{r}!3m10!2m2!1sid!2sID!9m1!1e2!11m4!1m3!1e2!2b1!3e2!4m10!1e1!1e2!1e3!1e4!1e8!1e6!5m1!1e2!6m1!1e2&callback=x"
    return get(u).decode("utf8","ignore")
if __name__=="__main__":
    sat(-1.9104533,116.1989583,20,6,"ref/sat20.jpg"); sat(-1.9104533,116.1989583,18,6,"ref/sat18.jpg")
    seen={}
    for a in range(-4,5):
        for b in range(-4,5):
            t=pano(-1.9102+a*.0004,116.1992+b*.0004,30)
            m=re.search(r'\[2,"([^"]{20,24})"\]',t); q=re.search(r'\[null,null,(-?1\.\d+),(116\.\d+)\]',t); d=re.findall(r'\[(20\d\d),(\d+)\]',t); h=re.search(r'\],\[[\d.]+\],\[([\d.]+),([\d.]+),([\d.]+)\]',t)
            if m and m[1] not in seen: seen[m[1]]=(q and q.groups(),d[-3:],h and h.groups()); print(m[1],seen[m[1]])
            elif not m and not seen and a==-4 and b==-4: print(t[:300])
