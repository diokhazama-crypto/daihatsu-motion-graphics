"""Pola ukiran panel Dayak sesuai foto gedung asli: medali segi enam berukir rapat, selang-seling dengan setengah segi enam di tepi.
python rinci/ukir_dayak.py -> rinci/ukir.json : daftar lubang dalam satuan lebar panel (x 0..1, y 0..TINGGI). Perlu shapely."""
import json, math, os
from shapely.geometry import Polygon, LineString, Point, box
from shapely.ops import unary_union
from shapely import affinity as A
T=6.55; A_=.44; HH=1.02; BH=.56; PER=3.10      # tinggi panel, setengah lebar & tinggi segi enam, setengah tinggi sisi tegak, jarak ulang
hexa=Polygon([(0,HH),(A_,BH),(A_,-BH),(0,-HH),(-A_,-BH),(-A_,BH)]).buffer(-.012)
def ikal(x,y,r,a,d,pj=1.12):      # sulur: spiral menebal di pangkal
    G=[]; n=16
    for k in range(n):
        u=k/n; v=(k+1)/n; f=lambda u:(x+r*(1-.72*u)*math.cos(a+d*u*pj*2*math.pi),y+r*(1-.72*u)*math.sin(a+d*u*pj*2*math.pi)); G.append(LineString([f(u),f(v)]).buffer(r*(.24-.10*u),quad_segs=2))
    return unary_union(G)
def daun(x,y,L,w,a): return A.translate(A.rotate(Polygon([(0,0),(L*.35,w),(L*.75,w*.6),(L,0),(L*.75,-w*.6),(L*.35,-w)]).buffer(.011,quad_segs=2),a,origin=(0,0),use_radians=True),x,y)
q=[]      # seperempat medali; dicerminkan empat arah
for x,y,r,a,d in ((.120,.235,.070,-1.9,1),(.285,.120,.075,2.6,-1),(.300,.335,.080,3.6,1),(.115,.440,.066,-.6,1),(.315,.540,.066,-2.2,-1),(.110,.640,.062,-1.2,1),(.235,.700,.044,2.4,-1)): q.append(ikal(x,y,r,a,d))
for x,y,L,w,a in ((.030,.100,.10,.026,1.10),(.085,.030,.12,.026,.28),(.205,.225,.09,.020,.9),(.200,.425,.09,.020,1.3),(.030,.330,.08,.018,1.2),(.030,.530,.08,.018,1.3),(.385,.215,.10,.018,1.45),(.390,.440,.09,.016,1.5),(.030,.740,.12,.020,1.25),(.120,.760,.09,.018,1.9),(.215,.580,.07,.018,1.2)): q.append(daun(x,y,L,w,a))
R=[]; 
for s in q: R.append(s.difference(unary_union([r.buffer(.014) for r in R]))) if R else R.append(s)
q=A.scale(unary_union(R),1.10,1.12,origin=(0,0)).intersection(box(.012,.012,1,2)); m=unary_union([q,A.scale(q,-1,1,origin=(0,0)),A.scale(q,1,-1,origin=(0,0)),A.scale(q,-1,-1,origin=(0,0)),Point(0,0).buffer(.045,quad_segs=5)]).intersection(hexa)
H=[]; bidang=box(.045,.10,.955,T-.10); y0=T/2
for k in range(-2,3):
    H.append(A.translate(m,.5,y0+k*PER)); H+= [A.translate(m,x,y0+(k+.5)*PER) for x in (0,1)]
g=unary_union(H).intersection(bidang).buffer(-.002); L=[]
for p in getattr(g,'geoms',[g]):
    p=Polygon(p.exterior).simplify(.0022)
    if p.area>.00012: L.append([[round(a,4),round(b,4)] for a,b in p.exterior.coords[:-1]])
json.dump(dict(tinggi=T,lubang=L),open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ukir.json'),'w'),separators=(',',':')); print(len(L),sum(map(len,L)))
if __name__=='__main__' and os.environ.get('LIHAT'):
    from PIL import Image, ImageDraw
    S=220; im=Image.new('RGB',(S,int(S*T)),'white'); d=ImageDraw.Draw(im); [d.polygon([(a*S,(T-b)*S) for a,b in P],fill=(40,40,40)) for P in L]; im.save(os.environ['LIHAT'])
