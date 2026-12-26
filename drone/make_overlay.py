"""Jadwal teks + posisi titik penunjuk per frame -> src/drone.json. EDIT TEKS: STOPS di camera.py, judul/CTA di sini."""
import json, os
from camera import *
K = 2; FPS60 = FPS*K   # video 60 fps; jadwal (f0,f1) tetap dalam satuan 1/30 dtk, posisi titik per frame 60 fps
stops = []
for s in STOPS:
    f0, f1 = round(s["t0"]*FPS), round(s["t1"]*FPS)
    stops.append({**{k: s[k] for k in ("title","body")}, "f0": f0, "f1": f1,
                  "track": [[round(v, 5) for v in project(s["anchor"], f/FPS60)] for f in range(f0*K, f1*K+1)]})
kilau=[dict(f0=round((q-d/2)*FPS), f1=round((q+d/2)*FPS), k=k, track=[[round(v,5) for v in project(P, f/FPS60)] for f in range(round((q-d/2)*FPS)*K, round((q+d/2)*FPS)*K+1)]) for P,q,d,k in KILAU]
json.dump(dict(kilau=kilau, fps=FPS60, durationInFrames=NF*K, stops=stops,
    hook=dict(f0=5, f1=round(2.9*FPS), title="SHOWROOM DAIHATSU\n4 LANTAI", sub="di Balikpapan. Udah pernah masuk?"),
    intro=dict(f0=round(3.0*FPS), f1=round(6.3*FPS), title="ASTRA DAIHATSU\nKLANDASAN", sub="Balikpapan, Kalimantan Timur"),
    outro=dict(f0=round(42.5*FPS), title="ASTRA DAIHATSU\nKLANDASAN", sub="Jl. Jenderal Sudirman, Balikpapan")),
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../src/drone.json"), "w"), indent=0)
