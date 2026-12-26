"""Tapak bangunan, jalan & garis pantai asli (Overture Maps / OpenStreetMap, ODbL) -> drone/city.json
python make_city.py <folder geojson>. Koordinat adegan: x timur, y utara (meter), sumbu Jl. Jend. Sudirman di y~0."""
import json, math, os, random, sys
from shapely.geometry import shape, Point, LineString, Polygon
from shapely.affinity import affine_transform
from shapely.ops import unary_union
from shapely.strtree import STRtree
LON, LAT = 116.83243, -1.27698; KX = 111320*math.cos(math.radians(LAT)); KY = 110574
D = sys.argv[1]; T = lambda g: affine_transform(g, [KX,0,0,KY,-LON*KX,-LAT*KY+17])
L = lambda n: json.load(open(f"{D}/{n}.geojson"))["features"]
B, polys = [], []
for f in L("building"):
    for g in getattr(shape(f["geometry"]), "geoms", [shape(f["geometry"])]):
        g = T(g); c = g.centroid
        if abs(c.x) > 620 or c.y > 900 or g.area < 8: continue
        r = g.minimum_rotated_rectangle.exterior.coords; e = [(r[i], r[i+1]) for i in range(2)]
        w, d = [math.dist(*k) for k in e]; a = math.atan2(e[0][1][1]-e[0][0][1], e[0][1][0]-e[0][0][0]); rc = g.minimum_rotated_rectangle.centroid
        while a > math.pi/4: a -= math.pi/2; w, d = d, w
        while a < -math.pi/4: a += math.pi/2; w, d = d, w
        s = g.simplify(.3); b = g.bounds; polys.append(g)
        B.append(dict(p=[[round(q, 2) for q in k] for k in list(s.exterior.coords)[:-1]], b=[round(q,2) for q in b], c=[round(rc.x,2), round(rc.y,2)], w=round(w,2), d=round(d,2), a=round(a,4), area=round(g.area), fl=f["properties"].get("num_floors")))
R, lines = [], []; W = dict(primary=0, trunk=0, secondary=8, tertiary=7, residential=5, unclassified=5, living_street=4.5, service=4, footway=0, path=0, steps=0, pedestrian=3)
for f in L("segment"):
    if f["properties"].get("subtype") != "road": continue
    w = W.get(f["properties"].get("class"), 4); g = T(shape(f["geometry"]))
    for q in getattr(g, "geoms", [g]):
        q = q.intersection(Polygon([(-620,-170),(620,-170),(620,900),(-620,900)]))
        for q in getattr(q, "geoms", [q]):
            if q.is_empty or not w or q.geom_type != "LineString": continue
            lines.append(q.buffer(w/2)); R.append(dict(w=w, p=[[round(k,2) for k in c[:2]] for c in q.segmentize(12).coords]))
sea = unary_union([T(shape(f["geometry"])) for f in L("water") if "Polygon" in f["geometry"]["type"] and T(shape(f["geometry"])).area > 20000])
shore = []
for x in list(range(-1100,-300,20))+list(range(-300,300,5))+list(range(300,1100,20)):
    i = LineString([(x,-900),(x,60)]).intersection(sea); shore.append([x, round(max((c[1] for q in getattr(i,"geoms",[i]) for c in q.coords), default=-150), 1)])
tr = STRtree(polys); rt = STRtree(lines); rnd = random.Random(4); trees = []
for gy in range(-110, 700, 13):
    for gx in range(-560, 560, 13):
        x, y = gx+rnd.uniform(-5,5), gy+rnd.uniform(-5,5); p = Point(x,y)
        if -16 < y < 13 or (-45 < x < 109 and 0 < y < 68) or rnd.random() < .45: continue
        if polys[tr.nearest(p)].distance(p) > 2.4 and lines[rt.nearest(p)].distance(p) > 1.5 and not sea.buffer(6).contains(p): trees.append([round(x,1), round(y,1)])
json.dump(dict(src="Overture Maps Foundation / OpenStreetMap contributors (ODbL)", b=B, r=R, shore=shore, trees=trees), open(os.path.dirname(os.path.abspath(__file__))+"/city.json","w"), separators=(",",":"))
print(len(B), len(R), len(trees), min(shore,key=lambda s:s[1]), max(shore,key=lambda s:s[1]))
for i, b in enumerate(B):
    x0,y0,x1,y1 = b["b"]
    if abs(b["c"][0])<260 and (-24<y1<-6 or 8<y0<30): print(i, 'S' if y1<0 else 'N', [round(v) for v in b["b"]], b["area"], b["fl"])
