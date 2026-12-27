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
  lean?: number; breath?: number; kepala?: number; sit?: boolean; hat?: boolean; topi?: [number, number]; langkah?: number;
};

const garisPotong = (c: C, path: () => void, isi: () => void) => { c.save(); c.beginPath(); path(); c.clip(); isi(); c.restore(); };
const tangan = (c: C, x: number, y: number, a: number, sisi: number) => {
  c.save(); c.translate(x, y); c.rotate(a); c.scale(sisi, 1);
  const jari = (p: number[], w: number) => limb2(c, "#e9ac74", w, p, 8);
  jari([-10, 0, -26, 6, -30, 18], 11);
  jari([-10, 10, -16, 28, -15, 38], 11); jari([0, 12, 0, 32, 1, 43], 11); jari([10, 10, 15, 28, 16, 37], 11);
  shape(c, "#e9ac74", 7, () => c.ellipse(0, 2, 19, 20, 0, 0, 7));
  c.fillStyle = "#e9ac74"; c.beginPath(); c.ellipse(0, 8, 15, 13, 0, 0, 7); c.fill(); c.restore();
};
const limb2 = (c: C, col: string, w: number, p: number[], tepi = 12) => {
  const go = (st: string, lw: number) => { c.beginPath(); c.moveTo(p[0], p[1]); c.quadraticCurveTo(p[2], p[3], p[4], p[5]); c.strokeStyle = st; c.lineWidth = lw; c.lineCap = "round"; c.stroke(); };
  go(INK, w + tepi); go(col, w);
};

/** Pak Tani: ruang gambar 640x900, kanvas boleh lebih besar (diskalakan otomatis) */
export const petani = (p: Pose): Draw => (c, w) => {
  c.scale(w / 640, w / 640); c.translate(320, 884);
  const b = (p.breath ?? 0) * 5, tn = p.turn ?? 0, celana = "#45546b";
  if (p.sit) {
    limb2(c, "#2f3a4b", 34, [-10, -205, 92, -255, 84, -122]); limb2(c, celana, 36, [6, -205, 122, -262, 112, -128]);
    limb2(c, "#d99b66", 22, [112, -112, 116, -86, 112, -66]); shape(c, "#6e4329", 8, () => c.ellipse(126, -50, 38, 15, 0, 0, 7));
  } else {
    const L = p.langkah ?? 0;
    for (const s of [-1, 1]) {
      const kx = s * 40 + L * s * 26, ky = -22 - Math.max(0, L * s) * 26;
      limb2(c, "#d99b66", 22, [s * 38, -100, s * 42 + L * s * 12, -70, kx, ky]); limb2(c, celana, 38, [s * 36, -200, s * 42, -150, s * 40 + L * s * 10, -100]);
      shape(c, "#6e4329", 8, () => c.ellipse(kx + 8 * s, ky + 8, 35, 14, 0, 0, 7)); c.strokeStyle = "#3f2415"; c.lineWidth = 6; c.beginPath(); c.moveTo(kx - 12, ky + 2); c.lineTo(kx + 12 * s, ky - 6); c.stroke();
    }
  }
  c.rotate(p.lean ?? 0); c.translate(0, -b);
  const badan = () => { c.moveTo(-90, -188); c.quadraticCurveTo(-106, -310, -64, -436); c.quadraticCurveTo(0, -474, 64, -436); c.quadraticCurveTo(106, -310, 90, -188); c.quadraticCurveTo(0, -164, -90, -188); };
  const g = c.createLinearGradient(-100, 0, 104, 0); g.addColorStop(0, "#c9621a"); g.addColorStop(0.16, "#ef8b2d"); g.addColorStop(0.58, "#f59a3c"); g.addColorStop(1, "#b95515");
  shape(c, g, 12, badan);
  garisPotong(c, badan, () => {
    const v = c.createLinearGradient(0, -460, 0, -180); v.addColorStop(0, "rgba(90,30,0,.42)"); v.addColorStop(0.22, "rgba(90,30,0,0)"); v.addColorStop(0.75, "rgba(90,30,0,0)"); v.addColorStop(1, "rgba(90,30,0,.4)"); c.fillStyle = v; c.fillRect(-120, -480, 240, 320);
    c.strokeStyle = "rgba(110,45,10,.65)"; c.lineWidth = 5; c.beginPath(); c.moveTo(tn * 26, -440); c.quadraticCurveTo(tn * 34, -300, tn * 28, -190); c.stroke();
    c.fillStyle = "#fff1d6"; for (let i = 0; i < 4; i++) { c.beginPath(); c.arc(tn * 30 - 11, -385 + i * 46, 6, 0, 7); c.fill(); }
    // saku
    c.strokeRect(34 + tn * 12, -352, 40, 40); c.lineWidth = 4; c.beginPath(); c.moveTo(-84, -210); c.quadraticCurveTo(-50, -236, -30, -232); c.moveTo(82, -214); c.quadraticCurveTo(58, -238, 40, -236); c.stroke();
    // sabuk
    c.fillStyle = "#5c3820"; c.fillRect(-110, -214, 220, 24); c.fillStyle = "#e4b548"; c.fillRect(tn * 26 - 15, -216, 30, 27);
  });
  // sarung kotak-kotak di bahu
  const sr = () => { c.moveTo(-68, -436); c.quadraticCurveTo(-48, -462, -22, -458); c.quadraticCurveTo(40, -330, 92, -238); c.lineTo(50, -206); c.quadraticCurveTo(-10, -310, -68, -436); };
  shape(c, "#2f7a66", 9, sr);
  garisPotong(c, sr, () => { c.strokeStyle = "rgba(235,240,200,.55)"; c.lineWidth = 5; for (let i = -6; i < 9; i++) { c.beginPath(); c.moveTo(-90 + i * 22, -470); c.lineTo(20 + i * 22, -190); c.stroke(); } c.strokeStyle = "rgba(10,50,45,.5)"; for (let i = 0; i < 11; i++) { c.beginPath(); c.moveTo(-90, -440 + i * 27); c.lineTo(110, -490 + i * 27); c.stroke(); } });

  const lengan = (s: -1 | 1, h: [number, number]) => {
    const sx = s * 70, sy = -404, hx = sx + h[0], hy = sy + h[1], jarak = Math.hypot(h[0], h[1]), tekuk = Math.max(10, 190 - jarak) * 0.5;
    const mx = sx + h[0] / 2 + s * tekuk, my = sy + h[1] / 2 + (h[1] < 0 ? -6 : 14), a = Math.atan2(hy - my, hx - mx) - Math.PI / 2;
    limb2(c, "#e2a06a", 21, [sx, sy, mx, my, hx, hy]);
    // lengan baju sampai siku
    const q = 0.56, ax = (1 - q) * sx + q * mx, ay = (1 - q) * sy + q * my, ex = (1 - q) * ax + q * ((1 - q) * mx + q * hx), ey = (1 - q) * ay + q * ((1 - q) * my + q * hy);
    limb2(c, "#ee8a2c", 34, [sx, sy, ax, ay, ex, ey]); c.strokeStyle = "rgba(255,215,150,.5)"; c.lineWidth = 7; c.beginPath(); c.moveTo(sx - 6, sy - 3); c.quadraticCurveTo(ax - 7, ay - 4, ex - 6, ey - 4); c.stroke();
    tangan(c, hx, hy, a, s);
  };
  const depanMuka = (h: [number, number]) => h[1] < -60;
  if (!depanMuka(p.handL)) lengan(-1, p.handL); if (!depanMuka(p.handR)) lengan(1, p.handR);

  // kepala
  c.save(); c.translate(0, -462); c.rotate(p.kepala ?? 0); c.translate(0, 462);
  const kp = () => c.ellipse(0, -556, 122, 114, 0, 0, 7);
  for (const s of [-1, 1]) if (s * tn < 0.55) shape(c, "#dd9a63", 9, () => c.ellipse(s * 118 - tn * 16, -548, 20, 28, 0, 0, 7));
  const hg = c.createRadialGradient(-38, -600, 20, 0, -556, 134); hg.addColorStop(0, "#f8cb9b"); hg.addColorStop(0.62, "#ecb07a"); hg.addColorStop(0.88, "#d79460"); hg.addColorStop(1, "#c07c4b");
  shape(c, hg, 12, kp);
  const lx = tn * 40;
  garisPotong(c, kp, () => {
    // rambut samping + bayangan topi
    c.fillStyle = "#4b3a35"; c.beginPath(); c.ellipse(-126 + lx * 0.9 - (tn > 0 ? 0 : 10), -590, 40, 62, 0.15, 0, 7); c.fill(); c.beginPath(); c.ellipse(126 + lx * 0.9 + (tn < 0 ? 0 : 10), -590, 40, 62, -0.15, 0, 7); c.fill();
    if (p.hat !== false) { const v = c.createLinearGradient(0, -640, 0, -575); v.addColorStop(0, "rgba(70,25,10,.6)"); v.addColorStop(1, "rgba(70,25,10,0)"); c.fillStyle = v; c.fillRect(-130, -680, 260, 110); }
    c.fillStyle = "rgba(232,100,70,.3)"; for (const s of [-1, 1]) { c.beginPath(); c.ellipse(lx + s * 72, -516, 25, 15, 0, 0, 7); c.fill(); }
  });
  if (p.hat === false) { c.strokeStyle = "#4b3a35"; c.lineWidth = 7; for (const d of [-24, 0, 22]) { c.beginPath(); c.moveTo(d * 0.5, -664); c.quadraticCurveTo(d, -700, d * 1.9, -704); c.stroke(); } }
  const kaget = p.mouth === "teriak", bl = Math.min(1, Math.max(0, p.blink ?? 0)), lk = p.look ?? [tn, 0];
  for (const s of [-1, 1]) {
    const x = lx + s * 45, y = -566, rx = (kaget ? 36 : 29) * (1 - 0.16 * Math.max(0, s * tn)), ry = (kaget ? 40 : 31) * Math.max(0.06, 1 - bl);
    const mt = () => c.ellipse(x, y, rx, ry, 0, 0, 7);
    if (bl > 0.8) { c.beginPath(); c.moveTo(x - 27, y); c.quadraticCurveTo(x, y + 12, x + 27, y); c.lineWidth = 8; c.strokeStyle = INK; c.stroke(); }
    else {
      shape(c, "#fff", 7, mt);
      garisPotong(c, mt, () => {
        const ix = x + lk[0] * 13, iy = y + 2 + lk[1] * 12, ir = kaget ? 9 : 15; c.fillStyle = INK; c.beginPath(); c.arc(ix, iy, ir, 0, 7); c.fill(); c.fillStyle = "#fff"; c.beginPath(); c.arc(ix - ir * 0.35, iy - ir * 0.4, ir * 0.34, 0, 7); c.fill();
        if (!kaget) { c.fillStyle = "#dd9d68"; c.fillRect(x - 40, y - 60, 80, 60 - ry * 0.52); c.strokeStyle = INK; c.lineWidth = 6; c.beginPath(); c.moveTo(x - 40, y - ry * 0.52); c.lineTo(x + 40, y - ry * 0.52); c.stroke(); }
      });
    }
    const al = p.alis ?? 0, ay = kaget ? -626 : -612 - Math.max(0, -al) * 6; c.strokeStyle = "#3f302c"; c.lineWidth = 12; c.beginPath(); c.moveTo(x - s * 24, ay + al * 13); c.quadraticCurveTo(x, ay - 9, x + s * 28, ay - al * 7 + 3); c.stroke();
  }
  // mulut, hidung, kumis
  const m = p.mouth, mx = lx * 1.1;
  if (kaget) { shape(c, "#6e1622", 8, () => c.ellipse(mx, -478, 25, 27, 0, 0, 7)); garisPotong(c, () => c.ellipse(mx, -478, 22, 24, 0, 0, 7), () => { c.fillStyle = "#e4596a"; c.beginPath(); c.ellipse(mx, -458, 19, 13, 0, 0, 7); c.fill(); c.fillStyle = "#fff"; c.fillRect(mx - 24, -505, 48, 10); }); }
  else if (m === "bicara" || m === "senyum") { const h = m === "senyum" ? 25 : 14; const mm = () => { c.moveTo(mx - 34, -496); c.quadraticCurveTo(mx, -488, mx + 34, -496); c.quadraticCurveTo(mx + 20, -496 + h * 1.6, mx, -496 + h * 1.6); c.quadraticCurveTo(mx - 20, -496 + h * 1.6, mx - 34, -496); }; shape(c, "#6e1622", 7, mm); garisPotong(c, mm, () => { c.fillStyle = "#fff"; c.fillRect(mx - 40, -500, 80, 15); c.fillStyle = "#e4596a"; c.beginPath(); c.ellipse(mx, -494 + h * 1.6, 17, 9, 0, 0, 7); c.fill(); }); }
  else if (m === "cemas") { shape(c, "#fff", 6, () => c.roundRect(mx - 28, -497, 56, 20, 9)); c.lineWidth = 4; c.beginPath(); c.moveTo(mx - 27, -487); c.lineTo(mx + 27, -487); for (const d of [-14, 0, 14]) { c.moveTo(mx + d, -497); c.lineTo(mx + d, -478); } c.stroke(); }
  else { c.beginPath(); c.lineWidth = 8; c.strokeStyle = INK; c.moveTo(mx - 20, -482); c.quadraticCurveTo(mx, -488, mx + 20, -482); c.stroke(); }
  shape(c, "#453531", 6, () => { c.moveTo(mx, -520); c.quadraticCurveTo(mx + 26, -534, mx + 58, -500); c.quadraticCurveTo(mx + 28, -496, mx, -504); c.quadraticCurveTo(mx - 28, -496, mx - 58, -500); c.quadraticCurveTo(mx - 26, -534, mx, -520); });
  shape(c, "#e8a26b", 7, () => c.ellipse(mx + tn * 8, -536, 18, 15, 0, 0, 7)); c.fillStyle = "rgba(255,240,215,.6)"; c.beginPath(); c.ellipse(mx + tn * 8 - 6, -541, 6, 4, 0, 0, 7); c.fill();
  if (p.hat !== false) { const [dy, rt] = p.topi ?? [0, 0]; c.save(); c.translate(0, -626 - dy); c.rotate(rt); caping(c, tn * 10, 0, 1); c.restore(); }
  c.restore();
  if (depanMuka(p.handL)) lengan(-1, p.handL); if (depanMuka(p.handR)) lengan(1, p.handR);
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
