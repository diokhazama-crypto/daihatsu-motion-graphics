def potret(pose,keluar,W=1600,H=720,t=24,spp=8):      # foto model dari posisi kamera foto asli
    v=np.load(pose); y,p,r,f=v[3:]; F=np.array([math.sin(y)*math.cos(p),math.cos(y)*math.cos(p),math.sin(p)]); R=np.array([math.cos(y),-math.sin(y),0]); U=np.cross(R,F); R,U=R*math.cos(r)+U*math.sin(r),U*math.cos(r)-R*math.sin(r)
    c=bpy.data.cameras.new('cek'); o=bpy.data.objects.new('cek',c); COL.objects.link(o); M_=Matrix.Identity(4)
    for i in range(3): M_[i][0],M_[i][1],M_[i][2],M_[i][3]=R[i],U[i],-F[i],v[i]
    o.matrix_world=M_; c.sensor_fit='HORIZONTAL'; c.angle=2*math.atan(W/2000/f); c.clip_start=5; a=sc.camera; sc.camera=o; sc.frame_set(round(t*FPS)+1); gerak_orang(t)
    sc.render.use_border=False; sc.render.resolution_x,sc.render.resolution_y=W,H; sc.render.resolution_percentage=100; cy.samples=spp; sc.render.filepath=keluar; bpy.ops.render.render(write_still=True); sc.camera=a; print('POTRET',keluar)
