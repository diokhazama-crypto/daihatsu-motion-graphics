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
_H=_ganti(_asli(HG_+'/hidup_kota.py').read(),[("c=(p+p2)/2-np.array([-d[1],d[0]])*lat;","c=(p+p2)/2-np.array([-d[1],d[0]])*lebar_(Pj,p,lat);")],'hidup_kota')
_O=_ganti(_asli(HG_+'/muat_orang.py').read(),[("dict(tamu1=8,tamu2=5,tamu3=7,jual1=8,jual2=13,ngopi1=7,ngopi2=4,ngopi3=8)","dict(tamu1=13,tamu2=9,tamu3=11,jual1=12,jual2=17,ngopi1=11,ngopi2=7,ngopi3=12)")],'orang')
_SUMBER={'lingkungan':_L,'hidup_kota':_H,'muat_orang':_O}
class _Baca:
    def __init__(s,t): s.t=t
    def read(s): return s.t
def open(f,*a,**k):      # berkas grogot yang ditambal dibaca dari sini
    n=os.path.basename(str(f))[:-3]
    return _Baca(_SUMBER[n]) if n in _SUMBER and 'grogot' in str(f) else _asli(f,*a,**k)
_S=_asli(HG_+'/scene.py').read(); _bangun=os.environ.get('BAGIAN','bahan,jembatan,siring,mtq,plaza').split(',')
_S=_ganti(_S,[("# ================= cahaya, langit","for f_ in _bangun: exec(compile(_asli(f'{HK}/{f_}.py').read(),f_,'exec')); print(f_,round(time.time()-t0_,1),flush=True)\n# ================= cahaya, langit"),
 ("KAM=dict(","KAM=dict(**KAMK,"),("HG=os.path.dirname(os.path.abspath(__file__))","HG=HG_")],'scene')
KAMK=dict(jembatan=((-470,-395,24),(-578,-330,11),26), lengkung=((-628,-214,12.5),(-565,-356,16),22), siringk=((-392.5,-171,3.6),(-397.4,-194.5,2.6),23), huruf=((-414,-183,2.5),(-392,-193,2.4),24), mtq=((-365,-232,58),(-432,-105,0),24), gerbang=((-392,-186,4.2),(-413,-146,6.5),22), plazak=((-424,-34,7),(-350,15,7),22), udara=((-335,-330,120),(-500,-160,0),22), semua=((-720,-560,150),(-330,-80,0),24), selasar=((-385,-82,3),(-412,-98,4.5),20))
exec(compile(_S,HG_+'/scene.py','exec'))
