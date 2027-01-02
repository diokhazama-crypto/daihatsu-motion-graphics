"""Sembunyikan benda diam yang tak mungkin terlihat di satu potongan frame (render jauh lebih cepat)."""
import bpy, numpy as np
def cache(S):
    obs = [o for o in bpy.data.collections["static"].objects if o.type in ("MESH", "CURVE", "FONT", "SURFACE")]; c, r = [], []
    bb = {}
    for o in obs:
        if o.data not in bb: bb[o.data] = np.array([tuple(v) for v in o.bound_box])
        M = np.array(o.matrix_world); p = bb[o.data] @ M[:3, :3].T + M[:3, 3]; c.append(p.mean(0)); r.append(np.linalg.norm(p - p.mean(0), axis=1).max())
    return obs, np.array(c), np.array(r)
def cull(S, ca, frames, tan=1.75):
    obs, c, r = ca; keep = np.zeros(len(obs), bool)
    for f in frames:
        S.frame_set(f); M = np.array(S.camera.matrix_world); d = c - M[:3, 3]; L = np.linalg.norm(d, axis=1); z = -(d @ M[:3, 2]); lat = np.sqrt(np.maximum(L ** 2 - z ** 2, 0))
        keep |= ((L < r + 5) | ((z + r > 0) & (lat < np.maximum(z, 0) * tan + r * 1.6 + 1.0))) & (r / np.maximum(L, .1) > .0022) | (r > 6)
        # pembentuk bayangan: pohon besar dekat kamera tetap ada
        keep |= (L < 26) & (r > 1.5)
    n = 0
    for o, k in zip(obs, keep):
        if o.hide_render == bool(k): o.hide_render = not k; n += 1
    return int(keep.sum()), n
