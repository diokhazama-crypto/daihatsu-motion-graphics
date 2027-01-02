"""Ekspor aset Grogot jadi berkas Blender siap pakai di drone/grogot/aset/ (tekstur ikut dikemas).
python drone/grogot/ekspor_aset.py      -> bangunan.blend (tiap bangunan satu objek, titik nol = tengah muka di tanah, menghadap -y), masjid.blend, dst."""
import os,sys,json
HG_=os.path.dirname(os.path.abspath(__file__)); OUT=HG_+'/aset'; os.makedirs(OUT,exist_ok=True); __file__=HG_+'/scene.py'
s_=open(__file__).read(); s_=s_[:s_.index('# ================= cahaya, langit')]; a_="print(f_,round(time.time()-t0_,1),flush=True)"; assert a_ in s_
s_=s_.replace("for f_ in ('masjid'","_MD={}; _SB=set(COL.objects)\nfor _nf in ('masjid'").replace("'sekitar'): exec(","'sekitar'): f_=_nf; exec(").replace(a_,"_MD[_nf]=[o for o in COL.objects if o not in _SB]; _SB=set(COL.objects); "+a_)
s_=s_.replace("_MD={}; _SB","""_add0=Batch.add
def _add(s,m,V,F,UV=None,col=(1,1,1)): g_=globals(); s.__dict__.setdefault('tg',{}).setdefault(m,[]).extend([-1 if g_.get('_TL') else len(g_.get('TAPAK',()))-1]*len(F)); _add0(s,m,V,F,UV,col)      # catat bangunan pemilik tiap bidang
Batch.add=_add
_MD={}; _SB""",1)
exec(compile(s_,'scene','exec'))
NAMA='''toko_papan_cokelat toko_papan_karat warung_terpal kios_kaligrafi bakso_putra_arema toko_atta_plastik rumah_pilar_hijau ruko_bata_biru warung_kayu_panjang rumah_kayu_hijau_2lt apotek_mitra_medika toko_es_segar ruko_balkon_pilar sahabat_fit_club ruko_tua_motif_merah warung_hadijah
gudang_bertembok deret_kios_merah warung_gorengan toko_kuning warung_ujung_1 warung_ujung_2 warung_ujung_3 warung_ujung_4 toko_baju_muslim gadget_21 iphone_fix toko_sembako sekolah_2lt warung_kuning rumah_kayu_rendah pusat_belanja_nurul_falah
mie_ayam_solo_siring konter_vivo gorengan_salwa agen_brilink toko_kayu_berspanduk ruko_hitam_mandiri lapak_buah_1 lapak_buah_2 toko_kelontong_siring tepian_group_travel bakso_loteng depot_sari_laut toko_kayu_kembar ruko_samson_elektronik ruko_putih_2lt toko_atap_limas
rumah_genteng rumah_kayu_2lt gedung_walet hotel_putih_3lt bengkel_bintang_motor rumah_halaman toko_jalan_kiri_1 toko_jalan_kiri_2 toko_jalan_kiri_3 toko_abc ruko_hias_3lt bank_biru gedung_abu'''.split()
assert len(NAMA)==len(TAPAK),(len(NAMA),len(TAPAK))
o=next(o for o in _MD['sekitar'] if o.name.startswith('sekitar')); me=o.data; n=len(me.polygons); g=lambda c,a,k,t='f':(lambda z:(c.foreach_get(a,z),z)[1])(np.empty(k,t))
V=g(me.vertices,'co',len(me.vertices)*3).reshape(-1,3); ls,lt,mi,sm=(g(me.polygons,a,n,t) for a,t in (('loop_start','i'),('loop_total','i'),('material_index','i'),('use_smooth','?'))); lv=g(me.loops,'vertex_index',len(me.loops),'i'); uv=g(me.uv_layers[0].data,'uv',len(lv)*2).reshape(-1,2); cl=g(me.color_attributes[0].data,'color',len(lv)*4).reshape(-1,4)
pk=np.concatenate([b.tg[m] for m in b.d]); assert len(pk)==n; KL=bpy.data.collections.new('bangunan'); DT={}; FR=[]
for P in TAPAK: p=np.array(P,float); u=p[1]-p[0]; W=np.linalg.norm(u); u/=W; d=p[0]-p[3]; d/=np.linalg.norm(d); FR.append((p[0]+u*W/2-d*(1.6 if len(FR)!=13 else 12.6),u,d))
for i in range(-1,len(TAPAK)):
    F=np.where(pk==i)[0]
    if not len(F): print('kosong',i); continue
    L=np.concatenate([np.arange(ls[f],ls[f]+lt[f]) for f in F]); vi,iv=np.unique(lv[L],return_inverse=True); v=V[vi].copy()
    if i>=0: q0,u,d=FR[i]; q=v[:,:2]-q0; v[:,0],v[:,1]=q@u,-(q@d)
    nm=NAMA[i] if i>=0 else 'tembok_limau'; e=np.concatenate([[0],np.cumsum(lt[F])]); m=bpy.data.meshes.new(nm); m.from_pydata(v.tolist(),[],[iv[e[k]:e[k+1]].tolist() for k in range(len(F))]); ms,im=np.unique(mi[F],return_inverse=True)
    for k in ms: m.materials.append(me.materials[k])
    m.polygons.foreach_set('material_index',im.astype('i')); m.polygons.foreach_set('use_smooth',sm[F]); m.uv_layers.new(name='UVMap').data.foreach_set('uv',uv[L].ravel()); m.color_attributes.new('Col','FLOAT_COLOR','CORNER').data.foreach_set('color',cl[L].ravel()); m.update(); ob=bpy.data.objects.new(nm,m); KL.objects.link(ob)
    if i>=0: z=v[:,2].max(); DT[nm]=dict(lebar=round(float(np.ptp(v[:,0])),1),dalam=round(float(np.ptp(v[:,1])),1),tinggi=round(float(z),1),posisi=[round(float(FR[i][0][0]),2),round(float(FR[i][0][1]),2)],putar=round(math.atan2(FR[i][1][1],FR[i][1][0]),4))
json.dump(DT,open(OUT+'/bangunan.json','w'),indent=1)
def tulis_(nm,obs,kol=None):
    kol=kol or bpy.data.collections.new(nm); [kol.objects.link(x) for x in obs if x.name not in kol.objects]
    im=set()
    def gali(nt):
        for x in nt.nodes:
            if getattr(x,'image',None): im.add(x.image)
            if getattr(x,'node_tree',None): gali(x.node_tree)
    for x in kol.objects:
        for ms in getattr(x.data,'materials',()) or ():
            if ms and ms.node_tree: gali(ms.node_tree)
    for x in im:
        if not x.packed_file and x.has_data or x.filepath: 
            try: x.pack()
            except RuntimeError as er: print('tak dikemas',x.name,er)
    bpy.data.libraries.write(f'{OUT}/{nm}.blend',{kol},compress=True,fake_user=True); print('TULIS',nm,len(kol.objects),round(os.path.getsize(f'{OUT}/{nm}.blend')/1e6,1),'MB',flush=True)
tulis_('bangunan',[],KL); ang={x[0]['mesh'] for x in ORANGG}|{x[0].name for x in ORANGG}
ada={x.name for x in COL.objects}|{x.name for x in KL.objects}; orang_=set(ORG)|set(ang)
SM=[x for x in bpy.data.objects if x.type=='MESH' and x.name not in ada and x.name not in orang_ and not x.name.startswith(('mtr|','sarung')) and len(x.data.polygons)>6]
PK=('pohon','kelapa','palm','pisang','tree','foxtail','alang'); PR=('perahu','speed'); dt={x.data.name for x in SM}      # benda yang dipakai berulang disimpan sekali saja di pohon.blend / perahu.blend / mobil/
tulis_('pohon',[x for x in SM if x.name.startswith(PK)]); tulis_('perahu',[x for x in SM if x.name.startswith(PR)])
for k in ('masjid','kolam','halaman','kompleks','hidup_kota'):
    L,lihat=[],set()
    for x in _MD[k]:
        if x.type!='MESH' or x.name in ang or not len(x.data.polygons) or x.data.name in dt or x.data.name.startswith(('mtr|','sarung')) or x.data.name in lihat or any(x.data.name==ORG[q].data.name for q in ORG): continue
        lihat.add(x.data.name); L.append(x)
    print(k,[(x.name,len(x.data.polygons)) for x in L][:25]); tulis_(k,L)
os._exit(0)
