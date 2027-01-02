"""python render.py still <dir> <t1> <t2> ..   |  python render.py save <file.blend>  |  python render.py frames <file.blend> <dir> <mulai> <langkah> [w h spp]"""
import sys, os, time
MODE = sys.argv[1]; _T0 = time.time()
if MODE in ("still", "save"):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from scene import *
    print("BUILD", round(time.time() - _T0, 1), flush=True)
    if MODE == "save":
        settings(720, 1280, 20); build_anim(); S.frame_start, S.frame_end = 0, NF - 1; bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(sys.argv[2])); print("SAVED", time.time() - _T0)
    else:
        settings(432, 768, 14)
        for t in map(float, sys.argv[3:]):
            f = round(t * FPS); build_anim(f - 1, f + 2); t1 = time.time(); S.frame_set(f); S.render.filepath = f"{sys.argv[2]}/s{t:05.1f}.png"; bpy.ops.render.render(write_still=True); print("T", t, round(time.time() - t1, 1), flush=True)
else:
    import bpy
    bpy.ops.wm.open_mainfile(filepath=sys.argv[2]); S = bpy.context.scene; d, a, st = sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
    if len(sys.argv) > 6: S.render.resolution_x, S.render.resolution_y, S.cycles.samples = map(int, sys.argv[6:9])
    os.makedirs(d, exist_ok=True)
    for f in range(a, S.frame_end + 1, st):
        p = f"{d}/{f:04d}.png"
        if os.path.exists(p): continue
        t1 = time.time(); S.frame_set(f); S.render.filepath = p; bpy.ops.render.render(write_still=True); print("F", f, round(time.time() - t1, 1), flush=True)
