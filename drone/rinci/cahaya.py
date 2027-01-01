# Langit foto (Poly Haven) + matahari searah dengan matahari di foto itu. Fasad disapu dari samping supaya relief & bayangan kelihatan.
AZ=math.radians(214); EL=math.radians(44); SUN=Vector((math.cos(AZ)*math.cos(EL),math.sin(AZ)*math.cos(EL),math.sin(EL)))
sun.rotation_euler=SUN.to_track_quat('Z','Y').to_euler(); sl.animation_data_clear(); sl.angle=.0093; sl.energy=float(os.environ.get('SE','13')); sl.color=(1,.89,.74)
t=w.node_tree; t.animation_data_clear(); t.nodes.clear(); N_=t.nodes.new; tc=N_("ShaderNodeTexCoord"); mp=N_("ShaderNodeMapping"); mp.inputs[2].default_value=(0,0,math.radians(146.5)-AZ); t.links.new(tc.outputs[0],mp.inputs[0])
i=N_("ShaderNodeTexEnvironment"); i.image=bpy.data.images.load(HERE+'/tex/ph/langit.jpg'); t.links.new(mp.outputs[0],i.inputs[0]); hs=N_("ShaderNodeHueSaturation"); hs.inputs['Hue'].default_value=.482; hs.inputs['Saturation'].default_value=1.18; t.links.new(i.outputs[0],hs.inputs['Color'])
lp=N_("ShaderNodeLightPath"); q=N_("ShaderNodeMath"); q.operation='MULTIPLY_ADD'; q.inputs[1].default_value=float(os.environ.get('LK','.75')); q.inputs[2].default_value=float(os.environ.get('LD','1.75')); t.links.new(lp.outputs['Is Camera Ray'],q.inputs[0])
bg=N_("ShaderNodeBackground"); t.links.new(hs.outputs[0],bg.inputs[0]); t.links.new(q.outputs[0],bg.inputs[1]); o=N_("ShaderNodeOutputWorld"); t.links.new(bg.outputs[0],o.inputs[0])
for m in ('asphalt','leaf','wall','blok'): pass
