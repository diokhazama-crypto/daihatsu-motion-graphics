# pohon tambahan di lahan kosong & bukit (dipanggil dari scene.py; pengacak sendiri supaya benda lain tidak bergeser)
_r=np.random.default_rng(77); _b=np.array([q['b'] for q in BL],float); _j=[]
for q in CITY['r']:
    for a,c in zip(q['p'],q['p'][1:]):
        n=max(1,int(math.dist(a,c)/4)); _j+=[(a[0]+(c[0]-a[0])*k/n,a[1]+(c[1]-a[1])*k/n,q['w']/2+3) for k in range(n+1)]
_j=np.array(_j); _t=[]; _n=0
for _ in range(9000):
    x=_r.uniform(-700,700); y=_r.uniform(-230,1250)*1.0
    if abs(x)>380+max(y,0)*.6 or y<shore(x)+24 or (abs(x)<130 and -75<y<75): continue      # jauh dari jalur drone & dealer
    if (_r.random()>.35 and y<150) or ((x>_b[:,0]-3)&(x<_b[:,2]+3)&(y>_b[:,1]-3)&(y<_b[:,3]+3)).any(): continue
    if (np.hypot(_j[:,0]-x,_j[:,1]-y)<_j[:,2]).any(): continue
    if _t and min(math.dist((x,y),p) for p in _t)<6: continue
    _t.append((x,y)); inst(TREES[int(_r.integers(3))],(x,y,hgt(x,y)-.4),_r.random()*6,_r.uniform(.6,1.15)); _n+=1
print('pohon tambahan',_n)
