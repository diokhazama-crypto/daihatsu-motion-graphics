// Demo dua adegan. Tiap adegan: buat set sekali, lalu update(t) menghitung segalanya dari t.
import { Stage, SIANG, SENJA, clamp, ease, lerp, pop } from "./engine";
import { buatDunia, buatMotor, buatPikap, karung3D } from "./dunia";
import * as D from "./draw";
import cerita from "./cerita.json";

const Q = cerita.cues;
type P2 = [number, number];
/** kedipan halus 0..1..0 tiap ~2,3 dtk */
const kedip = (t: number, off = 0) => { const u = (t + off) % 2.3; return u < 0.16 ? Math.sin((u / 0.16) * Math.PI) : 0; };
const campur = (a: P2, b: P2, k: number): P2 => [lerp(a[0], b[0], k), lerp(a[1], b[1], k)];
/** pegas teredam mulai t0: amplitudo 1 */
const pegas = (t: number, t0: number, f = 17, r = 5) => (t > t0 ? Math.exp(-(t - t0) * r) * Math.sin((t - t0) * f) : 0);
/** tonjolan 0..1..0 */
const tonjol = (t: number, t0: number, d: number) => Math.sin(clamp((t - t0) / d) * Math.PI);

/** Adegan 1: motor datang ngebut, ngerem, muatan tumpah */
export const adeganMotor = (): Stage => {
  const w = buatDunia(SIANG, 1, { x0: -13, x1: 5, saung: 2.6 });
  const mt = buatMotor(); w.scene.add(mt.g);
  const pak = w.papanKarakter(1.18, 1.66, 960, 1350), ayam = w.papanKarakter(0.62, 0.65, 600, 630), seru = w.papanKarakter(0.2, 0.33, 150, 250).paint(D.seru);
  const N = 6, karung = Array.from({ length: N }, (_, i) => { const k = karung3D(i + 1); w.scene.add(k); return k; });
  const xt = [-0.95, -1.35, -0.55, -1.12, -0.75], zt = [0.55, 0.12, 0.85, 0.95, 0.5], yt = [0, 0, 0, 0, 0.27];
  const dbKarung = xt.map((x, i) => w.debu(x, 0.05, zt[i], 4, 0.9)), dbRem = [w.debu(-0.6, 0, 0.15, 8), w.debu(-0.9, 0, 0.3, 6, 1.3)];
  const jejak = Array.from({ length: 9 }, (_, i) => ({ u: 0.18 + i * 0.24, f: w.debu(0, 0, 0.1 + i * 0.01, 3, 0.8) }));
  const bMotor = w.blob(2.3, 0.75), bAyam = w.blob(0.6, 0.3), bK = xt.map(() => w.blob(0.95, 0.65));
  const posX = (t: number) => { const k = clamp(t / (Q.rem1 + 0.25)); return lerp(-9.2, 0, 1 - Math.pow(1 - k, 1.65)); };
  return {
    scene: w.scene, env: w.env, faceCamera: w.faceCamera,
    update: (t) => {
      w.hidup(t);
      const x = posX(t), jalan = 1 - ease(t, Q.rem1 - 0.1, 0.35), rem = -pegas(t, Q.rem1 + 0.05, 13, 4.5);
      const benjol = jalan * (Math.sin(t * 19) * 0.013 + Math.sin(t * 31) * 0.008), idle = Math.sin(t * 60) * 0.002;
      const goy = ease(t, Q.goyang, 0.5) * (t < Q.jatuh ? 1 : 0), ay = Math.sin((t - Q.goyang) * 7.5) * goy;
      mt.g.position.set(x, 0, 0); mt.g.rotation.y = -0.14; mt.bodi.position.y = benjol + idle; mt.bodi.rotation.z = rem * 0.07 + benjol * 0.5 + ay * 0.012;
      mt.roda.forEach((r) => (r.rotation.z = -x / 0.3)); bMotor(x, 0.02);
      dbRem.forEach((d) => d(t - Q.rem1 + 0.1)); jejak.forEach((j) => j.f(t - j.u, posX(j.u) - 0.75));

      const kaget = pop(t, Q.kaget, 0.2), pas = ease(t, Q.pasrah, 0.2), tk = t - Q.terakhir - 0.3, gepeng = tk > 0 ? Math.exp(-tk * 7) * Math.cos(tk * 24) : 0;
      const toleh = t < 1.1 ? 0.55 : t < Q.goyang + 0.25 ? lerp(0.55, 0.15, ease(t, 1.1, 0.2)) : t < Q.kaget ? lerp(0.15, -0.75, ease(t, Q.goyang + 0.25, 0.18)) : lerp(-0.75, 0, pas);
      const duduk: P2 = [126 + benjol * 300, -58];
      pak.paint(D.petani({
        mouth: t > Q.pasrah ? "datar" : t > Q.kaget ? "teriak" : t > Q.goyang + 0.2 ? "cemas" : "senyum",
        blink: t > Q.terakhir + 0.28 ? 1 - ease(t, Q.terakhir + 0.42, 0.12) * 0.62 + kedip(t, 0.6) : Math.max(kedip(t, 0.6), pas * 0.35),
        handL: campur(campur([236, -46], [-44, -150], kaget), [-44, 160], pas), handR: campur(campur(duduk, [44, -150], kaget), [44, 160], pas),
        breath: Math.sin(t * 4.5), turn: toleh, look: t > Q.pasrah ? [0, 0] : [toleh, t > Q.goyang && t < Q.kaget ? -0.5 : 0], alis: t > Q.pasrah ? 0 : t > Q.goyang + 0.2 ? -1 : 0.3,
        sit: true, genggam: 1 - clamp(kaget), lean: jalan * 0.07 - rem * 0.12 + ay * 0.05, kepala: -rem * 0.1 + ay * 0.06 + pegas(t, Q.kaget, 40, 7) * 0.05, topi: [Math.abs(benjol) * 420 + tonjol(t, Q.kaget - 0.03, 0.3) * 46, jalan * -0.06 + Math.sin(t * 17) * 0.02 * jalan],
      })).at(x + 0.02, 0.17 + benjol, 0.06, 0, 1 + gepeng * 0.1, 1 + 0.07 * tonjol(t, Q.kaget, 0.28) - tonjol(t, Q.kaget - 0.12, 0.12) * 0.06 - gepeng * 0.13);

      karung.forEach((k, i) => {
        const ayun = (ay * 0.032 - rem * 0.045 + benjol * 0.6) * i, x0 = x - 0.62 + (i % 2 ? 0.045 : -0.03) - ayun * 1.7, y0 = 0.81 + i * 0.285 + benjol * (1 + i * 0.35);
        if (i < N - 1) {
          const td = Math.max(0, t - Q.jatuh - (N - 2 - i) * 0.06), tj = 0.16 + Math.sqrt((2 * Math.max(0.2, y0 - yt[i])) / 9.5), p = clamp(td / tj), pt = td - tj, pant = pt > 0 ? Math.abs(Math.sin(clamp(pt / 0.3) * Math.PI)) * 0.1 : 0, sq = pt > 0 ? Math.exp(-pt * 9) * Math.cos(pt * 26) : 0;
          k.position.set(lerp(x0, xt[i], p), lerp(y0, yt[i], p * p) + pant, lerp(0, zt[i], p)); k.rotation.set(p * (i % 2 ? 0.12 : -0.1), (i % 2 ? 0.07 : -0.05) + p * (i % 2 ? -0.4 : 0.5), ayun * 1.3 + Math.sin(p * Math.PI) * (i % 2 ? 0.7 : 0.45) + p * (i % 2 ? -0.08 : 0.06)); k.scale.set(1 + sq * 0.1, 1 - sq * 0.17, 1 + sq * 0.1);
          dbKarung[i](pt); bK[i](xt[i], zt[i], p > 0.6 && yt[i] === 0 ? (p - 0.6) * 2.5 : 0);
        } else {
          // karung terakhir: terpental ke atas layar, lalu jatuh tepat di kepala setelah hening
          const nk = clamp((t - Q.jatuh) / 0.45), jt = clamp((t - Q.terakhir) / 0.3), diam = jt >= 1;
          if (t < Q.jatuh) { k.position.set(x0, y0, 0); k.rotation.set(0, 0.07, ayun * 1.3); }
          else if (t < Q.terakhir) { k.position.set(lerp(x0, 0.0, nk), y0 + nk * 3.4 - nk * nk * 0.6, 0.05); k.rotation.z = nk * 4; }
          else { k.position.set(0.02, lerp(5, 1.58, jt * jt) - (diam ? gepeng * 0.17 : 0), 0.1); k.rotation.set(0.05, 0.1, (1 - jt) * 0.5 + (diam ? 0.05 + pegas(t, Q.terakhir + 0.3, 14, 5) * 0.1 : 0)); }
          k.scale.set(1 + (diam ? gepeng * 0.12 : 0), 1 - (diam ? gepeng * 0.2 : 0), 1);
        }
      });
      const sr = pop(t, Q.kaget, 0.2) * (1 - ease(t, Q.pasrah - 0.05, 0.12)); seru.at(0.04, 1.95, 0.08, Math.sin(t * 30) * 0.05, Math.max(sr, 0.001), Math.max(sr, 0.001)); seru.mesh.visible = sr > 0.02;

      // ayam: menghindar saat motor datang, lompat saat karung jatuh, lalu menatap penonton
      const kabur = ease(t, 1.75, 0.6), lc = tonjol(t, Q.jatuh + 0.45, 0.5), xa = lerp(0.3, 1.05, kabur);
      ayam.paint(D.ayam({ peck: t < 1.5 ? Math.max(0, Math.sin(t * 7)) : 0, blink: kedip(t) > 0.5, flap: Math.max(lc * Math.abs(Math.sin(t * 40)), kabur * (1 - kabur) * 4 * Math.abs(Math.sin(t * 38))), lari: kabur > 0 && kabur < 1 ? t * 34 : 0, toleh: t > Q.pasrah ? -0.2 : 0.6 })).at(xa, lc * 0.42 + kabur * (1 - kabur) * 0.35, 0.75, 0, kabur < 1 ? 1 : -1, 1); bAyam(xa, 0.75, 1 - lc * 0.6);

      // kamera mengejar motor lalu mendorong masuk; w.ikuti memindahkan bayangan matahari
      const xc = lerp(posX(t - 0.18) + 0.75 * jalan, 0, ease(t, Q.rem1 - 0.3, 0.8)), k = ease(t, 2.2, 1.6), k2 = ease(t, Q.pasrah - 0.05, 0.9), a = lerp(-0.42, 0.14, ease(t, 0, 5.9)), d = lerp(lerp(7.6, 7.2, k), 6.0, k2);
      const gt = pegas(t, Q.jatuh + 0.45, 45, 8) * 0.03; w.ikuti(xc);
      return { pos: [xc + Math.sin(a) * d, lerp(lerp(0.85, 1.4, k), 1.5, k2), Math.cos(a) * d], look: [xc - 0.12 * (1 - k2), lerp(0.88, 0.85, k2) + gt, 0], focus: d };
    },
  };
};

/** Adegan 2: Gran Max datang, karung dilempar masuk satu per satu */
export const adeganPikap = (): Stage => {
  const w = buatDunia(SENJA, 4, { x0: -10, x1: 7, saung: -2.4 });
  const pik = buatPikap(); w.scene.add(pik.g);
  const pak = w.papanKarakter(1.18, 1.66, 960, 1350), ayam = w.papanKarakter(0.62, 0.65, 600, 630);
  const karung = Q.muat.map((_, i) => { const k = karung3D(i + 11); w.scene.add(k); return k; });
  const dbRem = [w.debu(-1.4, 0, 0.7, 8, 1.2), w.debu(0.6, 0, 0.8, 8, 1.1)], dbLompat = [0, 1, 2].map((i) => w.debu(1.1, 0, 1.0 + i * 0.01, 3, 0.6));
  const bPik = w.blob(4.6, 2.3), bPak = w.blob(0.85, 0.4), bAyam = w.blob(0.6, 0.3), bT = Q.muat.map(() => w.blob(0.9, 0.6));
  const rot = -0.4, tumpuk = [[1.6, 0, 0.3], [1.78, 0, 0.85], [1.68, 0.29, 0.55], [1.72, 0.58, 0.55]].reverse();
  return {
    scene: w.scene, env: w.env, faceCamera: w.faceCamera,
    update: (t) => {
      w.hidup(t); w.ikuti(0);
      const m = clamp((t - 5.85) / (Q.rem - 5.85)), jl = 1 - (1 - m) ** 2.4, x = lerp(-8.5, -0.34, jl), z = lerp(-2.0, -0.45, jl);
      const pg = pegas(t, Q.rem - 0.12, 15, 4.5), beban = Q.muat.reduce((s, q) => s + pegas(t, q + 0.42, 24, 8), 0), goyJalan = m < 1 ? Math.sin(t * 27) * 0.014 : Math.sin(t * 55) * 0.0025;
      pik.g.position.set(x, 0, z); pik.g.rotation.y = rot; pik.bodi.rotation.z = -pg * 0.05 + beban * 0.022 + goyJalan * 0.6; pik.bodi.position.y = -beban * 0.04 + goyJalan; pik.roda.forEach((r) => (r.rotation.z = -(x + 8.5) / 0.33));
      bPik(x - 0.1, z); dbRem.forEach((d, i) => d(t - Q.rem + 0.3 - i * 0.05));

      Q.muat.forEach((q, i) => {
        const p = clamp((t - q) / 0.42), pt = t - q - 0.42, sq = pt > 0 ? Math.exp(-pt * 9) * Math.cos(pt * 26) : 0, [tx, ty, tz] = tumpuk[i];
        const lx = [-1.5, -0.55, -1.42, -0.62][i], ly = [0.8, 0.8, 1.09, 1.09][i], lz = [0.12, -0.05, 0.05, 0.1][i];
        const ex = Math.cos(rot) * lx + Math.sin(rot) * lz + x, ez = -Math.sin(rot) * lx + Math.cos(rot) * lz + z;
        karung[i].position.set(lerp(tx, ex, p), lerp(ty, ly, p) + Math.sin(p * Math.PI) * 1.75 - (p === 1 ? beban * 0.04 : 0), lerp(tz, ez, p));
        karung[i].rotation.set(0, lerp([0.4, -0.3, 0.2, -0.5][i], rot + [0.1, -0.12, 0.05, 0.08][i], p), p * Math.PI * 2 * (p < 1 ? 1 : 0)); karung[i].scale.set(1 + sq * 0.12, 1 - sq * 0.18, 1 + sq * 0.12);
        bT[i](tx, tz, ty === 0 ? 1 - p : 0);
      });

      // lempar: ancang-ancang -> ayun -> kembali
      let lempar = 0, ancang = 0; Q.muat.forEach((q) => { lempar = Math.max(lempar, tonjol(t, q - 0.05, 0.36)); ancang = Math.max(ancang, tonjol(t, q - 0.16, 0.18)); });
      const sen = pop(t, Q.senang, 0.24), sm = clamp(sen), ayun = Math.sin(t * 13) * 13 * sm, fase = (t - Q.senang) / 0.36, nl = Math.floor(fase), lompat = t > Q.senang && nl < 3 ? Math.sin((fase % 1) * Math.PI) * 0.2 : 0;
      dbLompat.forEach((d, i) => d(t - Q.senang - (i + 1) * 0.36));
      const sadar = ease(t, Q.topi + 0.35, 0.16), toleh = t < Q.rem - 0.2 ? -0.6 : t < Q.muat[0] - 0.2 ? lerp(-0.6, -0.35, ease(t, Q.rem, 0.2)) : t < Q.senang ? lerp(-0.7, 0.45, ancang) : lerp(0, -0.7, sadar);
      const kiri = campur(campur([-44, 160], [-120, -120], lempar), [40, 130], ancang * (1 - lempar)), kanan = campur(campur([44, 160], [-40, -170], lempar), [92, 110], ancang * (1 - lempar)), lem = lompat > 0 && (fase % 1) < 0.12 ? 1 : 0;
      pak.paint(D.petani({
        mouth: t < Q.rem - 0.25 ? "datar" : t < Q.muat[0] - 0.2 ? "senyum" : t < Q.senang ? (lempar > 0.3 ? "bicara" : "datar") : sadar > 0.5 ? "datar" : "senyum",
        blink: Math.max(kedip(t, 0.2), t > Q.senang && sadar < 0.5 ? 0.15 : 0, tonjol(t, Q.topi + 0.62, 0.16)),
        handL: campur(campur(kiri, [-62 + ayun, -196], sm), [-44, 160], sadar), handR: campur(campur(kanan, [62 + ayun, -196], sm), [44, 160], sadar),
        breath: Math.sin(t * 4.5), turn: toleh, look: [toleh, sadar * 0.9], alis: t < Q.senang ? (t > Q.muat[0] - 0.2 ? 0.7 : 0) : sadar * -0.2,
        lean: -lempar * 0.1 + ancang * 0.08, kepala: sadar * -0.09 + pegas(t, Q.rem, 14, 5) * 0.03, langkah: Math.sin(fase * Math.PI) * 0.25 * (lompat > 0 ? 1 : 0), hat: t < Q.topi, topi: [lompat * 90 + lempar * 14, -lempar * 0.05],
      })).at(1.2, lompat, 1.0, 0, 1 + ancang * 0.04 + lem * 0.04, 1 - ancang * 0.06 + lempar * 0.04 - lem * 0.06); bPak(1.2, 1.0, 1 - lompat * 2);

      // ayam mencuri topi saat Pak Tani sibuk joget
      const cu = clamp((t - Q.topi + 0.55) / 0.55), pul = ease(t, Q.topi, 0.3), xa = lerp(lerp(-0.62, 0.8, ease(t, Q.topi - 0.55, 0.5)), 0.22, pul), ya = t < Q.topi ? Math.sin(cu * Math.PI * 0.5) * 1.05 * (cu > 0.4 ? (cu - 0.4) / 0.6 : 0) : 1.05 * (1 - ease(t, Q.topi, 0.28));
      const gp = pegas(t, Q.topi + 0.28, 24, 8); ayam.paint(D.ayam({ blink: kedip(t, 1) > 0.5, hat: t > Q.topi, flap: ya > 0.03 ? Math.abs(Math.sin(t * 40)) : 0, lari: cu > 0 && cu < 0.45 ? t * 34 : 0, peck: t < 9 ? Math.max(0, Math.sin(t * 6)) * 0.8 : 0, toleh: 0.1 })).at(xa, ya, 1.55, 0, 1 + gp * 0.12, 1 - gp * 0.18); bAyam(xa, 1.55, 1 - ya * 0.7);

      const k = ease(t, 5.8, 1.7), k2 = ease(t, Q.senang, 1.6), a = lerp(0.36, 0.04, ease(t, 5.7, 6.4)), d = lerp(lerp(10.6, 9.9, k), 9.6, k2), gt = pegas(t, Q.rem - 0.12, 40, 8) * 0.02;
      return { pos: [Math.sin(a) * d + 0.05, lerp(0.75, 1.5, k), Math.cos(a) * d], look: [0.05, 0.92 + gt, 0], focus: d - 0.7 };
    },
  };
};
