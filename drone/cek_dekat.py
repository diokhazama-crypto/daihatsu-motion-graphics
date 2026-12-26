"""Cari orang yang < 2.7 m dari drone. A=awal B=akhir (frame) python drone/cek_dekat.py  -> baris 'DEKAT nama jarak frame'. Nama yang disembunyikan ditulis di sembunyi.txt"""
import os,sys
H=os.path.dirname(os.path.abspath(__file__)); sys.argv=['scene.py','anchors','0','0','50','5']
g={'__name__':'__main__','__file__':H+'/scene.py'}; exec(compile(open(H+'/scene.py').read(),g['__file__'],'exec'),g)
sc,cam=g['sc'],g['cam']; T=[o for o in sc.objects if o.name.startswith(('torso','dio_body')) and not o.hide_render]; best={}
for o in sc.objects:                       # sembunyikan selain orang supaya cepat
    if o.type=='MESH' and o.animation_data is None and o.parent is None: o.hide_viewport=True
for f in range(int(os.environ['A']),int(os.environ['B']),4):
    sc.frame_set(f); c=cam.matrix_world.translation; m=cam.matrix_world.inverted()
    for o in T:
        p=o.matrix_world.translation; d=(p-c).length
        if d<2.7 and (m@p).z<.6 and d<best.get(o.name,(9,))[0]: best[o.name]=(round(d,2),f)
for k,v in best.items(): print('DEKAT',k,*v,flush=True)
