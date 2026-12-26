import sys; sys.argv=['x']; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from emak_pandang import *
g=bangun(3,'tokoh'); g(9.55)
for o in list(bpy.data.objects):
    if o.type=='MESH' and o.is_shadow_catcher: o.hide_render=True
    if o.type=='CAMERA': bpy.data.objects.remove(o)
for o in bpy.data.objects:
    if o.parent is None and o.type=='EMPTY':
        if abs(o.location.x+1.12)<.02: o.location.x=-.93
        elif abs(o.location.x-.56)<.02: o.location.x=.46
kamera(1.98,64,3,x=.03,fok=(0,-.6,2.0),f=8)
rupa(os.path.join(HERE,'..','public','sales-vs-emak','thumbnail','tokoh.png'),1,40,True); simpan(os.path.join(HERE,'..','public','sales-vs-emak','thumbnail','tokoh'),'webp',quality=95); print('JADI')
