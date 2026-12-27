// Tekstur prosedural ber-relief. Mahal dibuat, jadi disimpan sekali per tab.
import * as THREE from "three";
import { canvasOf, rng, textureOf } from "./engine";

const memo = new Map<string, unknown>();
export const sekali = <T,>(k: string, f: () => T): T => { if (!memo.has(k)) memo.set(k, f()); return memo.get(k) as T; };

/** noise nilai yang bisa diulang mulus (periode p) */
const noise = (seed: number, p: number) => {
  const r = rng(seed), g = Float32Array.from({ length: p * p }, () => r());
  return (x: number, y: number) => {
    x *= p; y *= p; const xi = Math.floor(x), yi = Math.floor(y); let fx = x - xi, fy = y - yi;
    fx = fx * fx * (3 - 2 * fx); fy = fy * fy * (3 - 2 * fy);
    const a = ((xi % p) + p) % p, b = (a + 1) % p, c = (((yi % p) + p) % p) * p, d = ((((yi + 1) % p) + p) % p) * p;
    return (g[c + a] * (1 - fx) + g[c + b] * fx) * (1 - fy) + (g[d + a] * (1 - fx) + g[d + b] * fx) * fy;
  };
};
const keNormal = (h: Float32Array, n: number, k: number) => {
  const el = canvasOf(n, n, (c) => {
    const im = c.createImageData(n, n);
    for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
      const dx = (h[y * n + ((x + 1) % n)] - h[y * n + ((x + n - 1) % n)]) * k, dy = (h[((y + 1) % n) * n + x] - h[((y + n - 1) % n) * n + x]) * k;
      const l = 1 / Math.hypot(dx, dy, 1), i = (y * n + x) * 4;
      im.data[i] = (-dx * l * 0.5 + 0.5) * 255; im.data[i + 1] = (dy * l * 0.5 + 0.5) * 255; im.data[i + 2] = (l * 0.5 + 0.5) * 255; im.data[i + 3] = 255;
    }
    c.putImageData(im, 0, 0);
  });
  const t = new THREE.CanvasTexture(el); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8; return t;
};

/** tanah retak: sel Voronoi yang tepinya dibengkokkan noise */
export const tanahRetak = () => sekali("tanah", () => {
  const n = 1024, G = 9, r = rng(12);
  const px = Float32Array.from({ length: G * G }, () => r()), py = Float32Array.from({ length: G * G }, () => r());
  const w1 = noise(1, 14), w2 = noise(2, 14), n1 = noise(3, 6), n2 = noise(4, 40), n3 = noise(5, 150), n4 = noise(6, 3), w3 = noise(8, 60);
  const h = new Float32Array(n * n);
  const el = canvasOf(n, n, (c) => {
    const im = c.createImageData(n, n);
    for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
      const u = x / n, v = y / n, wk = w3(u, v) * 0.13;
      const gx = (u + (w1(u, v) - 0.5) * 0.09) * G + wk, gy = (v + (w2(u, v) - 0.5) * 0.09) * G + wk;
      const cx = Math.floor(gx), cy = Math.floor(gy); let f1 = 9, f2 = 9;
      for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) {
        const k = ((((cy + j) % G) + G) % G) * G + ((((cx + i) % G) + G) % G);
        const d = Math.hypot(cx + i + px[k] - gx, cy + j + py[k] - gy); if (d < f1) { f2 = f1; f1 = d; } else if (d < f2) f2 = d;
      }
      const lebar = 0.012 + n1(u, v) * 0.045, retak = Math.min(1, Math.max(0, (f2 - f1) / lebar)), ada = n4(u + 0.3, v) > 0.36 ? 1 : 0.25;
      const cr = 1 - (1 - retak) * ada, a = n1(u, v), b = n2(u, v), d = n3(u, v);
      h[y * n + x] = cr * 0.75 + b * 0.35 + d * 0.22 + Math.min(1, (f2 - f1) * 3) * 0.25;
      const q = 0.62 + a * 0.3 + (b - 0.5) * 0.24 + (d - 0.5) * 0.2, s = (0.55 + 0.45 * cr) * q * 1.12, m = n4(u, v), i = (y * n + x) * 4;
      im.data[i] = (204 + m * 30) * s; im.data[i + 1] = (152 + m * 28) * s; im.data[i + 2] = (108 + m * 26) * s; im.data[i + 3] = 255;
    }
    c.putImageData(im, 0, 0);
  });
  const map = new THREE.CanvasTexture(el); map.colorSpace = THREE.SRGBColorSpace; map.anisotropy = 8; map.wrapS = map.wrapT = THREE.RepeatWrapping;
  const normalMap = keNormal(h, n, 3.2);
  map.repeat.set(46, 46); normalMap.repeat.set(46, 46);
  return { map, normalMap };
});

export const goni = () => sekali("goni", () => {
  const n = 512, a = noise(21, 7), b = noise(22, 30), h = new Float32Array(n * n);
  const el = canvasOf(n, n, (c) => {
    const im = c.createImageData(n, n);
    for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
      const u = x / n, v = y / n, t = Math.sin(x * 0.98) * Math.sin(y * 0.98) * 0.5 + 0.5;
      h[y * n + x] = t * 0.3 + a(u, v) * 2.4 + b(u, v) * 0.7;
      const s = 0.72 + a(u, v) * 0.22 + t * 0.1 + (b(u, v) - 0.5) * 0.12, i = (y * n + x) * 4;
      im.data[i] = 232 * s; im.data[i + 1] = 196 * s; im.data[i + 2] = 136 * s; im.data[i + 3] = 255;
    }
    c.putImageData(im, 0, 0);
    c.globalAlpha = 0.85; c.fillStyle = "#2f6b3a"; c.font = "118px 'Archivo Black', sans-serif"; c.textAlign = "center"; c.fillText("PADI", 256, 306);
    c.fillRect(70, 186, 372, 12); c.fillRect(70, 328, 372, 12);
  });
  const map = new THREE.CanvasTexture(el); map.colorSpace = THREE.SRGBColorSpace; map.anisotropy = 8;
  return { map, normalMap: keNormal(h, n, 1.5) };
});

export const kayu = () => sekali("kayu", () => {
  const n = 512, a = noise(31, 5), b = noise(32, 90), h = new Float32Array(n * n);
  const el = canvasOf(n, n, (c) => {
    const im = c.createImageData(n, n);
    for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) {
      const u = x / n, v = y / n, s = Math.sin((u * 9 + a(u, v * 0.2) * 2.2) * 9) * 0.5 + 0.5, f = b(u, v * 0.04), k = 0.62 + s * 0.2 + f * 0.25;
      h[y * n + x] = s * 0.5 + f; const i = (y * n + x) * 4;
      im.data[i] = 176 * k; im.data[i + 1] = 118 * k; im.data[i + 2] = 72 * k; im.data[i + 3] = 255;
    }
    c.putImageData(im, 0, 0);
  });
  const map = new THREE.CanvasTexture(el); map.colorSpace = THREE.SRGBColorSpace; map.wrapS = map.wrapT = THREE.RepeatWrapping;
  return { map, normalMap: keNormal(h, n, 1.6) };
});

/** kartu berisi beberapa batang padi; digandakan ribuan kali */
export const kartuPadi = () => sekali("padi", () => textureOf(256, 512, (c) => {
  const r = rng(5);
  for (let i = 0; i < 9; i++) {
    const x = 40 + r() * 176, top = 60 + r() * 130, dx = (r() - 0.5) * 80;
    const g = c.createLinearGradient(0, top, 0, 512); g.addColorStop(0, "#e6b85a"); g.addColorStop(0.55, "#b98a35"); g.addColorStop(1, "#57401a");
    const P = (q: number) => [x + dx * q * q, 512 + (top - 512) * q];
    c.strokeStyle = g; c.lineWidth = 7; c.beginPath(); for (let q = 0; q <= 1; q += 0.1) { const p = P(q); c[q ? "lineTo" : "moveTo"](p[0], p[1]); } c.stroke();
    if (i % 3 === 0) { c.lineWidth = 9; const p = P(0.35 + r() * 0.2); c.beginPath(); c.moveTo(p[0], p[1]); c.quadraticCurveTo(p[0] + 30, p[1] - 80, p[0] + 62 * (r() > 0.5 ? 1 : -1), p[1] - 40); c.stroke(); }
    // malai merunduk
    const s = dx > 0 ? 1 : -1;
    for (let k = 0; k < 13; k++) {
      const q = k / 12, bx = x + dx + s * q * 34 * (0.4 + q), by = top - 26 + q * q * 96 - Math.sin(q * 3) * 16;
      for (const o of [-1, 1]) { c.fillStyle = ["#f6d27a", "#e9b64c", "#cf932f"][(k + (o > 0 ? 1 : 0)) % 3]; c.beginPath(); c.ellipse(bx + o * 7, by, 6.5, 12, o * 0.5, 0, 7); c.fill(); }
    }
  }
}));

/** satu pelepah kelapa */
export const pelepah = () => sekali("pelepah", () => textureOf(512, 192, (c) => {
  const r = rng(9);
  for (let x = 6; x < 500; x += 9) for (const s of [-1, 1]) {
    const q = x / 512, L = 88 * Math.sin(Math.min(1, q * 1.5 + 0.22) * 1.6) * (1 - q * q * 0.75);
    c.strokeStyle = ["#5b8440", "#4a7238", "#71964a", "#3d5f30"][Math.floor(r() * 4)]; c.lineWidth = 8; c.lineCap = "round";
    c.beginPath(); c.moveTo(x, 96); c.quadraticCurveTo(x + 14, 96 + s * L * 0.6, x + 34 + r() * 10, 96 + s * L); c.stroke();
  }
  c.strokeStyle = "#a9b25a"; c.lineWidth = 9; c.beginPath(); c.moveTo(0, 96); c.lineTo(506, 96); c.stroke();
}));

/** awan bervolume: tiap gumpalan diberi cahaya dari kiri atas */
export const awanVolume = (seed: number, terang: string, gelap: string) => textureOf(768, 440, (c) => {
  const r = rng(seed); const p: number[][] = [];
  const pusat = Array.from({ length: 4 }, (_, i) => [170 + i * 140 + (r() - 0.5) * 60, 90 + r() * 120]);
  for (let i = 0; i < 120; i++) {
    const k = pusat[i % 4], a = r() * 7, d = Math.sqrt(r()) * 100; const x = k[0] + Math.cos(a) * d * 1.15, y = Math.min(330, k[1] + 110 + Math.sin(a) * d * 1.05);
    p.push([x, y, 20 + r() * 38]);
  }
  p.sort((a, b) => b[1] - a[1]); // yang atas digambar terakhir? bawah dulu
  p.reverse();
  const ca = new THREE.Color(terang), cb = new THREE.Color(gelap);
  for (const [x, y, s] of p) {
    const k = Math.min(1, Math.max(0, (y - 130) / 230)), atas = ca.clone().lerp(cb, k * 0.55), bawah = ca.clone().lerp(cb, 0.35 + k * 0.65);
    const g = c.createRadialGradient(x - s * 0.35, y - s * 0.45, s * 0.1, x, y, s);
    g.addColorStop(0, atas.getStyle()); g.addColorStop(0.75, atas.clone().lerp(bawah, 0.55).getStyle()); g.addColorStop(1, bawah.getStyle());
    c.fillStyle = g; c.beginPath(); c.arc(x, y, s, 0, 7); c.fill();
  }
});
