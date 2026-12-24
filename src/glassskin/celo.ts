import * as THREE from "three";
import { kanvasTex, kotak, mesh, putar, ss } from "../foundation/alat";

/** Set Celo Prime ditiru dari foto toko. Ukuran memakai piksel foto x K. Tulisan kecil yang tidak terbaca di foto sengaja tidak dibuat. */
const K = 0.0022, TINTA = "#4C1C28";
type C2 = CanvasRenderingContext2D;
/** logo: lengkung C memeluk P berbentuk daun; x,y pojok kiri atas, w lebar (piksel foto) */
const logo = (g: C2, x: number, y: number, w: number) => {
  g.save(); g.translate(x, y); g.scale(w / 460, w / 460); g.translate(-65, -65); g.fillStyle = TINTA;
  g.beginPath(); g.moveTo(462, 132); g.bezierCurveTo(390, 70, 290, 45, 205, 88); g.bezierCurveTo(95, 145, 45, 255, 72, 365); g.bezierCurveTo(88, 425, 125, 470, 172, 502); g.lineTo(174, 428); g.bezierCurveTo(128, 375, 118, 300, 150, 235); g.bezierCurveTo(190, 160, 260, 138, 340, 138); g.closePath(); g.fill();
  g.beginPath(); g.moveTo(292, 642); g.bezierCurveTo(245, 628, 226, 608, 228, 570); g.lineTo(228, 320); g.bezierCurveTo(230, 235, 290, 200, 360, 197); g.lineTo(510, 184); g.bezierCurveTo(545, 290, 530, 400, 470, 470); g.bezierCurveTo(425, 520, 370, 545, 294, 546); g.closePath();
  g.moveTo(296, 478); g.bezierCurveTo(400, 480, 468, 400, 466, 266); g.lineTo(345, 270); g.bezierCurveTo(308, 274, 296, 292, 296, 330); g.closePath(); g.fill("evenodd");
  g.font = "600 44px Poppins"; g.textAlign = "left"; g.fillText("CELO PRIME", 318, 640); g.restore();
};
const baris = (g: C2, x: number, y: number, fs: number, jarak: number, s: string[], tebal = 1.1) => { g.font = `400 ${fs}px Marcellus`; g.textAlign = "left"; g.fillStyle = g.strokeStyle = TINTA; g.lineWidth = tebal; g.lineJoin = "round"; s.forEach((q, i) => { g.fillText(q, x, y + i * jarak); g.strokeText(q, x, y + i * jarak); }); };
export const buatCelo = (s: THREE.Object3D) => {
  const pita = kanvasTex(2048, 8, (g) => { const S: [number, string][] = [[-180, "#D9A184"], [-90, "#B87455"], [-74, "#CF9071"], [-50, "#E8C2AB"], [-24, "#F6E2D3"], [-7, "#DDB9A2"], [-5, "#40292A"], [5, "#40292A"], [7, "#DDB6A0"], [26, "#F4DCCB"], [48, "#DDA98D"], [68, "#C68263"], [90, "#B87052"], [180, "#D9A184"]]; for (const dx of [0, 2048]) { const q = g.createLinearGradient(dx - 1024, 0, dx + 1024, 0); S.forEach(([d, c]) => q.addColorStop((d + 180) / 360, c)); g.fillStyle = q; g.fillRect(dx - 1024, 0, 2048, 8); } });
  const emas = new THREE.MeshPhysicalMaterial({ map: pita, roughness: 0.2, metalness: 0.25, clearcoat: 1, clearcoatRoughness: 0.06, emissive: "#ffffff", emissiveMap: pita, emissiveIntensity: 0.12 });
  const pink = new THREE.MeshPhysicalMaterial({ color: "#F9BFBA", roughness: 0.3, clearcoat: 0.6, clearcoatRoughness: 0.2, emissive: "#F5A9A6", emissiveIntensity: 0.2 });
  const cetak = (m: THREE.Texture) => new THREE.MeshBasicMaterial({ map: m, transparent: true, depthWrite: false });
  /** sudut membulat: titik profil dari alas ke atas */
  const bulat = (R: number, y0: number, y1: number, b: number, a: number) => { const p: number[][] = [[0, y0]]; for (let i = 0; i <= 8; i++) { const q = (i / 8) * Math.PI / 2; p.push([R - b + b * Math.sin(q), y0 + b - b * Math.cos(q)]); } for (let i = 0; i <= 12; i++) { const q = (i / 12) * Math.PI / 2; p.push([R - a + a * Math.cos(q), y1 - a + a * Math.sin(q)]); } p.push([0, y1]); return p; };
  /** label melingkar; gambar dalam piksel foto, (0,0) = tengah depan, y ke bawah dari atas label */
  const lingkar = (to: THREE.Object3D, R: number, y0: number, tinggi: number, bus: number, f: (g: C2) => void) => { const w = (R * bus) / K, h = tinggi / K, z = 3.2; mesh(new THREE.CylinderGeometry(R + 0.004, R + 0.004, tinggi, 72, 1, true, -bus / 2, bus), cetak(kanvasTex(Math.round(w * z), Math.round(h * z), (g) => { g.scale(z, z); g.translate(w / 2, 0); f(g); })), [0, y0 + tinggi / 2, 0], to, undefined, false).renderOrder = 4; };
  const grup = () => { const g = new THREE.Group(); s.add(g); return g; };
  // 1. tube pembersih, berdiri di atas tutup bulat
  const tube = grup(); { const H = 645 * K, y0 = 176 * K, R = 0.32, Rx = (v: number) => R * (1 + 0.6 * v), Rz = (v: number) => R * (1 - 0.93 * ss(v, 0.05, 1));
    const cp = [[0, 0], [0.17, 0], [0.225, 0.02], [0.275, 0.075], [0.312, 0.16], [0.325, 0.235], [0.318, 0.305], [0.296, 0.36], [0.262, 0.39], [0, 0.39]].map(([x, y]) => new THREE.Vector2(x, y)); mesh(putar([[0, 0], ...new THREE.SplineCurve(cp.slice(1, -1)).getPoints(40).map((q) => [q.x, q.y]), [0, 0.392]], 96), emas, [0, 0, 0], tube);
    const q = new THREE.CylinderGeometry(1, 1, H, 96, 50), p = q.attributes.position; for (let i = 0; i < p.count; i++) { const v = p.getY(i) / H + 0.5; p.setX(i, p.getX(i) * Rx(v)); p.setZ(i, p.getZ(i) * Rz(v)); } q.computeVertexNormals(); const pinkT = pink.clone(); pinkT.roughness = 0.55; pinkT.clearcoat = 0.12; pinkT.clearcoatRoughness = 0.45; mesh(q, pinkT, [0, y0 + H / 2, 0], tube); mesh(kotak(Rx(1) * 2 + 0.004, 0.13, 0.05, 0.015), pink, [0, y0 + H - 0.045, 0], tube);
    const pl = new THREE.PlaneGeometry(2, H, 50, 50), u = pl.attributes.position; for (let i = 0; i < u.count; i++) { const v = u.getY(i) / H + 0.5, x = u.getX(i) * 0.97; u.setX(i, x * Rx(v)); u.setZ(i, Math.max(Math.sqrt(1 - x * x) * Rz(v), v > 0.9 ? 0.027 : 0) + 0.006); }
    const W0 = 1500, H0 = 2200, t = kanvasTex(W0, H0, (g) => { const di = (y: number, f: () => void) => { const v = 1 - y / 645, hw = Rx(v) / K; g.save(); g.translate(W0 / 2, (y / 645) * H0); g.scale(W0 / (2 * 0.97 * hw), H0 / 645); f(); g.restore(); };
      // tulisan samar besar "PRIME" tegak di sisi kiri
      [..."PRIME"].forEach((c, i) => di(345 + i * 68, () => { g.rotate(Math.PI / 2); g.font = "400 96px Marcellus"; g.textAlign = "center"; g.fillStyle = "rgba(255,238,234,.75)"; g.fillText(c, 0, 138); }));
      ["BRIGHT RADIANT", "DELICATE PURIFYING", "CLEANSER"].forEach((c, i) => di(162 + i * 35, () => baris(g, -178, 0, 35, 0, [c]))); di(470, () => logo(g, -22, -64, 118)); });
    mesh(pl, cetak(t), [0, y0 + H / 2, 0], tube, undefined, false).renderOrder = 4; }
  // 2. botol toner
  const toner = grup(); { const R = 0.41, h = 520 * K; mesh(putar(bulat(R, 0, h, 0.07, 0.13), 96), pink, [0, 0, 0], toner); mesh(putar([[0, h - 0.01], [0.27, h - 0.01], [0.27, h + 0.03], [0, h + 0.03]], 72), pink, [0, 0, 0], toner); mesh(putar(bulat(0.392, h + 0.012, h + 0.012 + 238 * K, 0.1, 0.15), 96), emas, [0, 0, 0], toner);
    lingkar(toner, R, 0.09, h - 0.22, 2.7, (g) => { baris(g, -190, 72, 39, 41, ["BRIGHT", "RADIANT MILD", "SOFTENING", "TONER"], 1.4); logo(g, 48, 236, 112); }); }
  // 3 & 4. jar krim siang dan malam
  const jar = (teks: string[]) => { const g0 = grup(), R = 0.44, h = 0.44; mesh(putar(bulat(R, 0, h, 0.1, 0.02), 96), pink, [0, 0, 0], g0); mesh(putar(bulat(0.425, h + 0.004, h + 0.004 + 118 * K, 0.015, 0.06), 96), emas, [0, 0, 0], g0); lingkar(g0, R, 0.09, 0.35, 2.7, (g) => { baris(g, -196, 50, 25, 30, teks, 0.9); logo(g, 98, 22, 72); }); return g0; };
  const siang = jar(["WHITE RADIANT", "UV SHIELD HYDRATING", "DAY CREAM"]), malam = jar(["WHITE RADIANT", "GLOW BOOSTER", "NIGHT CREAM"]);
  // pouch plastik bening beritsleting
  const pouch = grup(); { const w = 2.86, h = 2.02, d = 1.24, r = 0.17; const pl = mesh(kotak(w, h, d, r), new THREE.MeshPhysicalMaterial({ color: "#FFFFFF", transparent: true, opacity: 0.1, roughness: 0.3, depthWrite: false }), [0, h / 2, 0], pouch, undefined, false); pl.renderOrder = 8;
    const keliling = (z: number, i: number) => { const p = new THREE.CurvePath<THREE.Vector3>(), a = w / 2 - i, b = h / 2 - i, V = (x: number, y: number) => new THREE.Vector3(x, y + h / 2, z), S = [[1, 1], [-1, 1], [-1, -1], [1, -1]]; S.forEach(([x, y], n) => { const kiri = n % 2 === 0; const p0 = kiri ? V(x * a, y * (b - r)) : V(x * (a - r), y * b), p1 = kiri ? V(x * (a - r), y * b) : V(x * a, y * (b - r)); p.add(new THREE.QuadraticBezierCurve3(p0, V(x * a, y * b), p1)); const [nx, ny] = S[(n + 1) % 4]; p.add(new THREE.LineCurve3(p1, kiri ? V(nx * (a - r), ny * b) : V(nx * a, ny * (b - r)))); }); return p; };
    const tepi = (o: number, c = "#FFFFFF") => new THREE.MeshBasicMaterial({ color: c, transparent: true, opacity: o, depthWrite: false }); ([[d / 2 - 0.05, 0.014, 0.85, 0, "#FFFFFF"], [d / 2 - 0.02, 0.006, 0.5, 0.035, "#C9B4C8"], [-d / 2 + 0.05, 0.012, 0.5, 0, "#FFFFFF"]] as const).forEach(([z, tb, o, i, c]) => { const m = mesh(new THREE.TubeGeometry(keliling(z, i), 260, tb, 10, true), tepi(o, c), [0, 0, 0], pouch, undefined, false); m.renderOrder = 9; });
    // ritsleting melintang di atas, kepala + tarikan menggantung di kanan
    const zip = kanvasTex(2048, 64, (g) => { g.fillStyle = "rgba(255,255,255,.8)"; g.fillRect(0, 0, 2048, 64); g.fillStyle = "#CFC3D4"; for (let i = 0; i < 128; i++) g.fillRect(i * 16, i % 2 ? 18 : 28, 9, 18); }); const zp = mesh(new THREE.PlaneGeometry(w - 0.3, 0.1), new THREE.MeshBasicMaterial({ map: zip, transparent: true, opacity: 0.9, side: THREE.DoubleSide, depthWrite: false }), [0, h + 0.012, 0.36], pouch, [-Math.PI / 2 + 0.9, 0, 0], false); zp.renderOrder = 9;
    const lav = new THREE.MeshPhysicalMaterial({ color: "#D8D0E4", roughness: 0.2, clearcoat: 1 }); mesh(kotak(0.13, 0.08, 0.1, 0.03), lav, [w / 2 - 0.24, h + 0.02, 0.42], pouch, undefined, false); const tr = mesh(new THREE.CapsuleGeometry(0.035, 0.2, 8, 16), lav, [w / 2 - 0.15, h - 0.11, 0.66], pouch, [0, 0, 0.35], false); tr.scale.z = 0.5; tr.renderOrder = 10;
    // kilap plastik
    const kl = kanvasTex(256, 512, (g) => { const q = g.createLinearGradient(0, 0, 256, 0); q.addColorStop(0, "rgba(255,255,255,0)"); q.addColorStop(0.5, "rgba(255,255,255,.55)"); q.addColorStop(1, "rgba(255,255,255,0)"); g.fillStyle = q; g.transform(1, 0, -0.35, 1, 90, 0); g.fillRect(0, 0, 256, 512); }); [[-1.22, 0.16], [1.27, 0.12]].forEach(([x, l]) => { mesh(new THREE.PlaneGeometry(l, h * 0.8), new THREE.MeshBasicMaterial({ map: kl, transparent: true, opacity: 0.6, depthWrite: false }), [x, h / 2, d / 2 + 0.005], pouch, undefined, false).renderOrder = 10; }); }
  return { tube, toner, siang, malam, pouch, TINGGI_JAR: 0.445 + 118 * K };
};
