// Gambar 2D: garis tepi tebal gelap, warna rata + satu bayangan lembut.
import { Draw, rng, textureOf, canvasOf, H } from "./engine";

const INK = "#2a1d24";
type C = CanvasRenderingContext2D;
const shape = (c: C, fill: string | CanvasGradient, lw: number, path: () => void) => {
  c.beginPath(); path(); c.fillStyle = fill; c.fill();
  c.lineWidth = lw; c.strokeStyle = INK; c.lineJoin = "round"; c.lineCap = "round"; c.stroke();
};
/** tungkai = garis tinta tebal + garis warna di atasnya */
const limb = (c: C, col: string, w: number, p: number[]) => {
  const go = (s: string, lw: number) => {
    c.beginPath(); c.moveTo(p[0], p[1]); c.quadraticCurveTo(p[2], p[3], p[4], p[5]);
    c.strokeStyle = s; c.lineWidth = lw; c.lineCap = "round"; c.stroke();
  };
  go(INK, w + 13); go(col, w);
};

export type Pose = {
  mouth: "datar" | "senyum" | "teriak" | "bicara";
  blink?: boolean;
  /** tangan kiri/kanan relatif bahu, piksel */
  handL: [number, number];
  handR: [number, number];
  lean?: number; breath?: number; look?: number; sit?: boolean; hat?: boolean;
};

/** Pak Tani: kanvas 640x900, kaki di dasar */
export const petani = (p: Pose): Draw => (c) => {
  const b = (p.breath ?? 0) * 6;
  c.translate(320, 884);
  if (p.sit) { limb(c, "#3c4a5c", 34, [-6, -210, 110, -250, 100, -120]); }
  else {
    limb(c, "#3c4a5c", 32, [-38, -200, -44, -110, -42, -22]);
    limb(c, "#3c4a5c", 32, [38, -200, 44, -110, 42, -22]);
    for (const x of [-52, 52]) shape(c, "#7a4a2c", 9, () => c.ellipse(x, -14, 34, 15, 0, 0, 7));
  }
  c.rotate(p.lean ?? 0);
  c.translate(0, -b);
  const g = c.createLinearGradient(-100, 0, 100, 0);
  g.addColorStop(0, "#ef8a2b"); g.addColorStop(0.6, "#ef8a2b"); g.addColorStop(1, "#c4631a");
  shape(c, g, 12, () => {
    c.moveTo(-92, -190); c.quadraticCurveTo(-104, -300, -66, -440);
    c.quadraticCurveTo(0, -480, 66, -440); c.quadraticCurveTo(104, -300, 92, -190);
    c.quadraticCurveTo(0, -160, -92, -190);
  });
  // sarung di bahu
  shape(c, "#3a7f6b", 9, () => { c.moveTo(-66, -440); c.lineTo(-28, -458); c.lineTo(84, -232); c.lineTo(46, -204); c.closePath(); });
  // kepala
  const hg = c.createRadialGradient(-30, -590, 30, 0, -560, 150);
  hg.addColorStop(0, "#f3bf8c"); hg.addColorStop(0.7, "#e9ac74"); hg.addColorStop(1, "#cf8a55");
  shape(c, hg, 12, () => c.ellipse(0, -556, 124, 116, 0, 0, 7));
  const lx = (p.look ?? 0) * 16;
  for (const s of [-1, 1]) {
    const x = lx + s * 44;
    if (p.blink) { c.beginPath(); c.moveTo(x - 24, -566); c.lineTo(x + 24, -566); c.lineWidth = 9; c.strokeStyle = INK; c.stroke(); }
    else {
      const r = p.mouth === "teriak" ? 36 : 27;
      shape(c, "#fff", 7, () => c.arc(x, -566, r, 0, 7));
      c.beginPath(); c.arc(x + (p.look ?? 0) * 11, -564, p.mouth === "teriak" ? 8 : 12, 0, 7); c.fillStyle = INK; c.fill();
    }
  }
  // kumis
  c.beginPath(); c.moveTo(lx - 46, -506); c.quadraticCurveTo(lx, -546, lx + 46, -506); c.lineWidth = 17; c.strokeStyle = "#4a3a36"; c.lineCap = "round"; c.stroke();
  if (p.mouth === "teriak") shape(c, "#8b2330", 7, () => c.ellipse(lx, -478, 25, 27, 0, 0, 7));
  else if (p.mouth === "bicara") shape(c, "#8b2330", 7, () => c.ellipse(lx, -488, 22, 11, 0, 0, 7));
  else { c.beginPath(); c.lineWidth = 8; c.strokeStyle = INK;
    if (p.mouth === "senyum") c.arc(lx, -512, 34, 0.5, 2.64); else { c.moveTo(lx - 20, -484); c.lineTo(lx + 20, -484); } c.stroke(); }
  if (p.hat !== false) caping(c, 0, -622, 1);
  // lengan paling atas supaya bisa menutupi muka
  for (const [s, h] of [[-1, p.handL], [1, p.handR]] as const) {
    const sx = s * 72, sy = -408;
    const ex = sx + h[0] / 2 + s * 34, ey = sy + h[1] / 2 + 26;
    limb(c, "#ef8a2b", 28, [sx, sy, ex, ey, sx + h[0], sy + h[1]]);
    shape(c, "#e9ac74", 9, () => c.arc(sx + h[0], sy + h[1], 23, 0, 7));
  }
};

export const caping = (c: C, x: number, y: number, k: number) => {
  c.save(); c.translate(x, y); c.scale(k, k);
  const g = c.createLinearGradient(-160, 0, 160, 0);
  g.addColorStop(0, "#f0cf80"); g.addColorStop(1, "#c08f3f");
  shape(c, g, 11, () => { c.moveTo(-182, 24); c.quadraticCurveTo(-70, -50, 0, -122); c.quadraticCurveTo(70, -50, 182, 24); c.quadraticCurveTo(0, 62, -182, 24); });
  c.strokeStyle = "rgba(110,70,20,.5)"; c.lineWidth = 4;
  for (const s of [-110, -50, 10, 70]) { c.beginPath(); c.moveTo(0, -108); c.lineTo(s * 1.15, 34); c.stroke(); }
  c.restore();
};

/** Ayam: lelucon berulang. 400x420 */
export const ayam = (o: { peck?: number; blink?: boolean; hat?: boolean; flap?: number }): Draw => (c) => {
  c.translate(190, 408);
  limb(c, "#e79a2a", 9, [-20, -100, -26, -50, -18, -8]); limb(c, "#e79a2a", 9, [24, -100, 18, -50, 26, -8]);
  shape(c, "#8d3b1e", 9, () => { c.moveTo(-84, -170); c.quadraticCurveTo(-190, -290, -150, -140); c.quadraticCurveTo(-130, -90, -60, -100); });
  shape(c, "#fff4e0", 10, () => c.ellipse(0, -140, 104, 70, -0.12, 0, 7));
  shape(c, "#ecd7b6", 8, () => c.ellipse(-16, -140 - (o.flap ?? 0) * 34, 54, 33, -0.2 - (o.flap ?? 0) * 0.6, 0, 7));
  c.save(); c.translate(74, -176); c.rotate((o.peck ?? 0) * 1.5);
  shape(c, "#fff4e0", 10, () => { c.moveTo(-32, 20); c.lineTo(-18, -80); c.quadraticCurveTo(20, -132, 52, -80); c.lineTo(28, 26); });
  if (!o.hat) shape(c, "#e0352f", 8, () => { c.moveTo(-10, -98); c.lineTo(-8, -140); c.lineTo(12, -118); c.lineTo(28, -146); c.lineTo(38, -100); });
  shape(c, "#f6a821", 7, () => { c.moveTo(48, -86); c.lineTo(98, -66); c.lineTo(48, -54); c.closePath(); });
  shape(c, "#e0352f", 6, () => c.ellipse(46, -38, 10, 17, 0, 0, 7));
  if (o.blink) { c.beginPath(); c.moveTo(10, -78); c.lineTo(38, -78); c.lineWidth = 7; c.strokeStyle = INK; c.stroke(); }
  else { shape(c, "#fff", 6, () => c.arc(24, -78, 19, 0, 7)); c.beginPath(); c.arc(30, -78, 7, 0, 7); c.fillStyle = INK; c.fill(); }
  if (o.hat) caping(c, 16, -108, 0.55);
  c.restore();
};

/** Motor bebek dari samping. 900x560, menghadap kanan */
export const motor: Draw = (c) => {
  c.translate(450, 548);
  for (const x of [-255, 255]) {
    shape(c, "#2b2b31", 10, () => c.arc(x, -104, 98, 0, 7));
    shape(c, "#aeb6bf", 7, () => c.arc(x, -104, 58, 0, 7));
    shape(c, "#5b636d", 6, () => c.arc(x, -104, 17, 0, 7));
  }
  limb(c, "#99a2ac", 18, [255, -104, 215, -240, 178, -380]);
  limb(c, "#99a2ac", 18, [-255, -104, -120, -120, 10, -130]);
  shape(c, "#c8232c", 11, () => { c.moveTo(-330, -270); c.quadraticCurveTo(-210, -300, -70, -230); c.lineTo(60, -190); c.quadraticCurveTo(110, -300, 160, -380); c.lineTo(214, -366); c.quadraticCurveTo(204, -190, 116, -110); c.lineTo(-110, -118); c.quadraticCurveTo(-170, -210, -330, -230); c.closePath(); });
  shape(c, "#26262c", 9, () => { c.moveTo(-318, -274); c.quadraticCurveTo(-190, -340, -40, -262); c.lineTo(-52, -232); c.quadraticCurveTo(-190, -288, -318, -250); c.closePath(); });
  shape(c, "#fff3c0", 9, () => c.ellipse(214, -350, 27, 33, 0.2, 0, 7));
  limb(c, "#26262c", 14, [184, -392, 160, -430, 118, -424]);
};

/** Karung panen 300x250 */
export const karung: Draw = (c) => {
  c.translate(150, 236);
  const g = c.createLinearGradient(0, -200, 0, 0); g.addColorStop(0, "#efd9ab"); g.addColorStop(1, "#c49b5c");
  shape(c, g, 11, () => { c.moveTo(-122, -14); c.quadraticCurveTo(-146, -110, -98, -176); c.quadraticCurveTo(0, -196, 98, -176); c.quadraticCurveTo(146, -110, 122, -14); c.quadraticCurveTo(0, 12, -122, -14); });
  shape(c, "#d9b978", 9, () => { c.moveTo(-98, -176); c.lineTo(-120, -214); c.quadraticCurveTo(0, -190, 120, -214); c.lineTo(98, -176); c.quadraticCurveTo(0, -196, -98, -176); });
  c.fillStyle = "#3d7a3f"; c.font = "46px 'Archivo Black', sans-serif"; c.textAlign = "center"; c.fillText("PADI", 0, -76);
};

export const seru: Draw = (c) => {
  c.translate(75, 0);
  shape(c, "#ee2b2b", 14, () => { c.moveTo(-34, 24); c.lineTo(34, 24); c.lineTo(19, 170); c.lineTo(-19, 170); c.closePath(); });
  shape(c, "#ee2b2b", 14, () => c.arc(0, 216, 23, 0, 7));
};

// ---------- tekstur dunia ----------
export const tanah = () => {
  const t = textureOf(1024, 1024, (c, w, h) => {
    const r = rng(7);
    c.fillStyle = "#c07f4c"; c.fillRect(0, 0, w, h);
    for (let i = 0; i < 900; i++) {
      const x = r() * w, y = r() * h, s = 14 + r() * 90;
      const g = c.createRadialGradient(x, y, 0, x, y, s);
      const col = r() > 0.5 ? "222,160,104" : "146,86,48";
      g.addColorStop(0, `rgba(${col},.2)`); g.addColorStop(1, `rgba(${col},0)`);
      c.fillStyle = g; c.fillRect(x - s, y - s, s * 2, s * 2);
    }
    for (let i = 0; i < 60; i++) {
      let x = r() * w, y = r() * h, a = r() * 7; const pts: number[][] = [[x, y]];
      for (let j = 0; j < 12; j++) { a += (r() - 0.5) * 1.3; x += Math.cos(a) * 20; y += Math.sin(a) * 20; pts.push([x, y]); }
      for (const [o, s, lw] of [[2, "rgba(240,190,140,.35)", 3], [0, "rgba(84,42,22,.55)", 2.6]] as const) {
        c.beginPath(); pts.forEach((p, k) => c[k ? "lineTo" : "moveTo"](p[0] + o, p[1] + o)); c.strokeStyle = s; c.lineWidth = lw; c.stroke();
      }
    }
    for (let i = 0; i < 1600; i++) { c.fillStyle = r() > 0.5 ? "rgba(90,45,25,.4)" : "rgba(245,205,160,.4)"; c.fillRect(r() * w, r() * h, 1 + r() * 3, 1 + r() * 3); }
  });
  t.wrapS = t.wrapT = 1002; // MirroredRepeat: sambungan ubin tidak kelihatan
  t.repeat.set(24, 24);
  return t;
};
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
export const padi = (seed: number) => textureOf(1024, 256, (c, w, h) => rumpun(c, w, h, seed, 420, "#e0ab3c", "#8a6a24"));

export const awan = (seed: number, col: string, shade: string) => textureOf(512, 300, (c) => {
  const r = rng(seed); const p: number[][] = [];
  for (let i = 0; i < 16; i++) { const x = 90 + r() * 330; p.push([x, 210 - r() * 110 * (1 - Math.abs(x - 256) / 210), 30 + r() * 38]); }
  for (const [dy, s] of [[12, shade], [-6, col]] as const) for (const [x, y, rad] of p) { c.beginPath(); c.arc(x, y + dy, rad, 0, 7); c.fillStyle = s; c.fill(); }
});
export const bukit = (seed: number, col: string) => textureOf(1024, 256, (c, w, h) => {
  const r = rng(seed), a = r() * 7, b = r() * 7;
  c.beginPath(); c.moveTo(0, h);
  for (let x = 0; x <= w; x += 8) {
    const gunung = seed === 1 ? Math.max(0, 150 - Math.abs(x - 640) * 0.62) : 0;
    c.lineTo(x, h - Math.max(gunung, 58 + 24 * Math.sin(x / 90 + a) + 12 * Math.sin(x / 37 + b)));
  }
  c.lineTo(w, h); c.fillStyle = col; c.fill();
});
export const kelapa = (seed: number) => textureOf(512, 768, (c) => {
  const r = rng(seed), k = r() * 60 - 30;
  c.beginPath(); c.moveTo(256, 768); c.quadraticCurveTo(230 + k, 480, 256 + k, 220); c.lineWidth = 30; c.strokeStyle = "#6e4a32"; c.stroke();
  c.lineWidth = 12; c.strokeStyle = "#94694a"; c.stroke();
  for (let i = 0; i < 11; i++) {
    const a = -Math.PI * (i / 10) * 1.16 + 0.25, L = 180 + r() * 40, x0 = 256 + k, y0 = 220;
    const x1 = x0 + Math.cos(a) * L, y1 = y0 + Math.sin(a) * L * 0.62 + 70, mx = x0 + Math.cos(a) * L * 0.6, my = y0 + Math.sin(a) * L - 10;
    for (let q = 0; q <= 1; q += 0.035) {
      const x = (1 - q) ** 2 * x0 + 2 * q * (1 - q) * mx + q * q * x1, y = (1 - q) ** 2 * y0 + 2 * q * (1 - q) * my + q * q * y1;
      c.beginPath(); c.moveTo(x, y); c.lineTo(x + Math.cos(a) * 16 - 4, y + 44 * (1 - q * 0.6)); c.lineWidth = 8; c.strokeStyle = i % 2 ? "#3f7d3a" : "#2f632f"; c.stroke();
    }
  }
  for (const dx of [-16, 14]) { c.beginPath(); c.arc(256 + k + dx, 242, 16, 0, 7); c.fillStyle = "#9a6a30"; c.fill(); }
});
export const bunga = textureOf.bind(null, 128, 256, (c: C) => {
  c.strokeStyle = "#4f7f35"; c.lineWidth = 8; c.beginPath(); c.moveTo(64, 256); c.quadraticCurveTo(50, 160, 64, 70); c.stroke();
  c.fillStyle = "#f04438"; for (let i = 0; i < 6; i++) { c.beginPath(); c.arc(64 + Math.cos(i) * 24, 58 + Math.sin(i) * 20, 22, 0, 7); c.fill(); }
  c.fillStyle = "#ffd24d"; c.beginPath(); c.arc(64, 58, 13, 0, 7); c.fill();
});
export const debu = () => textureOf(128, 128, (c) => {
  const g = c.createRadialGradient(64, 64, 4, 64, 64, 62); g.addColorStop(0, "rgba(240,205,160,.85)"); g.addColorStop(1, "rgba(240,205,160,0)");
  c.fillStyle = g; c.fillRect(0, 0, 128, 128);
});
/** Benda penyapu: seikat padi, blur gerak horizontal dengan menumpuk salinan */
export const penyapuPadi = () => {
  const src = canvasOf(560, H, (c) => { for (let y = 0; y < 16; y++) { c.save(); c.translate(0, y * 130 - 160); rumpun(c, 560, 420, 40 + y, 420, "#f0bd4a", "#8f5f20"); c.restore(); } });
  return canvasOf(760, H, (c) => { for (let i = 0; i < 24; i++) { c.globalAlpha = 1 / (i + 1); c.drawImage(src, 40 + i * 5, 0); }
    // kedua tepi dilembutkan supaya terbaca sebagai blur gerak
    c.globalAlpha = 1; c.globalCompositeOperation = "destination-in";
    const g = c.createLinearGradient(40, 0, 720, 0); g.addColorStop(0, "rgba(0,0,0,0)"); g.addColorStop(0.16, "#000"); g.addColorStop(0.84, "#000"); g.addColorStop(1, "rgba(0,0,0,0)");
    c.fillStyle = g; c.fillRect(0, 0, 760, H); });
};
