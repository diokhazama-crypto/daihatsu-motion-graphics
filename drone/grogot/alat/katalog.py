import bpy,json,math,sys,os
R_=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/aset/'; bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
with bpy.data.libraries.load(R_+'bangunan.blend') as (a,c): c.objects=list(a.objects)
D=json.load(open(R_+'bangunan.json')); x=0;y=0;k=0
for o in c.objects:
    if o.name not in D: continue
    d=D[o.name]
    if x>0 and x+d['lebar']>150: x=0; y+=30
    sc.collection.objects.link(o); o.location=(x+d['lebar']/2,y,0); x+=d['lebar']+3; k+=1
print('objek',k,len(D)); w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.6,.75,1,1)
l=bpy.data.objects.new('s',bpy.data.lights.new('s','SUN')); l.data.energy=3.5; l.rotation_euler=(.8,.3,.3); sc.collection.objects.link(l)
m=bpy.data.cameras.new('c'); m.type='ORTHO'; m.ortho_scale=165; m.clip_end=2000; cam=bpy.data.objects.new('c',m); cam.location=(75,-150,160); cam.rotation_euler=(math.radians(52),0,0); cam.location=(75,y/2-250*math.sin(math.radians(52)),250*math.cos(math.radians(52))); sc.collection.objects.link(cam); sc.camera=cam
sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=12; sc.cycles.use_denoising=True; sc.render.resolution_x=2200; sc.render.resolution_y=int(2200*(y*math.cos(math.radians(52))+38)/165); sc.render.film_transparent=False; sc.view_settings.view_transform='AgX'; sc.view_settings.exposure=.2
sc.render.image_settings.file_format='JPEG'; sc.render.filepath=R_+'katalog_bangunan.jpg'; bpy.ops.render.render(write_still=True)
