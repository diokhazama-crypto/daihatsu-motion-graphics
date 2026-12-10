"""Aplikasi pembuat video "kolong gluduk" dengan Blender (4.2 s/d 5.x).

Pakai (dari folder ini):
  blender -b -P make_video.py                                # render penuh -> out/video.mp4 (EEVEE, GPU)
  blender -b -P make_video.py -- --preview                   # cepat: 50% resolusi, cek alur
  blender -b -P make_video.py -- --cycles --samples 64       # kualitas tinggi (Cycles GPU)
  blender -b -P make_video.py -- --audio suara.mp3           # tambah voiceover/musik
  blender -b -P make_video.py -- --frames 1-90               # render sebagian (frame 1..90)
  blender -P make_video.py -- --no-render                    # buka di Blender GUI untuk diedit
Opsi lain: --out path.mp4  --save-blend scene.blend  --fps-scale 0.5 (frame lebih sedikit)
"""
import bpy, os, sys, math, argparse, importlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import scene as S_
importlib.reload(S_)
import json

def args():
    a = sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
    if os.environ.get("MAKE_VIDEO_ARGS"): a = os.environ["MAKE_VIDEO_ARGS"].split()
    p = argparse.ArgumentParser(prog="make_video")
    p.add_argument("--cycles", action="store_true", help="pakai Cycles (lebih realistis, lebih lama)")
    p.add_argument("--samples", type=int, default=None)
    p.add_argument("--preview", action="store_true", help="50%% resolusi, sampel rendah")
    p.add_argument("--audio", default=None, help="file mp3/wav untuk suara")
    p.add_argument("--frames", default=None, help="mis. 1-90")
    p.add_argument("--out", default=os.path.join(HERE, "out", "video.mp4"))
    p.add_argument("--save-blend", default=None)
    p.add_argument("--no-render", action="store_true")
    p.add_argument("--stills", default=None, help="render PNG di detik tertentu, mis. 1,6,21")
    p.add_argument("--car", default=os.path.join(HERE, "models", "terios.glb"),
                   help="file mobil .glb/.gltf/.fbx/.obj/.blend, atau 'kotak' untuk mobil sederhana")
    p.add_argument("--cpu", action="store_true", help="paksa CPU (tanpa GPU)")
    return p.parse_args(a)

# ---------- kamera per shot (koordinat dunia, mobil sudah berhenti di d=1.7) ----------
def lerp(a, b, u): return tuple(x + (y-x)*u for x, y in zip(a, b))
def ease(u): u = max(0, min(1, u)); return u*u*(3-2*u)
SHOTS = [
    # (mulai, selesai, kamera_awal, kamera_akhir, target_awal, target_akhir, lensa mm)
    (0.0, 2.5, "follow", None, None, None, 32),
    (2.5, 5.0, (4.9, -2.6, 1.0), (4.4, -2.1, 0.9), (3.05, -0.7, 0.65), (3.05, -0.7, 0.62), 45),
    (5.0, 7.5, (7.2, -4.6, 1.7), (6.4, -4.1, 1.5), (2.6, -0.2, 0.75), (2.6, -0.2, 0.7), 35),
    (7.5, 10.0, (4.3, -2.0, 0.95), (4.0, -1.8, 0.85), (3.05, -0.7, 0.7), (3.05, -0.7, 0.68), 55),
    (10.0, 12.5, (6.8, -0.6, 1.35), (6.2, -0.4, 1.25), (3.0, 0.0, 0.65), (3.0, 0.0, 0.62), 35),
    (12.5, 15.0, (3.6, -1.7, 0.45), (3.4, -1.45, 0.45), (2.88, -0.65, 0.45), (2.88, -0.65, 0.47), 60),
    (15.0, 17.5, (3.5, -1.4, 0.75), (3.3, -1.5, 0.55), (2.88, -0.65, 0.45), (2.9, -0.66, 0.42), 50),
    (17.5, 20.0, (31.3, -2.4, 2.1), (30.9, -2.1, 1.8), (30.0, 0.0, 1.35), (30.0, 0.0, 1.25), 50),
    (20.0, 25.0, (30.25, -2.9, 1.35), (30.1, -2.5, 1.3), (30.0, 0.0, 1.15), (30.0, 0.0, 1.12), 50),
    (25.0, 26.6, (5.2, -2.6, 0.8), (4.9, -2.3, 0.75), (3.0, -0.9, 0.5), (3.0, -0.9, 0.5), 45),
    (26.6, 30.0, (4.9, -1.2, 1.55), (4.7, -1.0, 1.45), (3.0, 0.1, 0.85), (3.0, 0.1, 0.85), 40),
    (30.0, 35.0, (5.0, -2.9, 0.75), (4.6, -2.5, 0.7), (3.0, -0.85, 0.55), (3.0, -0.85, 0.55), 45),
    (35.0, 40.0, (3.5, -1.5, 0.5), (3.3, -1.3, 0.55), (2.9, -0.66, 0.5), (2.9, -0.66, 0.48), 55),
    (40.0, 45.0, (3.9, -1.7, 0.22), (3.7, -1.4, 0.25), (2.8, -0.4, 0.45), (2.85, -0.5, 0.45), 30),
    (45.0, 47.5, (7.2, -4.6, 1.7), (6.6, -4.2, 1.5), (2.6, -0.2, 0.75), (2.6, -0.2, 0.7), 35),
    (47.5, 50.01, (5.5, -4.8, 0.6), (5.0, -4.4, 0.55), (2.4, -0.3, 0.6), (2.4, -0.3, 0.6), 30),
]

def shot_at(t):
    for sh in SHOTS:
        if sh[0] <= t < sh[1]:
            t0, t1, c0, c1, g0, g1, lens = sh
            if c0 == "follow":
                d = S_.car_d(t)
                return (3.3 + d, -3.6, 0.85), (1.6 + d, -0.6, 0.55), lens
            u = ease((t - t0)/(t1 - t0))
            c, g = lerp(c0, c1, u), lerp(g0, g1, u)
            if c[0] < 20:   # shot mobil: geser sesuai posisi strut/roda model yang dipakai
                dy = 0.70 - (S_.G["TY"] - 0.20); dz = S_.G["WR"] - 0.33
                c = (c[0], c[1] + dy, c[2] + dz); g = (g[0], g[1] + dy, g[2] + dz)
            return c, g, lens
    return SHOTS[-1][3], SHOTS[-1][5], SHOTS[-1][6]

def cameras(sc):
    cd = bpy.data.cameras.new("Cam"); cam = bpy.data.objects.new("Cam", cd)
    sc.collection.objects.link(cam); sc.camera = cam
    tgt = S_.empty("CamTarget")
    c = cam.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
    cd.dof.use_dof = True; cd.dof.focus_object = tgt; cd.dof.aperture_fstop = 2.8
    cd.sensor_width = 36
    for fi in range(int(S_.DUR*S_.FPS) + 1):
        t = fi/S_.FPS; f = fi + 1
        loc, look, lens = shot_at(t)
        cam.location = loc; cam.keyframe_insert("location", frame=f)
        tgt.location = look; tgt.keyframe_insert("location", frame=f)
        cd.lens = lens; cd.keyframe_insert("lens", frame=f)

# ---------- render ----------
def enable_gpu(sc, force_cpu):
    if force_cpu: return "CPU"
    try:
        prefs = bpy.context.preferences.addons["cycles"].preferences
    except Exception:
        return "CPU"
    for t in ("OPTIX", "CUDA", "HIP", "ONEAPI", "METAL"):
        try:
            prefs.compute_device_type = t
            prefs.get_devices()
            devs = [d for d in prefs.devices if d.type == t]
            if devs:
                for d in prefs.devices: d.use = d.type == t
                sc.cycles.device = "GPU"
                return t + ": " + ", ".join(d.name for d in devs)
        except Exception:
            continue
    return "CPU"

def setup_render(sc, a):
    r = sc.render
    r.resolution_x, r.resolution_y = 1080, 1920
    r.resolution_percentage = 50 if a.preview else 100
    r.fps = S_.FPS
    sc.frame_start, sc.frame_end = 1, int(S_.DUR*S_.FPS)
    if a.cycles:
        r.engine = "CYCLES"
        info = enable_gpu(sc, a.cpu)
        sc.cycles.samples = a.samples or (16 if a.preview else 96)
        sc.cycles.use_denoising = True
        sc.cycles.transparent_max_bounces = 16
        sc.cycles.max_bounces = 6
        print("[make_video] Cycles device:", info)
    else:
        engines = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items]
        r.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in engines else "BLENDER_EEVEE"
        ee = sc.eevee
        for k, v in (("taa_render_samples", a.samples or (16 if a.preview else 64)),
                     ("use_raytracing", True), ("use_shadows", True), ("use_gtao", True)):
            try: setattr(ee, k, v)
            except Exception: pass
        print("[make_video] engine:", r.engine)
    try: sc.view_settings.view_transform = "AgX"
    except Exception: pass
    try: sc.view_settings.look = "AgX - Punchy"
    except Exception: pass

def strips_of(se):
    return se.strips if hasattr(se, "strips") else se.sequences

def video_scene(main, a):
    """Scene 'Video': sequencer = 3D scene + overlay caption + audio -> MP4."""
    v = bpy.data.scenes.new("Video")
    r = v.render
    r.resolution_x, r.resolution_y = 1080, 1920
    r.resolution_percentage = main.render.resolution_percentage
    r.fps = S_.FPS
    v.frame_start, v.frame_end = main.frame_start, main.frame_end
    try: v.view_settings.view_transform = "Standard"
    except Exception: pass
    se = v.sequence_editor_create(); st = strips_of(se)
    s3d = st.new_scene("3D", main, 1, 1)
    s3d.frame_final_end = main.frame_end + 1
    cfg = json.load(open(os.path.join(HERE, "captions.json"), encoding="utf-8"))
    od = os.path.join(HERE, "overlays")
    def img(name, path, ch, f0, f1):
        s = st.new_image(name, path, ch, f0)
        s.frame_final_end = f1
        s.blend_type = "ALPHA_OVER"
        return s
    img("badge", os.path.join(od, "badge.png"), 2, 1, main.frame_end + 1)
    for i, sg in enumerate(cfg["segments"]):
        f0 = int(round(sg["t"][0]*S_.FPS)) + 1; f1 = int(round(sg["t"][1]*S_.FPS)) + 1
        img(f"seg{i:02d}", os.path.join(od, f"seg{i:02d}.png"), 3 + (i % 2), f0, f1)
    if a.audio:
        snd = st.new_sound("audio", os.path.abspath(a.audio), 6, 1)
        if snd.frame_final_end > main.frame_end + 1: snd.frame_final_end = main.frame_end + 1
    # output MP4
    try: r.image_settings.media_type = "VIDEO"   # Blender 5.x
    except Exception: pass
    r.image_settings.file_format = "FFMPEG"
    r.ffmpeg.format = "MPEG4"; r.ffmpeg.codec = "H264"
    r.ffmpeg.constant_rate_factor = "HIGH"; r.ffmpeg.ffmpeg_preset = "GOOD"
    r.ffmpeg.audio_codec = "AAC" if a.audio else "NONE"
    if a.audio: r.ffmpeg.audio_bitrate = 192
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    r.filepath = os.path.abspath(a.out)
    r.use_sequencer = True
    return v

def main():
    a = args()
    car = None if a.car.lower() in ("kotak", "none", "") or not os.path.exists(a.car) else a.car
    if car is None and a.car.lower() not in ("kotak", "none", ""):
        print(f"[make_video] model mobil tidak ada ({a.car}), pakai mobil kotak")
    S = S_.build(car)
    S_.animate(S)
    main_sc = bpy.context.scene; main_sc.name = "Main"
    cameras(main_sc)
    setup_render(main_sc, a)
    v = video_scene(main_sc, a)
    if a.frames:
        f0, f1 = (int(x) for x in a.frames.split("-"))
        v.frame_start, v.frame_end = f0, f1
    if a.save_blend:
        bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(a.save_blend))
    if a.no_render or not bpy.app.background:
        if bpy.context.window: bpy.context.window.scene = main_sc
        print("[make_video] scene siap (tidak dirender).")
        return
    if a.stills:
        base = os.path.splitext(os.path.abspath(a.out))[0]
        try: v.render.image_settings.media_type = "IMAGE"
        except Exception: pass
        v.render.image_settings.file_format = "PNG"
        for sec in a.stills.split(","):
            f = int(float(sec)*S_.FPS) + 1
            v.frame_start = v.frame_end = f
            v.render.filepath = f"{base}_{float(sec):05.1f}s_#####"
            bpy.ops.render.render(animation=True, scene="Video")
            print("[make_video] still:", sec)
        return
    print(f"[make_video] render frame {v.frame_start}-{v.frame_end} -> {v.render.filepath}")
    bpy.ops.render.render(animation=True, scene="Video")
    print("[make_video] selesai:", v.render.filepath)

if __name__ == "__main__":
    main()
