// Gambar 2D: garis tepi tebal gelap, warna rata + satu bayangan lembut.
import { Draw, rng, textureOf, canvasOf, H } from "./engine";

const INK = "#2a1d24";
type C = CanvasRenderingContext2D;
const shape = (c: C, fill: string | CanvasGradient, lw: number, path: () => void) => {
  c.beginPath(); path(); c.fillStyle = fill; c.fill();
  c.lineWidth = lw; c.strokeStyle = INK; c.lineJoin = "round"; c.lineCap = "round"; c.stroke();
};
export type Pose = {
  mouth: "datar" | "senyum" | "teriak" | "bicara" | "cemas";
  /** 0 terbuka .. 1 tertutup */
  blink?: number;
  /** posisi telapak kiri/kanan relatif bahu, piksel */
  handL: [number, number];
  handR: [number, number];
  /** arah kepala -1..1: muka bergeser di permukaan kepala */
  turn?: number;
  /** arah bola mata */
  look?: [number, number];
  /** -1 sedih .. 1 marah/yakin */
  alis?: number;
  /** 0 jari mekar .. 1 menggenggam */
  genggam?: number;
  lean?: number; breath?: number; kepala?: number; sit?: boolean; hat?: boolean; topi?: [number, number]; langkah?: number;
};

const garisPotong = (c: C, path: () => void, isi: () => void) => { c.save(); c.beginPath(); path(); c.clip(); isi(); c.restore(); };
/**
 * Tangan stickman: telapak putih mungil, 3 jari mekar + jempol, manset muda di pergelangan.
 * Tinta digambar dulu untuk semua bagian, baru isi putih, supaya jari menyatu tanpa garis di dalam.
 */
const tangan = (c: C, x: number, y: number, a: number, sisi: number, genggam: number, baju: string) => {
  c.save(); c.translate(x, y); c.rotate(a); c.scale(sisi, 1); c.lineCap = "round";
  const G = 1 - genggam, jari: number[][] = [[-0.5, 27], [-0.04, 32], [0.42, 28]].map(([r, l]) => { const L = l * (0.35 + 0.65 * G), q = r * (0.45 + 0.75 * G); return [Math.sin(q) * 7, 5, Math.sin(q) * L * 1.15, 6 + Math.cos(q) * L]; });
  jari.push([-7, 0, -23 * (0.55 + 0.45 * G), 5 + 6 * genggam]); // jempol
  const gambar = (st: string, w: number, r: number) => { c.strokeStyle = st; c.fillStyle = st; c.lineWidth = w; for (const f of jari) { c.beginPath(); c.moveTo(f[0], f[1]); c.lineTo(f[2], f[3]); c.stroke(); } c.beginPath(); c.ellipse(0, 3, 13 + r, 14 + r, 0, 0, 7); c.fill(); };
  gambar(INK, 19, 5); gambar("#fff", 9.5, 0);
  shape(c, baju, 6, () => c.roundRect(-18, -21, 36, 14, 6));
  c.restore();
};
const limb2 = (c: C, col: string, w: number, p: number[], tepi = 12) => {
  const go = (st: string, lw: number) => { c.beginPath(); c.moveTo(p[0], p[1]); c.quadraticCurveTo(p[2], p[3], p[4], p[5]); c.strokeStyle = st; c.lineWidth = lw; c.lineCap = "round"; c.stroke(); };
  go(INK, w + tepi); go(col, w);
};

/** pipa stickman: garis tinta, warna, lalu kilap tipis supaya terasa membulat */
const pipaTinta = (c: C, col: string, kilap: string, w: number, p: number[]) => {
  limb2(c, col, w, p, 11);
  c.save(); c.translate(-w * 0.16, -w * 0.1); c.beginPath(); c.moveTo(p[0], p[1]); c.quadraticCurveTo(p[2], p[3], p[4], p[5]); c.strokeStyle = kilap; c.lineWidth = w * 0.3; c.stroke(); c.restore();
};
const PANJANG_LENGAN = 196;

/** Pak Tani, gaya stickman: kepala bola putih, badan lonceng ramping, tangan & kaki pipa tipis. Ruang 640x900 */
export const petani = (p: Pose): Draw => (c, w) => {
  c.scale(w / 640, w / 640); c.translate(320, 884);
  const b = (p.breath ?? 0) * 4, tn = p.turn ?? 0, celana = "#2c3f5c", kC = "#4d678c";
  const sepatu = (x: number, y: number, s: number) => shape(c, "#5a3a2a", 7, () => { c.moveTo(x - 15, y - 12); c.lineTo(x + 8, y - 12); c.quadraticCurveTo(x + s * 32, y - 6, x + s * 30, y + 8); c.lineTo(x - s * 16, y + 8); c.closePath(); });
  if (p.sit) for (const [ox, col] of [[-12, "#223149"], [10, celana]] as const) { sepatu(104 + ox, -58, 1); pipaTinta(c, col, kC, 19, [ox, -208, 112 + ox, -262, 100 + ox, -72]); }
  else { const L = p.langkah ?? 0; for (const s of [-1, 1]) { const kx = s * 30 + L * s * 24, ky = -16 - Math.max(0, L * s) * 26; sepatu(kx, ky, s); pipaTinta(c, celana, kC, 19, [s * 27, -205, s * 34 + L * s * 16, -120, kx - s * 2, ky - 12]); } }

  c.rotate(p.lean ?? 0); c.translate(0, -b);
  const badan = () => { c.moveTo(-42, -446); c.quadraticCurveTo(-62, -330, -75, -222); c.quadraticCurveTo(-76, -192, -46, -190); c.lineTo(46, -190); c.quadraticCurveTo(76, -192, 75, -222); c.quadraticCurveTo(62, -330, 42, -446); c.closePath(); };
  const g = c.createLinearGradient(-76, 0, 78, 0); g.addColorStop(0, "#c25c14"); g.addColorStop(0.3, "#f59331"); g.addColorStop(0.6, "#f08a28"); g.addColorStop(1, "#b04f10");
  shape(c, g, 11, badan);
  garisPotong(c, badan, () => {
    const v = c.createLinearGradient(0, -450, 0, -190); v.addColorStop(0, "rgba(80,25,0,.45)"); v.addColorStop(0.2, "rgba(80,25,0,0)"); c.fillStyle = v; c.fillRect(-100, -460, 200, 280);
    c.strokeStyle = "rgba(95,38,8,.8)"; c.lineWidth = 4; c.beginPath(); c.moveTo(tn * 18, -446); c.lineTo(tn * 24, -190); c.stroke(); c.strokeRect(24 + tn * 8, -350, 27, 30);
    c.fillStyle = "#ffe9b0"; for (let i = 0; i < 4; i++) { c.beginPath(); c.arc(tn * 22, -392 + i * 48, 4.5, 0, 7); c.fill(); }
    c.fillStyle = "#6b3f22"; c.fillRect(-90, -232, 180, 18); c.strokeStyle = INK; c.strokeRect(-90, -232, 180, 18); c.fillStyle = "#f0c04c"; c.fillRect(tn * 24 - 11, -235, 22, 24); c.strokeRect(tn * 24 - 11, -235, 22, 24);
  });
  const sr = () => { c.moveTo(-44, -432); c.lineTo(-18, -442); c.lineTo(62, -262); c.lineTo(36, -246); c.closePath(); };
  shape(c, "#2f7a66", 7, sr);
  garisPotong(c, sr, () => { c.lineWidth = 4; c.strokeStyle = "rgba(235,240,200,.6)"; for (const d of [-9, 5]) { c.beginPath(); c.moveTo(-28 + d, -440); c.lineTo(52 + d, -250); c.stroke(); } for (let i = 0; i < 9; i++) { c.beginPath(); c.moveTo(-60, -420 + i * 24); c.lineTo(80, -480 + i * 24); c.stroke(); } });

  // kepala: bola putih, muka digambar garis sederhana
  c.save(); c.translate(0, -452); c.rotate(p.kepala ?? 0); c.translate(0, 452);
  const kp = () => c.arc(0, -556, 118, 0, 7), lx = tn * 46, m = p.mouth, kaget = m === "teriak";
  const hg = c.createRadialGradient(-24, -590, 40, 0, -556, 122); hg.addColorStop(0, "#ffffff"); hg.addColorStop(0.72, "#fdfbff"); hg.addColorStop(1, "#cfc4dc");
  shape(c, hg, 12, kp);
  garisPotong(c, kp, () => {
    // rambut: bidang rata bertepi tegas di sisi belakang kepala
    const sisi = tn >= 0 ? -1 : 1, tepi = sisi * (66 - Math.abs(tn) * 34) ; c.fillStyle = "#5a4034"; c.strokeStyle = INK; c.lineWidth = 6;
    c.beginPath(); c.moveTo(tepi, -700); c.lineTo(tepi + sisi * 3, -538); c.lineTo(sisi * 140, -526); c.lineTo(sisi * 140, -700); c.closePath(); c.fill(); c.stroke();
    if (Math.abs(tn) < 0.4) { c.beginPath(); c.moveTo(-sisi * 86, -700); c.lineTo(-sisi * 88, -552); c.lineTo(-sisi * 140, -546); c.lineTo(-sisi * 140, -700); c.closePath(); c.fill(); c.stroke(); }
    if (p.hat !== false) { const v = c.createLinearGradient(0, -640, 0, -590); v.addColorStop(0, "rgba(60,40,70,.5)"); v.addColorStop(1, "rgba(60,40,70,0)"); c.fillStyle = v; c.fillRect(-130, -680, 260, 95); }
  });
  if (p.hat === false) { c.strokeStyle = INK; c.lineWidth = 6; for (const d of [-20, 0, 20]) { c.beginPath(); c.moveTo(d * 0.4, -672); c.quadraticCurveTo(d, -700, d * 1.8, -704); c.stroke(); } }
  const bl = Math.min(1, Math.max(0, p.blink ?? 0)), lk = p.look ?? [tn, 0], al = p.alis ?? 0;
  c.lineCap = "round"; c.strokeStyle = INK;
  for (const s of [-1, 1]) {
    const x = lx + s * 37, y = -566;
    if (bl > 0.72) { c.lineWidth = 7; c.beginPath(); c.moveTo(x - 21, y); c.lineTo(x + 21, y); c.stroke(); }
    else if (kaget) { const r = s > 0 ? 27 : 24; shape(c, "#fff", 6, () => c.arc(x, y - 4, r, 0, 7)); c.fillStyle = INK; c.beginPath(); c.arc(x + lk[0] * 8, y - 4, 5, 0, 7); c.fill(); }
    else {
      const ry = 14 * (1 - bl * 0.8), mt = () => { c.moveTo(x - 23, y); c.quadraticCurveTo(x, y - ry * 1.7, x + 23, y); c.quadraticCurveTo(x, y + ry * 1.7, x - 23, y); };
      shape(c, "#fff", 6, mt); garisPotong(c, mt, () => { c.fillStyle = INK; c.beginPath(); c.arc(x + lk[0] * 10, y + lk[1] * 5, 8.5, 0, 7); c.fill(); });
    }
    const ay = kaget ? -618 : -598; c.strokeStyle = INK; c.lineWidth = 8; c.beginPath(); c.moveTo(x - s * 19, ay + al * 9); c.quadraticCurveTo(x, ay - 8, x + s * 21, ay - al * 5 + 2); c.stroke();
  }
  const mx = lx * 1.08;
  if (kaget) { const mm = () => c.ellipse(mx + 4, -478, 22, 25, 0.08, 0, 7); shape(c, "#5c1420", 7, mm); garisPotong(c, mm, () => { c.fillStyle = "#b8404f"; c.beginPath(); c.ellipse(mx + 4, -458, 17, 11, 0, 0, 7); c.fill(); }); }
  else if (m === "bicara" || m === "senyum") { const h = m === "senyum" ? 26 : 15; shape(c, "#5c1420", 6, () => { c.moveTo(mx - 26, -494); c.quadraticCurveTo(mx, -487, mx + 26, -494); c.quadraticCurveTo(mx, -494 + h * 2, mx - 26, -494); }); }
  else if (m === "cemas") { shape(c, "#fff", 6, () => c.roundRect(mx - 25, -499, 50, 25, 8)); c.lineWidth = 3.5; c.beginPath(); c.moveTo(mx - 24, -486); c.lineTo(mx + 24, -486); for (const d of [-12, 0, 12]) { c.moveTo(mx + d, -498); c.lineTo(mx + d, -475); } c.stroke(); }
  else { c.lineWidth = 7; c.beginPath(); c.moveTo(mx - 15, -482); c.lineTo(mx + 15, -482); c.stroke(); }
  // kumis: bidang cokelat melebar, jauh dari mulut supaya tidak terbaca sebagai bibir
  shape(c, "#6b4530", 5, () => { c.moveTo(mx, -530); c.quadraticCurveTo(mx + 26, -538, mx + 58, -512); c.quadraticCurveTo(mx + 28, -512, mx, -517); c.quadraticCurveTo(mx - 28, -512, mx - 58, -512); c.quadraticCurveTo(mx - 26, -538, mx, -530); });
  if (p.hat !== false) { const [dy, rt] = p.topi ?? [0, 0]; c.save(); c.translate(0, -630 - dy); c.rotate(rt); caping(c, tn * 8, 0, 0.9); c.restore(); }
  c.restore();

  // lengan paling depan: panjang tetap, siku melengkung lentur ke luar/bawah
  for (const [s, h] of [[-1, p.handL], [1, p.handR]] as const) {
    const sx = s * 47, sy = -398, hx = s * 70 + h[0], hy = -404 + h[1], dx = hx - sx, dy = hy - sy, d = Math.hypot(dx, dy) || 1;
    let nx = -dy / d, ny = dx / d; if (s * nx + 0.9 * ny < 0) { nx = -nx; ny = -ny; }
    const lengkung = Math.max(14, Math.sqrt(Math.max(0, PANJANG_LENGAN ** 2 - d * d)) * 0.92), kx = sx + dx / 2 + nx * lengkung, ky = sy + dy / 2 + ny * lengkung;
    pipaTinta(c, "#ee8626", "#ffc27a", 21, [sx, sy, kx, ky, hx, hy]);
    const a = Math.atan2(hy - ky, hx - kx) - Math.PI / 2; tangan(c, hx + Math.sin(-a) * 17, hy + Math.cos(a) * 17, a, s, p.genggam ?? 0, "#ffd9a0");
  }
};

export const caping = (c: C, x: number, y: number, k: number) => {
  c.save(); c.translate(x, y); c.scale(k, k);
  shape(c, "#7a5222", 10, () => c.ellipse(0, 26, 180, 25, 0, 0, 7));
  const g = c.createLinearGradient(-170, 0, 170, 0); g.addColorStop(0, "#d9ae5a"); g.addColorStop(0.32, "#f7dc97"); g.addColorStop(0.62, "#e2b660"); g.addColorStop(1, "#9c6c2a");
  const bt = () => { c.moveTo(-182, 24); c.quadraticCurveTo(-76, -44, -10, -120); c.quadraticCurveTo(0, -128, 10, -120); c.quadraticCurveTo(76, -44, 182, 24); c.quadraticCurveTo(0, 58, -182, 24); };
  shape(c, g, 11, bt);
  garisPotong(c, bt, () => {
    c.lineWidth = 3.5; c.strokeStyle = "rgba(112,70,20,.5)"; for (let i = -7; i <= 7; i++) { c.beginPath(); c.moveTo(0, -126); c.lineTo(i * 29, 66); c.stroke(); }
    c.strokeStyle = "rgba(112,70,20,.42)"; for (let i = 1; i < 7; i++) { c.beginPath(); c.ellipse(0, -128 + i * 24, i * 29, i * 6.6, 0, 0.1, 3.04); c.stroke(); }
    c.strokeStyle = "#8a5a22"; c.lineWidth = 9; c.beginPath(); c.moveTo(-182, 19); c.quadraticCurveTo(0, 53, 182, 19); c.stroke();
  }); c.restore();
};

/** Ayam: lelucon berulang. Ruang gambar 400x420 */
export const ayam = (o: { peck?: number; blink?: boolean; hat?: boolean; flap?: number; lari?: number; toleh?: number }): Draw => (c, w) => {
  c.scale(w / 400, w / 400); c.translate(190, 408);
  const L = o.lari ?? 0;
  for (const s of [-1, 1]) { const kx = s * 20 + Math.sin(L + (s > 0 ? 0 : Math.PI)) * (L ? 34 : 0), ky = -8 - Math.max(0, Math.cos(L + (s > 0 ? 0 : Math.PI))) * (L ? 24 : 0); limb2(c, s < 0 ? "#c97f1f" : "#efa433", 8, [s * 20, -100, s * 14 - 12, -54, kx, ky], 9); for (const d of [-16, 4, 20]) limb2(c, "#efa433", 5, [kx, ky, kx + d * 0.5, ky, kx + d, ky + 5], 7); }
  for (const [a, col] of [[-0.35, "#5d2512"], [0, "#8f3c1c"], [0.35, "#b9562a"]] as const) { c.save(); c.translate(-74, -158); c.rotate(a); shape(c, col, 8, () => { c.moveTo(0, -14); c.quadraticCurveTo(-60, -110, -112, -74); c.quadraticCurveTo(-86, -10, 0, 26); }); c.restore(); }
  const g = c.createRadialGradient(-20, -180, 10, 0, -140, 120); g.addColorStop(0, "#fffaf0"); g.addColorStop(0.6, "#f8e8cc"); g.addColorStop(1, "#d6b98e"); const bd = () => c.ellipse(0, -140, 106, 72, -0.12, 0, 7); shape(c, g, 10, bd);
  garisPotong(c, bd, () => { c.strokeStyle = "rgba(170,125,75,.55)"; c.lineWidth = 4; for (let i = 0; i < 16; i++) { const x = -70 + (i % 6) * 32 + (i % 2) * 12, y = -176 + Math.floor(i / 6) * 34; c.beginPath(); c.arc(x, y, 10, 0.3, 2.6); c.stroke(); } });
  c.save(); c.translate(22, -152); c.rotate((o.flap ?? 0) * 1.1); shape(c, "#ecd3a6", 8, () => { c.moveTo(16, -22); c.quadraticCurveTo(-40, -44, -108, -6); c.lineTo(-84, 4); c.lineTo(-96, 20); c.lineTo(-62, 22); c.lineTo(-60, 36); c.quadraticCurveTo(10, 40, 16, -22); }); c.restore();
  c.save(); c.translate(74, -176); c.rotate((o.peck ?? 0) * 1.5);
  if (!o.hat) shape(c, "#dd2f2b", 8, () => { c.moveTo(-14, -94); c.quadraticCurveTo(-26, -132, -4, -138); c.quadraticCurveTo(6, -122, 10, -116); c.quadraticCurveTo(12, -150, 30, -146); c.quadraticCurveTo(40, -126, 38, -96); });
  shape(c, "#dd2f2b", 6, () => c.ellipse(44, -36, 11, 18, 0, 0, 7));
  const hg = c.createLinearGradient(-30, 0, 60, 0); hg.addColorStop(0, "#e9d3ae"); hg.addColorStop(0.4, "#fffaf0"); hg.addColorStop(1, "#f1dcb8"); shape(c, hg, 10, () => { c.moveTo(-38, 22); c.quadraticCurveTo(-32, -40, -20, -80); c.quadraticCurveTo(18, -132, 54, -80); c.quadraticCurveTo(50, -30, 34, 28); c.lineTo(22, 14); c.lineTo(8, 32); c.lineTo(-8, 14); c.lineTo(-22, 32); c.closePath(); });
  shape(c, "#f6a821", 7, () => { c.moveTo(48, -88); c.quadraticCurveTo(82, -84, 100, -64); c.lineTo(48, -52); c.closePath(); }); c.lineWidth = 4; c.beginPath(); c.moveTo(50, -68); c.lineTo(90, -65); c.stroke();
  for (const [x, rr] of [[36, 17], [10, 21]]) { if (o.blink) { c.beginPath(); c.moveTo(x - 15, -80); c.lineTo(x + 15, -80); c.lineWidth = 7; c.stroke(); } else { shape(c, "#fff", 6, () => c.arc(x, -80, rr, 0, 7)); c.fillStyle = INK; c.beginPath(); c.arc(x + (o.toleh ?? 0.4) * 8, -79, 7, 0, 7); c.fill(); } }
  if (o.hat) caping(c, 12, -110, 0.58); c.restore();
};

export const seru: Draw = (c) => {
  c.translate(75, 0);
  shape(c, "#ee2b2b", 14, () => { c.moveTo(-34, 24); c.lineTo(34, 24); c.lineTo(19, 170); c.lineTo(-19, 170); c.closePath(); });
  shape(c, "#ee2b2b", 14, () => c.arc(0, 216, 23, 0, 7));
};

// ---------- tekstur dunia ----------
const rumpun = (c: C, w: number, h: number, seed: number, n: number, top: string, bot: string) => {
  const r = rng(seed);
  const g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, top); g.addColorStop(1, bot);
  for (let i = 0; i < n; i++) {
    const x = r() * w, hh = h * (0.62 + r() * 0.34), dx = (r() - 0.5) * 60;
    c.strokeStyle = g; c.lineWidth = 3 + r() * 4; c.globalAlpha = 1;
    c.beginPath(); c.moveTo(x, h); c.quadraticCurveTo(x, h - hh * 0.6, x + dx, h - hh); c.stroke();
    if (i % 2) { c.fillStyle = r() > 0.5 ? "#f2c451" : "#dc9a2c"; for (let k = 0; k < 7; k++) { c.beginPath(); c.ellipse(x + dx * (1 - k * 0.07) + (k % 2 ? 5 : -5), h - hh + k * 9, 4.5, 8, dx / 90, 0, 7); c.fill(); } }
  }
};
export const bukit = (seed: number, col: string) => textureOf(1024, 256, (c, w, h) => {
  const r = rng(seed), a = r() * 7, b = r() * 7;
  c.beginPath(); c.moveTo(0, h);
  for (let x = 0; x <= w; x += 8) {
    const gunung = seed === 1 ? Math.max(0, 178 * Math.exp(-Math.abs(x - 640) / 170) + Math.sin(x / 17) * 2.5) : 0;
    c.lineTo(x, h - Math.max(gunung, 58 + 24 * Math.sin(x / 90 + a) + 12 * Math.sin(x / 37 + b)));
  }
  c.lineTo(w, h); c.fillStyle = col; c.fill();
});
export const bunga = textureOf.bind(null, 128, 256, (c: C) => {
  c.strokeStyle = "#4f7f35"; c.lineWidth = 8; c.beginPath(); c.moveTo(64, 256); c.quadraticCurveTo(50, 160, 64, 70); c.stroke();
  c.fillStyle = "#f04438"; for (let i = 0; i < 6; i++) { c.beginPath(); c.arc(64 + Math.cos(i) * 24, 58 + Math.sin(i) * 20, 22, 0, 7); c.fill(); }
  c.fillStyle = "#ffd24d"; c.beginPath(); c.arc(64, 58, 13, 0, 7); c.fill();
});
/** debu bergumpal, bukan lingkaran polos */
export const debu = (seed: number) => textureOf(256, 256, (c) => {
  const r = rng(seed * 7 + 3);
  for (let i = 0; i < 34; i++) {
    const a = r() * 7, d = Math.sqrt(r()) * 72, x = 128 + Math.cos(a) * d, y = 128 + Math.sin(a) * d * 0.8, s = 20 + r() * 32;
    const g = c.createRadialGradient(x - s * 0.3, y - s * 0.4, 1, x, y, s); g.addColorStop(0, "rgba(255,255,255,.34)"); g.addColorStop(0.6, "rgba(225,225,225,.2)"); g.addColorStop(1, "rgba(200,200,200,0)");
    c.fillStyle = g; c.fillRect(x - s, y - s, s * 2, s * 2);
  }
});
export const blob = () => textureOf(128, 128, (c) => { const g = c.createRadialGradient(64, 64, 4, 64, 64, 62); g.addColorStop(0, "rgba(255,255,255,.9)"); g.addColorStop(0.5, "rgba(255,255,255,.5)"); g.addColorStop(1, "rgba(255,255,255,0)"); c.fillStyle = g; c.fillRect(0, 0, 128, 128); });
export const rumput = () => textureOf(256, 224, (c) => {
  const r = rng(77);
  for (let i = 0; i < 46; i++) { const x = 128 + (r() - 0.5) * 80, dx = (x - 128) * 2.1 + (r() - 0.5) * 40, h = 90 + r() * 120; const g = c.createLinearGradient(0, 224 - h, 0, 224); g.addColorStop(0, "#8b9350"); g.addColorStop(1, "#3f4a24"); c.strokeStyle = g; c.lineWidth = 6; c.lineCap = "round"; c.beginPath(); c.moveTo(x, 226); c.quadraticCurveTo(x + dx * 0.2, 224 - h * 0.7, 128 + dx, 224 - h); c.stroke(); }
});
/** Benda penyapu: seikat padi, blur gerak horizontal dengan menumpuk salinan */
export const penyapuPadi = () => {
  const src = canvasOf(560, H, (c) => { for (let y = 0; y < 16; y++) { c.save(); c.translate(0, y * 130 - 160); rumpun(c, 560, 420, 40 + y, 420, "#d9a548", "#80561f"); c.restore(); } });
  return canvasOf(760, H, (c) => { for (let i = 0; i < 24; i++) { c.globalAlpha = 1 / (i + 1); c.drawImage(src, 40 + i * 5, 0); }
    // kedua tepi dilembutkan supaya terbaca sebagai blur gerak
    c.globalAlpha = 1; c.globalCompositeOperation = "destination-in";
    const g = c.createLinearGradient(40, 0, 720, 0); g.addColorStop(0, "rgba(0,0,0,0)"); g.addColorStop(0.16, "#000"); g.addColorStop(0.84, "#000"); g.addColorStop(1, "rgba(0,0,0,0)");
    c.fillStyle = g; c.fillRect(0, 0, 760, H); });
};
