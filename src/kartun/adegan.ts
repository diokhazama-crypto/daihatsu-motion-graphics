// Demo dua adegan. Tiap adegan: buat set sekali, lalu update(t) menghitung segalanya dari t.
import { Stage, SIANG, SENJA, clamp, ease, lerp, pop } from "./engine";
import { buatDunia, buatPikap } from "./dunia";
import * as D from "./draw";
import cerita from "./cerita.json";

const Q = cerita.cues;
const kedip = (t: number, off = 0) => (t + off) % 2.3 < 0.1;
const bicara = (t: number) => Math.floor(t * 9) % 2 === 0;
const lerp2 = (a: [number, number], b: [number, number], k: number): [number, number] => [lerp(a[0], b[0], k), lerp(a[1], b[1], k)];

/** Adegan 1: muatan motor tumpah */
export const adeganMotor = (): Stage => {
  const w = buatDunia(SIANG, 1);
  const motor = w.papanKarakter(2.0, 1.244, 900, 560).paint(D.motor);
  const pak = w.papanKarakter(1.18, 1.66, 640, 900);
  const ayam = w.papanKarakter(0.62, 0.65, 400, 420);
  const seru = w.papanKarakter(0.2, 0.33, 150, 250).paint(D.seru);
  const karung = Array.from({ length: 5 }, () => w.papanKarakter(0.68, 0.57, 300, 250).paint(D.karung));
  const debu = karung.map((_, i) => w.debu([-0.75, -1.25, -0.3, -1.0, -1.45][i], 0, 0.55 + i * 0.06, 4));
  return {
    scene: w.scene, faceCamera: w.faceCamera,
    update: (t) => {
      w.awan(t);
      const goyang = ease(t, Q.goyang, 0.9) * (t < Q.jatuh ? 1 : 0);
      const getar = Math.sin(t * 21) * 0.006;
      motor.at(0.05, 0, 0, getar * 0.6 + goyang * Math.sin(t * 9) * 0.025);
      const kaget = pop(t, Q.kaget, 0.22), pasrah = ease(t, Q.pasrah, 0.18);
      pak.paint(D.petani({
        mouth: t > Q.pasrah ? "datar" : t > Q.kaget ? "teriak" : t > Q.goyang ? "datar" : "senyum",
        blink: kedip(t, 0.6) || (t > Q.pasrah + 0.25 && t < Q.pasrah + 0.38),
        handL: lerp2(lerp2([128, 96], [-26, -190], kaget), [-36, 170], pasrah), handR: lerp2(lerp2([96, 74], [26, -190], kaget), [36, 170], pasrah),
        breath: Math.sin(t * 5), look: t > Q.jatuh ? -1 : t > Q.goyang ? lerp(1, -1, ease(t, Q.goyang + 0.3, 0.15)) : 1, sit: true, lean: goyang * Math.sin(t * 9 + 1) * 0.06,
      })).at(0.12, 0.13, 0.04, 0, 1, 1 + 0.07 * Math.sin(clamp((t - Q.kaget) / 0.3) * Math.PI));
      karung.forEach((k, i) => {
        const miring = goyang * Math.sin(t * 9 - i * 0.35) * 0.035 * i;
        const x0 = -0.64 + (i % 2) * 0.06 + miring * 2, y0 = 0.6 + i * 0.37;
        const td = Math.max(0, t - Q.jatuh - (4 - i) * 0.07);
        const tj = 0.2 + Math.sqrt((2 * y0) / 9); // lama jatuh
        const p = clamp(td / tj);
        const lantai = i > 2 ? 0.0 : 0;
        const pant = Math.abs(Math.sin(clamp((td - tj) / 0.32) * Math.PI)) * 0.13;
        const xt = [-0.75, -1.25, -0.3, -1.0, -1.45][i];
        k.at(lerp(x0, xt, p), lerp(y0, lantai, p * p) + pant, lerp(-0.03 - i * 0.03, 0.5 + i * 0.06, p), miring * 1.6 + p * (i % 2 ? -0.22 : 0.26), 1 + (pant > 0 ? 0.06 : 0), 1 - (pant > 0 ? 0.08 : 0));
        debu[i](td - tj);
      });
      const sr = pop(t, Q.kaget, 0.2) * (1 - ease(t, Q.pasrah, 0.12));
      seru.at(0.14, 1.72, 0.08, 0, Math.max(sr, 0.001), Math.max(sr, 0.001)); seru.mesh.visible = sr > 0.02;
      const loncat = Math.abs(Math.sin(clamp((t - Q.jatuh - 0.5) / 0.45) * Math.PI));
      ayam.paint(D.ayam({ peck: t < 3.6 ? Math.max(0, Math.sin(t * 6)) * (Math.sin(t * 1.4) > 0 ? 1 : 0) : 0, blink: kedip(t), flap: loncat })).at(1.02, loncat * 0.4, 0.75, 0, -1, 1);
      // kamera: dorong masuk + mengitar pelan sepanjang adegan, tidak pernah diam
      const k = ease(t, 0, 4.2), a = lerp(-0.26, 0.12, t / 5.9), d = lerp(8.2, 6.9, k);
      return { pos: [Math.sin(a) * d, lerp(1.0, 1.45, k), Math.cos(a) * d], look: [lerp(0, -0.12, k), 0.75, 0], focus: d };
    },
  };
};

/** Adegan 2: Gran Max datang, semua muat */
export const adeganPikap = (): Stage => {
  const w = buatDunia(SENJA, 4);
  const pik = buatPikap(); w.scene.add(pik.g);
  const pak = w.papanKarakter(1.18, 1.66, 640, 900);
  const ayam = w.papanKarakter(0.62, 0.65, 400, 420);
  const karung = Q.muat.map(() => w.papanKarakter(0.68, 0.57, 300, 250).paint(D.karung));
  const debuRem = [w.debu(-1.1, 0, 0.6, 9), w.debu(0.9, 0, 0.6, 9)];
  const rot = -0.42;
  return {
    scene: w.scene, faceCamera: w.faceCamera,
    update: (t) => {
      w.awan(t);
      // masuk cepat, rem, bodi mengangguk
      const m = clamp((t - 5.75) / (Q.rem - 5.75)), jalan = 1 - (1 - m) ** 3;
      const x = lerp(-7.5, -0.28, jalan), z = lerp(-2.0, -0.35, jalan);
      const tr = t - Q.rem, pegas = tr > 0 ? Math.exp(-tr * 5) * Math.sin(tr * 17) : 0;
      const beban = Q.muat.reduce((s, q) => { const u = t - q - 0.3; return s + (u > 0 ? Math.exp(-u * 8) * Math.sin(u * 24) : 0); }, 0);
      pik.g.position.set(x, 0, z); pik.g.rotation.y = rot;
      pik.bodi.rotation.z = -pegas * 0.06 + beban * 0.02;
      pik.bodi.position.y = -beban * 0.045 + (m < 1 ? Math.sin(t * 30) * 0.012 : Math.sin(t * 45) * 0.003);
      pik.roda.forEach((r) => (r.rotation.z = -(x + 7.5) / 0.31));
      debuRem.forEach((d) => d(tr + 0.12));
      Q.muat.forEach((q, i) => {
        const p = clamp((t - q) / 0.3), u = t - q - 0.3, sq = u > 0 ? Math.exp(-u * 9) * Math.cos(u * 26) : 0;
        const lx = [-1.35, -0.72, -0.12, -0.72][i], ly = [0.72, 0.72, 0.72, 1.17][i], lz = 0.1;
        const wx = Math.cos(rot) * lx + Math.sin(rot) * lz + x, wz = -Math.sin(rot) * lx + Math.cos(rot) * lz + z;
        karung[i].at(wx, lerp(4.2, ly, p * p) - beban * 0.045, wz + i * 0.01, (1 - p) * 0.5, 1 + sq * 0.13, 1 - sq * 0.16);
        karung[i].mesh.visible = t > q;
      });
      const sen = pop(t, Q.senang, 0.25), ayun = Math.sin(t * 13) * 16 * clamp(sen);
      const lompat = t > Q.senang ? Math.abs(Math.sin((t - Q.senang) * 7)) * 0.1 * (1 - ease(t, Q.topi - 0.2, 0.2)) : 0;
      const lihat = t < 6.4 ? -1 : t < Q.muat[0] ? -0.6 : t < Q.topi ? 0 : 1;
      const xp = lerp(1.4, 1.12, ease(t, 7.2, 0.5));
      pak.paint(D.petani({
        mouth: t < Q.rem ? "datar" : t < Q.senang ? (bicara(t) ? "bicara" : "senyum") : "senyum",
        blink: kedip(t, 0.2), handL: lerp2([-34, 170], [-70 + ayun, -210], sen), handR: lerp2([34, 170], [70 + ayun, -210], sen),
        breath: Math.sin(t * 5), look: lihat, lean: Math.sin(t * 3) * 0.015, hat: t < Q.topi,
      })).at(xp, lompat, 1.05, 0, 1, 1);
      const tp = pop(t, Q.topi, 0.25);
      ayam.paint(D.ayam({ blink: kedip(t, 1), hat: t > Q.topi, flap: 0, peck: t < 9 ? Math.max(0, Math.sin(t * 7)) * 0.8 : 0 })).at(-0.1, 0, 1.6, 0, 1, 1 + 0.18 * Math.sin(clamp(tp) * Math.PI));
      const k = ease(t, 5.6, 1.9), k2 = ease(t, 9.4, 2.2), a = lerp(0.3, 0.08, (t - 5.6) / 6.6), d = lerp(lerp(10.2, 9.4, k), 8.9, k2);
      return { pos: [Math.sin(a) * d + 0.1, lerp(0.9, 1.5, k), Math.cos(a) * d], look: [0.1, 0.8, 0], focus: d - 0.6 };
    },
  };
};
