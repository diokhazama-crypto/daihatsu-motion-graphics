import { Easing, spring } from "remotion";

export const FPS = 30;
export const ease = Easing.inOut(Easing.cubic);
export const outBack = Easing.out(Easing.back(1.6));
export const clamp01 = (v: number) => Math.max(0, Math.min(1, v));
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;

/** Nilai di antara keyframe [detik, nilai], dengan easing halus. */
export const kf = (t: number, keys: [number, number][], e: (x: number) => number = ease) => {
  if (t <= keys[0][0]) return keys[0][1];
  for (let i = 1; i < keys.length; i++) {
    const [t1, v1] = keys[i];
    const [t0, v0] = keys[i - 1];
    if (t <= t1) return lerp(v0, v1, e(clamp01((t - t0) / Math.max(1e-6, t1 - t0))));
  }
  return keys[keys.length - 1][1];
};

/** Muncul dengan pantulan (0 -> 1, sedikit lewat 1). */
export const pop = (frame: number, startSec: number, damping = 11) =>
  spring({ frame: frame - Math.round(startSec * FPS), fps: FPS, config: { damping, stiffness: 170, mass: 0.7 } });

/** 0 -> 1 dalam rentang detik [a, b] dengan easing. */
export const ramp = (t: number, a: number, b: number, e: (x: number) => number = ease) => e(clamp01((t - a) / (b - a)));

/** Tampil di [a, b] dengan fade masuk/keluar. */
export const win = (t: number, a: number, b: number, fade = 0.25) =>
  Math.min(ramp(t, a, a + fade), 1 - ramp(t, b - fade, b));
