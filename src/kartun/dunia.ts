// Set 3D yang dipakai ulang antar adegan: langit, bukit, sawah, jalan tanah, batu, bunga, pikap.
import * as THREE from "three";
import { Board, Palette, rng, textureOf } from "./engine";
import * as D from "./draw";

export const buatDunia = (P: Palette, seed = 1, jalanX = 0) => {
  const scene = new THREE.Scene();
  const faceCamera: THREE.Object3D[] = [];
  const r = rng(seed * 991);

  const sky = textureOf(16, 512, (c) => {
    const g = c.createLinearGradient(0, 0, 0, 512);
    g.addColorStop(0, P.skyTop); g.addColorStop(0.28, P.skyTop); g.addColorStop(0.41, P.skyMid); g.addColorStop(0.5, P.skyLow); g.addColorStop(1, P.skyLow);
    c.fillStyle = g; c.fillRect(0, 0, 16, 512);
  });
  scene.add(new THREE.Mesh(new THREE.SphereGeometry(150, 24, 24), new THREE.MeshBasicMaterial({ map: sky, side: THREE.BackSide })));

  const papan = (map: THREE.Texture, w: number, h: number, x: number, y: number, z: number, o: { shadow?: boolean; tint?: string; soft?: boolean } = {}) => {
    const g = new THREE.PlaneGeometry(w, h); g.translate(0, h / 2, 0);
    const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ map, color: o.tint ?? "#fff", side: THREE.DoubleSide, ...(o.soft ? { transparent: true, depthWrite: false } : { alphaTest: 0.5, alphaToCoverage: true }) }));
    m.position.set(x, y, z); m.castShadow = !!o.shadow; scene.add(m); return m;
  };
  const awan = Array.from({ length: 11 }, (_, i) => {
    const s = 7 + r() * 9;
    return papan(D.awan(seed * 20 + i, P.cloud, P.cloudShade), s, s * 0.58, -24 + r() * 48, 7 + r() * 23, -62 - r() * 14);
  });
  papan(D.bukit(1, P.far), 110, 26, 0, -1, -85);
  papan(D.bukit(2, P.near), 90, 9, 0, -0.6, -60);

  const tanah = new THREE.Mesh(new THREE.PlaneGeometry(160, 160), new THREE.MeshLambertMaterial({ map: D.tanah(), color: P === undefined ? "#fff" : new THREE.Color(P.ground).lerp(new THREE.Color("#fff"), 0.62) }));
  tanah.rotation.x = -Math.PI / 2; tanah.receiveShadow = true; scene.add(tanah);

  // sawah: barisan "dinding" padi, makin rapat = makin lebat
  const tx = [D.padi(1), D.padi(2), D.padi(3)];
  for (let i = 0; i < 16; i++) {
    papan(tx[i % 3], 5.2 * 4, 0.95 + r() * 0.12, (r() - 0.5) * 3, 0, -2.7 - i * 0.55, { shadow: i < 2, tint: new THREE.Color(P.tint).multiplyScalar(0.8 + r() * 0.25).getStyle() });
  }
  for (const [x, z, s] of [[-5, -11, 6.6], [4.6, -13, 7.6], [8.5, -10.5, 6], [-9, -14, 7.5], [1.6, -18, 7]]) papan(D.kelapa(x * 7 + seed), s * 0.67, s, x + jalanX, 0, z, { tint: P.tint, shadow: true });

  const n = 420;
  const batu = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(1, 0), new THREE.MeshLambertMaterial({ color: "#b0613c" }), n);
  const o = new THREE.Object3D();
  for (let i = 0; i < n; i++) {
    const s = 0.012 + Math.pow(r(), 3) * 0.055;
    o.position.set((r() - 0.5) * 9, s * 0.3, -2.4 + r() * 7.5); o.scale.set(s * 1.3, s * 0.8, s); o.rotation.set(r() * 6, r() * 6, r() * 6); o.updateMatrix(); batu.setMatrixAt(i, o.matrix);
  }
  batu.castShadow = batu.receiveShadow = true; scene.add(batu);

  // latar depan (akan buram): memberi rasa kedalaman
  const bg = D.bunga();
  for (const [x, z] of [[-0.75, 3.1], [-0.5, 3.35], [0.95, 2.6], [1.1, 2.9]]) papan(bg, 0.19, 0.38, x + jalanX, 0, z, { shadow: true, tint: P.tint });

  scene.add(new THREE.HemisphereLight(P.fill, P.ground, P.fillPower));
  const sun = new THREE.DirectionalLight(P.sun, P.sunPower);
  sun.position.set(...P.sunPos); sun.castShadow = true;
  sun.shadow.mapSize.set(2048, 2048);
  Object.assign(sun.shadow.camera, { left: -7, right: 7, top: 7, bottom: -7, near: 0.5, far: 30 });
  sun.shadow.bias = -0.0008; sun.shadow.normalBias = 0.02; sun.shadow.radius = 3;
  scene.add(sun);

  const papanKarakter = (w: number, h: number, pw: number, ph: number) => {
    const b = new Board(w, h, pw, ph, P.tint); scene.add(b.mesh); faceCamera.push(b.mesh); return b;
  };
  const dMap = D.debu();
  /** kepulan debu; panggil hasilnya tiap frame dengan umur (detik) */
  const debu = (x: number, y: number, z: number, count = 7) => {
    const q = rng(Math.round(x * 100 + z * 10) + 5);
    const ps = Array.from({ length: count }, () => ({ m: papan(dMap, 1, 1, x, y, z, { soft: true, tint: P.tint }), vx: (q() - 0.5) * 1.8, vy: q() * 0.6, s: 0.35 + q() * 0.4 }));
    return (umur: number, ox = 0) => ps.forEach((p) => {
      const k = umur / 0.9; p.m.visible = k > 0 && k < 1; if (!p.m.visible) return;
      const e = 1 - (1 - k) ** 2; p.m.position.set(x + ox + p.vx * e, y + p.vy * e - 0.15, z + 0.25); p.m.scale.setScalar(p.s * (0.5 + e * 1.3)); p.m.material.opacity = 0.5 * (1 - k);
    });
  };
  return { scene, faceCamera, papanKarakter, debu, awan: (t: number) => awan.forEach((a, i) => { a.position.x += 0; a.position.x = a.userData.x0 ??= a.position.x; a.position.x += t * (0.1 + (i % 3) * 0.06); }) };
};

/** Pikap mungil bergaya kartun, menghadap +x. Roda bisa diputar, bodi bisa memantul. */
export const buatPikap = () => {
  const g = new THREE.Group(), bodi = new THREE.Group(); g.add(bodi);
  const mat = (color: string, e = 0) => new THREE.MeshPhongMaterial({ color, shininess: 60, specular: "#444", emissive: color, emissiveIntensity: e });
  const putih = mat("#f4f6f8", 0.42), hitam = mat("#26282d"), kaca = mat("#7fb4d6", 0.25), abu = mat("#8d949d");
  const box = (w: number, h: number, d: number, x: number, y: number, z: number, m: THREE.Material, p: THREE.Object3D = bodi) => {
    const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); b.position.set(x, y, z); b.castShadow = b.receiveShadow = true; p.add(b); return b;
  };
  // kabin: profil samping diekstrusi, hidung pendek
  const prof = (pts: number[][], d: number, m: THREE.Material, bevel: number) => {
    const s = new THREE.Shape(pts.map(([x, y]) => new THREE.Vector2(x, y)));
    const geo = new THREE.ExtrudeGeometry(s, { depth: d, bevelSize: bevel, bevelThickness: bevel, bevelSegments: 4, steps: 1 }); geo.translate(0, 0, -d / 2);
    const b = new THREE.Mesh(geo, m); b.castShadow = b.receiveShadow = true; bodi.add(b);
  };
  prof([[0.3, 0.42], [1.5, 0.42], [1.53, 0.86], [1.4, 1.02], [1.04, 1.68], [0.34, 1.7]], 1.34, putih, 0.05);
  prof([[0.52, 1.06], [1.2, 1.06], [0.95, 1.56], [0.52, 1.58]], 1.42, kaca, 0.012);
  const depan = box(0.03, 0.66, 1.24, 1.275, 1.33, 0, kaca); depan.rotation.z = 0.5;
  for (const s of [-1, 1]) {
    box(0.025, 0.5, 0.012, 0.44, 0.72, s * 0.725, abu); box(0.13, 0.03, 0.03, 0.62, 0.92, s * 0.735, hitam);
    box(0.09, 0.2, 0.13, 1.18, 1.18, s * 0.84, hitam);
    const l = new THREE.Mesh(new THREE.SphereGeometry(0.125, 16, 12), new THREE.MeshBasicMaterial({ color: "#fff6d5" })); l.scale.set(0.45, 0.85, 1.15); l.position.set(1.57, 0.8, s * 0.52); bodi.add(l);
  }
  box(0.09, 0.17, 1.46, 1.58, 0.45, 0, hitam); box(0.03, 0.09, 0.6, 1.585, 0.8, 0, hitam);
  // bak
  box(1.95, 0.08, 1.42, -0.76, 0.66, 0, abu); box(2.0, 0.12, 0.9, -0.7, 0.5, 0, hitam);
  for (const s of [-1, 1]) box(1.95, 0.34, 0.05, -0.76, 0.86, s * 0.7, putih);
  box(0.05, 0.34, 1.42, -1.72, 0.86, 0, putih); box(0.05, 0.5, 1.42, 0.2, 0.94, 0, putih);
  // teks samping
  const teks = new THREE.Mesh(new THREE.PlaneGeometry(1.2, 0.2), new THREE.MeshBasicMaterial({ transparent: true, map: textureOf(768, 128, (c) => { c.fillStyle = "#c8232c"; c.font = "104px 'Archivo Black', sans-serif"; c.textAlign = "center"; c.fillText("GRAN MAX", 384, 100); }) }));
  teks.position.set(-0.76, 0.86, 0.73); bodi.add(teks);
  const roda: THREE.Object3D[] = [];
  for (const x of [-1.12, 0.98]) for (const s of [-1, 1]) {
    const w = new THREE.Group(); w.position.set(x, 0.31, s * 0.66);
    const ban = new THREE.Mesh(new THREE.CylinderGeometry(0.31, 0.31, 0.2, 28), hitam); ban.rotation.x = Math.PI / 2; ban.castShadow = true; w.add(ban);
    const velg = new THREE.Mesh(new THREE.CylinderGeometry(0.19, 0.19, 0.215, 20), mat("#d5dae0", 0.1)); velg.rotation.x = Math.PI / 2; w.add(velg);
    for (let i = 0; i < 5; i++) { const b = box(0.05, 0.05, 0.225, Math.cos(i * 1.257) * 0.11, Math.sin(i * 1.257) * 0.11, 0, hitam, w); b.castShadow = false; }
    g.add(w); roda.push(w);
  }
  return { g, bodi, roda };
};
