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
_L=_ganti(_L,[("if D<330 and (y<330):","if (D<330 and y<330) or (-640<x<-150 and -260<y<140):"),("if D<420 and R.random()<.34:","if (D<420 or -640<x<-150) and R.random()<.34:"),("z=.03+.004*k; pita","z=.03+.002*k; pita"),(".075+.002*k) if l>=9","z+.008) if l>=9"),(",.095)",",z+.009)"),("    for i in range(lo,hi): b.add(m,","    for i in range(lo,hi): (m in ('marka','trotoar') and any(tata.di(tata.SIMPANG,*q) for q in (A[i],C[i+1]))) or b.add(m,"),("np.hypot(*a[0])<900 and b.quad(","np.hypot(*a[0])<900 and not tata.di(tata.SIMPANG,*a[0]) and b.quad(")],'simpang')
_N=_ganti(_asli(HG_+'/nyata.py').read(),[("(.092,.077,.044),(.146,.120,.070)","(.200,.148,.082),(.265,.198,.112)"),("(.76,.80,.82),(1.20,1.18,1.12)","(.90,.92,.93),(1.09,1.08,1.06)"),("(.200,.162,.098)","(.31,.24,.145)")],'nyata')      # air cokelat bersih terang
_H=_ganti(_asli(HG_+'/hidup_kota.py').read(),[("c=(p+p2)/2-np.array([-d[1],d[0]])*lat;","c=(p+p2)/2-np.array([-d[1],d[0]])*lebar_(Pj,p,lat);")],'hidup_kota')
_O=_ganti(_asli(HG_+'/muat_orang.py').read(),[("dict(tamu1=8,tamu2=5,tamu3=7,jual1=8,jual2=13,ngopi1=7,ngopi2=4,ngopi3=8)","dict(tamu1=18,tamu2=13,tamu3=15,jual1=17,jual2=21,ngopi1=15,ngopi2=7,ngopi3=12)")],'orang')
_SUMBER={'nyata':_N,'lingkungan':_L,'hidup_kota':_H,'muat_orang':_O}
class _Baca:
    def __init__(s,t): s.t=t
    def read(s): return s.t
def open(f,*a,**k):      # berkas grogot yang ditambal dibaca dari sini
    n=os.path.basename(str(f))[:-3]
    return _Baca(_SUMBER[n]) if n in _SUMBER and 'grogot' in str(f) else _asli(f,*a,**k)
_S=_asli(HG_+'/scene.py').read(); _bangun=os.environ.get('BAGIAN','bahan,detail,jembatan,siring,mtq,plaza,ruko,toko,ruas,tepi').split(',')
_S=_ganti(_S,[("# ================= cahaya, langit","for f_ in _bangun: _muat(f_); print(f_,round(time.time()-t0_,1),flush=True)\n# ================= cahaya, langit"),
 ("round(1080*pct/100),round(1920*pct/100),100","*((round(1800*pct/100),round(1200*pct/100)) if os.environ.get('AUDIT') else (round(1080*pct/100),round(1920*pct/100))),100"),
 ("KAM=dict(","KAM=dict(**KAMK,"),("HG=os.path.dirname(os.path.abspath(__file__))","HG=HG_")],'scene')
def _muat(f_):      # ULANG=1: bila modul salah, tunggu berkasnya diperbaiki lalu ulangi tanpa memuat kota lagi
    p=f'{HK}/{f_}.py'
    while 1:
        try: exec(compile(_asli(p).read(),f_,'exec'),globals()); return
        except Exception:
            if not os.environ.get('ULANG'): raise
            import traceback,time; traceback.print_exc(); print('TUNGGU',f_,flush=True); m=os.path.getmtime(p)
            while os.path.getmtime(p)==m: time.sleep(.5)
KAMK=dict(tugu=((-412,-29,3.2),(-399,-10.5,7),20), salon=((-311,-15.5,2.2),(-303,8,4.6),20), serambi=((-262,-17,3),(-249,4,5.5),20), ruko=((-389,-106,2.6),(-368,-124,4.2),20), utara=((-489,-53.5,2.5),(-468,-30,4.2),20), jembatan=((-468,-298,15),(-585,-322,15),21), lengkung=((-628,-214,12.5),(-565,-356,16),22), siringk=((-352,-176,15),(-420,-196,0),22), huruf=((-399.3,-178.3,3.4),(-397.2,-192,3.9),17), mtq=((-528,-226,46),(-425,-100,2),22), gerbang=((-392,-186,4.2),(-413,-146,6.5),22), plazak=((-396,-36,4.2),(-352,8,8.2),20), udara=((-335,-330,120),(-500,-160,0),22), semua=((-720,-560,150),(-330,-80,0),24), selasar=((-385,-82,3),(-412,-98,4.5),20))
exec(compile(_S,HG_+'/scene.py','exec'))
