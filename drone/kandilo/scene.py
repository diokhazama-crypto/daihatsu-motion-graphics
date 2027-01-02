"""Jembatan Kandilo - siring I LOVE PASER - MTQ - Kandilo Plaza - Masjid Agung, Tanah Grogot (Blender bpy, Cycles CPU).
python drone/kandilo/scene.py still <nama,nama> <folder> [skala%] [spp]
Memakai kota, masjid, bahan, orang & langit dari drone/grogot (tidak diubah); bagian kawasan ini ditambahkan lewat tambalan di bawah."""
import os,sys
HK=os.path.dirname(os.path.abspath(__file__)); HG_=os.path.join(os.path.dirname(HK),'grogot'); sys.path.insert(0,HK); import tata
_asli=open
def _ganti(s,P,nm):
    for a,c in P:
        assert s.count(a)>=1,(nm,a[:70]); s=s.replace(a,c)
    return s
_L=_asli(HG_+'/lingkungan.py').read(); _i=_L.index('Pb,lb=JL[12]'); _j=_L.index("b.build('seberang')"); _L=_L[:_i]+_L[_j:]; _i=_L.index("b.box('krem',-370,-207"); _L=_L[:_i]+_L[_L.index('\n',_i)+1:]
_L=_ganti(_L,[("K_=json.load(open(HG+'/kota.json'))","K_=tata.ubah(json.load(open(HG+'/kota.json')))"),("abs(L[i][0])<330","-592<L[i][0]<330"),
 ("JL[0][0][:,1]+=_geser(JL[0][0]); b=Batch()","JL[0][0][:,1]+=_geser(JL[0][0]); b=Batch(); _p=JL[12][0]; JLG=[(JL[0][0][JL[0][0][:,0]>-242],14),*JL[1:12],(_p[_p[:,1]>-131],10),*JL[13:],(_p[(_p[:,1]<-508)&(_p[:,0]>-700)],9)]"),
 ("for k,(Pj,l) in enumerate(JL):","for k,(Pj,l) in enumerate(JLG):"),("listrik(JL[0][0],14,(0,1),-900,-76)","listrik(JLG[0][0],14,(0,1),-900,-76)"),
 ("if (not sd and -125<p[0]<330)","if (not sd and (-125<p[0]<330 or -592<p[0]<-376))"),("if L is TK and -232<p[0]<242","if L is TK and (-232<p[0]<242 or -592<p[0]<-376)"),
 ("c=(p+p2)/2+np.array([-d[1],d[0]])*-lat*(1)","c=(p+p2)/2+np.array([-d[1],d[0]])*-lebar_(Pj,p,lat)"),("JP=[]\n","JP=[]\ndef lebar_(Pj,p,lat): return lat+math.copysign(2.55,lat)*min(1,max(0,(-236-p[0])/40)) if Pj is JL[0][0] else lat\n")],'lingkungan')
_L=_ganti(_L,[("('k',9,34.5,0)","('k',9,29.5,0)"),("('k',-20,33,0)","('k',-20,29.5,0)"),("('k',-44,34,0)","('k',-44,29.5,0)"),("R.random()<.62:","R.random()<.62 and not(-700<x<-60 and -420<y<130):"),("    Pj=_potong(k,P0_)\n","    if l==7.2: continue\n    Pj=_potong(k,P0_)\n"),("    if k==3: Q[0]=","    if 0: Q[0]="),("if D<330 and (y<330):","if (D<330 and y<330) or (-640<x<-150 and -260<y<140):"),("if D<420 and R.random()<.34:","if (D<420 or -640<x<-150) and R.random()<.34:"),("z=.03+.004*k; pita","z=.03+.002*k; pita"),(".075+.002*k) if l>=9","z+.008) if l>=9"),(",.095)",",z+.009)"),("    for i in range(lo,hi): b.add(m,","    for i in range(lo,hi): (m in ('marka','trotoar') and any(tata.di(tata.SIMPANG,*q) for q in (A[i],C[i+1]))) or b.add(m,"),("np.hypot(*a[0])<900 and b.quad(","np.hypot(*a[0])<900 and not tata.di(tata.SIMPANG,*a[0]) and b.quad(")],'simpang')
# klotok & speedboat berpenumpang tambahan yang melintas di depan siring masjid saat penutup (detik 78-84); acak dipulihkan supaya benda lain tidak bergeser
_L=_ganti(_L,[("for jn,q,lat,v in ARMADA:","ARMADA+=[('k',-239.2,25,3.1),('k',-214.2,24.6,3.1),('k',-250.8,20,3.4),('k',247.4,15.6,-3.2),('s',-632.,11.5,8.5),('k',221.4,15.6,-3.2),('s',-588.,8.6,8.5)]\nfor jn,q,lat,v in ARMADA:\n    if _nk==33: _Rk=R.getstate()"),("def perahu_jalan(t):","R.setstate(_Rk)\ndef perahu_jalan(t):")],'perahu')
_N=_ganti(_asli(HG_+'/nyata.py').read(),[("(.102,.076,.042),(.150,.113,.065)","(.200,.148,.082),(.265,.198,.112)"),("(.80,.82,.85),(1.16,1.14,1.09)","(.90,.92,.93),(1.09,1.08,1.06)"),("(.190,.150,.092)","(.31,.24,.145)")],'nyata')      # air cokelat bersih terang
_H=_ganti(_asli(HG_+'/hidup_kota.py').read(),[("c=(p+p2)/2-np.array([-d[1],d[0]])*lat;","c=(p+p2)/2-np.array([-d[1],d[0]])*lebar_(Pj,p,lat);")],'hidup_kota')
_O=_ganti(_asli(HG_+'/muat_orang.py').read(),[("26000/len(me.vertices)","10000/len(me.vertices)"),("dict(tamu1=13,tamu2=6,tamu3=14,jual1=17,jual2=29,ngopi1=12,ngopi2=4,ngopi3=16)","dict(tamu1=27,tamu2=14,tamu3=26,jual1=32,jual2=42,ngopi1=22,ngopi2=7,ngopi3=20)")],'orang')
_K=_asli(HG_+'/sekitar.py').read(); _i=_K.index('# bengkel di sudut'); _K=_K[:_i]+_K[_K.index('# pohon besar di jalan lurus'):]      # jalan gapura kiri sudah ada di ruas.py (Mandiri, Maximal, dst.)
_i=_K.index('f,W=E(-62.2,-44.5,14,1.)'); _K=_K[:_i]+_K[_K.index('# pohon besar di jalan lurus'):]      # gedung sudut jalan gapura kiri juga dari ruas.py
_i=_K.index('f,W=B(-193,-178.6,12)'); _K=_K[:_i]+_K[_K.index('\n',_i)+1:]      # di kawasan ini tempatnya dipakai jalan simpang Plaza
_K=_ganti(_K,[("garis(JS,OL,-97.5,-36.)","garis(JS,OL,-97.5,-61.)"),("json.dump(","0 and json.dump(")],'sekitar')
_SUMBER={'sekitar':_K,'nyata':_N,'lingkungan':_L,'hidup_kota':_H,'muat_orang':_O}
class _Baca:
    def __init__(s,t): s.t=t
    def read(s): return s.t
def open(f,*a,**k):      # berkas grogot yang ditambal dibaca dari sini
    n=os.path.basename(str(f))[:-3]
    return _Baca(_SUMBER[n]) if n in _SUMBER and 'grogot' in str(f) else _asli(f,*a,**k)
_S=_asli(HG_+'/scene.py').read(); _bangun=os.environ.get('BAGIAN','bahan,detail,jembatan,siring,mtq,plaza,ruko,toko,ruas,tepi,keramaian').split(',')
_S=_ganti(_S,[("# ================= cahaya, langit","for f_ in _bangun: _muat(f_); print(f_,round(time.time()-t0_,1),flush=True)\nexec(compile(_asli(HK+'/cek_kanstin.py').read(),'cek_kanstin','exec'))\n# ================= cahaya, langit"),
 ("round(1080*pct/100),round(1920*pct/100),100","*((round(1800*pct/100),round(1200*pct/100)) if os.environ.get('AUDIT') else (round(1080*pct/100),round(1920*pct/100))),100"),
 ("subframe=F_-math.floor(F_)); hidup(t_)\n","subframe=F_-math.floor(F_))\n"),("p,tg,lens=KAM[nm]; cam.location=p;","p,tg,lens=KAM[nm]; 'pangkas' in globals() and pangkas(p,tg,lens); hidup(t_); cam.location=p;"),("padatkan(); ",""),("exec(compile(open(f'{HG}/{f_}.py').read(),f_,'exec'));","exec(compile(open(f'{HG}/{f_}.py').read(),f_,'exec'),dict(globals()) if f_=='sekitar' else globals());"),("sys.path.insert(0,HG); from jalur import kamera; KAM","sys.path.insert(0,HK); from jalur import kamera; KAM"), ("KAM=dict(","KAM=dict(**KAMK,"),("HG=os.path.dirname(os.path.abspath(__file__))","HG=HG_")],'scene')
_JEJAK={}
def _muat(f_):      # ULANG=1: bila modul salah, tunggu berkasnya diperbaiki lalu ulangi tanpa memuat kota lagi; modul tepi tidak boleh menimpa nama modul lain
    import bpy
    p=f'{HK}/{f_}.py'; G=globals(); o0=set(o.name for o in bpy.data.objects); g0=dict(G); l0={k:list(v) for k,v in G.items() if type(v) is list and len(v)<100000}
    def pulih():
        bpy.data.batch_remove([o for o in bpy.data.objects if o.name not in o0])
        G.update(g0); [G[k].__setitem__(slice(None),v) for k,v in l0.items()]
    while 1:
        try: exec(compile(_asli(p).read(),f_,'exec'),G); break
        except Exception:
            if not os.environ.get('ULANG'): raise
            import traceback,time as T_; m=os.path.getmtime(p); traceback.print_exc(); pulih(); print('TUNGGU',f_,flush=True)
            while os.path.getmtime(p)==m: T_.sleep(.5)
    if f_=='tepi': G.update(g0)
    _JEJAK[f_]=pulih
def _layani():      # LAYAN=berkas: tetap hidup; tiap baris baru "nama,nama folder skala spp [muat]" difoto, "muat" = bangun ulang tepi.py
    import time as T_; G=globals(); p=os.environ['LAYAN']; _asli(p,'w').close(); n=0; print('SIAP',flush=True)
    while 1:
        L=_asli(p).read().split('\n')[:-1]
        for a in L[n:]:
            a=a.split(); n+=1
            if a==['selesai']: return
            try:
                if a[0]=='py': exec(compile(_asli(a[1]).read(),a[1],'exec'),G); print('BERES',n,flush=True); continue      # jalankan berkas di kota yang sudah termuat
                if a[-1]=='muat': [_JEJAK[q]() for q in ('keramaian','tepi','ruas')]; [_muat(q) for q in ('ruas','tepi','keramaian')]; a=a[:-1]
                for q in a[4:]: m_,v=q.split('='); v=[float(x) for x in v.split(',')]; G['KAM'][m_]=(tuple(v[:3]),tuple(v[3:6]),v[6])
                W,H=(1800,1200) if a[0][0]=='r' else (1080,1920); r=G['sc'].render; r.resolution_x,r.resolution_y=round(W*float(a[2])/100),round(H*float(a[2])/100); G['cy'].samples=int(a[3]); G['ar'][1+1]=a[1]; G['foto_'](a[0]); print('BERES',n,flush=True)
            except Exception: import traceback; traceback.print_exc(); print('BERES',n,'GAGAL',flush=True)
        T_.sleep(.5)
KAMK=dict(tugu=((-412,-29,3.2),(-399,-10.5,7),20), salon=((-311,-15.5,2.2),(-303,8,4.6),20), serambi=((-262,-17,3),(-249,4,5.5),20), ruko=((-389,-106,2.6),(-368,-124,4.2),20), utara=((-489,-53.5,2.5),(-468,-30,4.2),20), jembatan=((-468,-298,15),(-585,-322,15),21), lengkung=((-628,-214,12.5),(-565,-356,16),22), siringk=((-352,-176,15),(-420,-196,0),22), huruf=((-399.3,-178.3,3.4),(-397.2,-192,3.9),17), mtq=((-528,-226,46),(-425,-100,2),22), gerbang=((-392,-186,4.2),(-413,-146,6.5),22), plazak=((-396,-36,4.2),(-352,8,8.2),20), udara=((-335,-330,120),(-500,-160,0),22), semua=((-720,-560,150),(-330,-80,0),24), selasar=((-385,-82,3),(-412,-98,4.5),20))
exec(compile(_S,HG_+'/scene.py','exec'))

if os.environ.get('LAYAN'): _layani()
