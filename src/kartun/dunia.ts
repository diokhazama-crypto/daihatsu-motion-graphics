// Set 3D: langit, bukit, sawah ribuan rumpun, kelapa, saung, pagar, tanah ber-relief.
import * as THREE from "three";
import { Board, Palette, clamp, rng, textureOf } from "./engine";
import * as D from "./draw";
import * as T from "./tekstur";

type V3 = [number, number, number];
export const bahan = (color: string, o: THREE.MeshStandardMaterialParameters = {}) => new THREE.MeshStandardMaterial({ color, roughness: 0.75, ...o });
export const kotak = (p: THREE.Object3D, s: V3, at: V3, m: THREE.Material, rot: V3 = [0, 0, 0]) => {
  const b = new THREE.Mesh(new THREE.BoxGeometry(...s), m); b.position.set(...at); b.rotation.set(...rot); b.castShadow = b.receiveShadow = true; p.add(b); return b;
};
export const pipa = (p: THREE.Object3D, a: V3, b: V3, r: number, m: THREE.Material, r2 = r) => {
  const A = new THREE.Vector3(...a), B = new THREE.Vector3(...b), d = B.clone().sub(A);
  const c = new THREE.Mesh(new THREE.CylinderGeometry(r2, r, d.length(), 14), m);
  c.position.copy(A).addScaledVector(d, 0.5); c.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.normalize()); c.castShadow = c.receiveShadow = true; p.add(c); return c;
};

const kelapa3D = (seed: number, tinggi: number, batang: THREE.Material, daun: THREE.Material) => {
  const g = new THREE.Group(), r = rng(seed), miring = (r() - 0.5) * 1.6;
  const kurva = new THREE.CatmullRomCurve3([new THREE.Vector3(0, -0.1, 0), new THREE.Vector3(miring * 0.15, tinggi * 0.35, 0), new THREE.Vector3(miring * 0.55, tinggi * 0.7, 0.1), new THREE.Vector3(miring, tinggi, 0.1)]);
  const tb = new THREE.TubeGeometry(kurva, 40, 0.13, 10), q = tb.attributes.position as THREE.BufferAttribute;
  for (let i = 0; i <= 40; i++) { const c = kurva.getPointAt(i / 40), s = (1.35 - 0.6 * (i / 40)) * (i % 2 ? 1.08 : 0.94); for (let j = 0; j <= 10; j++) { const k = i * 11 + j; q.setXYZ(k, c.x + (q.getX(k) - c.x) * s, c.y + (q.getY(k) - c.y) * s, c.z + (q.getZ(k) - c.z) * s); } }
  tb.computeVertexNormals(); const b = new THREE.Mesh(tb, batang); b.castShadow = true; g.add(b);
  const n = 19;
  for (let i = 0; i < n; i++) {
    const L = 2.0 + r() * 0.8, geo = new THREE.PlaneGeometry(L, 0.95, 10, 2); geo.translate(L / 2, 0, 0); geo.rotateX(-Math.PI / 2);
    const p = geo.attributes.position as THREE.BufferAttribute, naik = i % 3 === 0 ? 1.15 : i % 3 === 1 ? 0.65 : 0.1, jatuh = 0.32 + r() * 0.12;
    for (let k = 0; k < p.count; k++) { const x = p.getX(k), z = p.getZ(k); p.setXYZ(k, x * (1 - 0.04 * x * x), naik * x - jatuh * x * x - Math.abs(z) * 0.55, z); }
    geo.computeVertexNormals();
    const m = new THREE.Mesh(geo, daun); m.position.set(miring, tinggi, 0.1); m.rotation.y = i * 2.399 + r() * 0.3; m.castShadow = true; m.receiveShadow = true; g.add(m);
  }
  for (let i = 0; i < 5; i++) { const c = new THREE.Mesh(new THREE.SphereGeometry(0.15, 12, 10), bahan("#8a7a2c")); c.position.set(miring + Math.cos(i * 1.3) * 0.2, tinggi - 0.16, 0.1 + Math.sin(i * 1.3) * 0.2); g.add(c); }
  return g;
};

/** karung goni 3D: superelipsoid dengan ujung menjepit */
export const karung3D = (seed: number) => {
  const geo = new THREE.SphereGeometry(1, 40, 28), p = geo.attributes.position as THREE.BufferAttribute, uv = geo.attributes.uv as THREE.BufferAttribute, r = rng(seed), a = r() * 6, b = r() * 6;
  const pw = (v: number, e: number) => Math.sign(v) * Math.pow(Math.abs(v), e);
  for (let i = 0; i < p.count; i++) {
    let x = pw(p.getX(i), 0.42), y = pw(p.getY(i), 0.55), z = pw(p.getZ(i), 0.45);
    const jepit = Math.pow(Math.abs(x), 7), w = Math.sin(x * 5 + a) * 0.035 + Math.sin(z * 6 + b) * 0.03 + Math.sin(x * 13 + z * 9 + a) * 0.012;
    y = y * (1 - jepit * 0.34) + w - (1 - x * x) * 0.03; z *= 1 - jepit * 0.2; x *= 1 + jepit * 0.05;
    p.setXYZ(i, x * 0.345, y * 0.165 + 0.165, z * 0.25); uv.setXY(i, x * 0.5 + 0.5, z > 0.35 ? y * 0.34 + 0.44 : y * 0.1 + 0.12);
  }
  geo.computeVertexNormals();
  const m = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ ...T.goni(), roughness: 0.95, normalScale: new THREE.Vector2(0.9, 0.9) })); m.castShadow = m.receiveShadow = true; return m;
};

export const buatDunia = (P: Palette, seed = 1, o: { x0?: number; x1?: number; saung?: number } = {}) => {
  const scene = new THREE.Scene(), faceCamera: THREE.Object3D[] = [], r = rng(seed * 991);
  const x0 = o.x0 ?? -8, x1 = o.x1 ?? 8, tint = new THREE.Color(P.tint);

  const langit = textureOf(16, 1024, (c) => {
    const g = c.createLinearGradient(0, 0, 0, 1024);
    g.addColorStop(0, P.skyTop); g.addColorStop(0.3, P.skyTop); g.addColorStop(0.42, P.skyMid); g.addColorStop(0.497, P.skyLow); g.addColorStop(0.503, P.ground); g.addColorStop(1, P.ground);
    c.fillStyle = g; c.fillRect(0, 0, 16, 1024);
  });
  const bola = () => new THREE.Mesh(new THREE.SphereGeometry(150, 24, 32), new THREE.MeshBasicMaterial({ map: langit, side: THREE.BackSide }));
  scene.add(bola());
  const env = new THREE.Scene(); env.add(bola());
  const lampu = new THREE.Mesh(new THREE.SphereGeometry(14, 12, 12), new THREE.MeshBasicMaterial({ color: new THREE.Color(P.sun).multiplyScalar(9) })); lampu.position.set(...P.sunPos).normalize().multiplyScalar(100); env.add(lampu);

  const papan = (map: THREE.Texture, w: number, h: number, x: number, y: number, z: number, q: { shadow?: boolean; tint?: string; soft?: boolean } = {}) => {
    const g = new THREE.PlaneGeometry(w, h); g.translate(0, h / 2, 0);
    const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ map, color: q.tint ?? "#fff", side: THREE.DoubleSide, ...(q.soft ? { transparent: true, depthWrite: false } : { alphaTest: 0.5, alphaToCoverage: true }) }));
    m.position.set(x, y, z); m.castShadow = !!q.shadow; scene.add(m); return m;
  };
  const awan = Array.from({ length: 13 }, (_, i) => { const s = 9 + r() * 12; return papan(T.awanVolume(seed * 20 + i, P.cloud, P.cloudShade), s, s * 0.573, -30 + (i % 7) * 10 + r() * 6, 8 + Math.floor(i / 5) * 9 + r() * 6, -64 - r() * 14); });
  papan(D.bukit(1, P.far), 130, 27, 8, -1, -88);
  papan(D.bukit(3, new THREE.Color(P.far).lerp(new THREE.Color(P.near), 0.5).getStyle()), 110, 13, 0, -0.6, -74);
  papan(D.bukit(2, P.near), 90, 8, 0, -0.6, -60);

  const tk = T.tanahRetak();
  const tanah = new THREE.Mesh(new THREE.PlaneGeometry(180, 180), new THREE.MeshStandardMaterial({ ...tk, roughness: 0.95, normalScale: new THREE.Vector2(1.3, 1.3), color: new THREE.Color(P.tanah) }));
  tanah.rotation.x = -Math.PI / 2; tanah.receiveShadow = true; scene.add(tanah);

  // sawah: kartu rumpun berdiri sendiri-sendiri, bergoyang angin
  const uT = { value: 0 }, luas = x1 - x0 + 10, n = Math.round(luas * 330);
  const kg = new THREE.PlaneGeometry(0.42, 1.0, 1, 5); kg.translate(0, 0.5, 0);
  const nm = kg.attributes.normal as THREE.BufferAttribute; for (let i = 0; i < nm.count; i++) nm.setXYZ(i, 0, 0.75, 0.66);
  const pm = new THREE.MeshLambertMaterial({ map: T.kartuPadi(), alphaTest: 0.45, alphaToCoverage: true, side: THREE.DoubleSide });
  // sisi belakang jangan digelapkan: rumpun harus terbaca satu massa lembut
  pm.onBeforeCompile = (s) => {
    s.uniforms.uT = uT;
    s.vertexShader = "uniform float uT;\n" + s.vertexShader.replace("#include <begin_vertex>", "#include <begin_vertex>\n vec3 ip=instanceMatrix[3].xyz; float hh=transformed.y*transformed.y; transformed.x+=hh*(.10*sin(uT*1.9+ip.x*1.1+ip.z*.8)+.03*sin(uT*5.3+ip.x*4.));");
    s.fragmentShader = s.fragmentShader.replace("#include <normal_fragment_begin>", "float faceDirection=1.; vec3 normal=normalize(vNormal); vec3 nonPerturbedNormal=normal;");
  };
  const padi = new THREE.InstancedMesh(kg, pm, n), d = new THREE.Object3D(), warna = new THREE.Color();
  for (let i = 0; i < n; i++) {
    const k = i / n, z = -2.35 - Math.pow(k, 1.5) * 13, s = 0.88 + r() * 0.3;
    d.position.set(x0 - 5 + r() * luas, 0, z + (r() - 0.5) * 0.3); d.rotation.set((r() - 0.5) * 0.2, (r() - 0.5) * 1.5, (r() - 0.5) * 0.22); d.scale.set(s, s, s); d.updateMatrix(); padi.setMatrixAt(i, d.matrix);
    padi.setColorAt(i, warna.setHSL(0.09 + r() * 0.03, 0.42, 0.6 + r() * 0.2));
  }
  padi.castShadow = padi.receiveShadow = true; padi.frustumCulled = false; scene.add(padi);

  const kb = bahan("#9b7454", { ...T.kayu(), roughness: 0.95 }), kd = new THREE.MeshLambertMaterial({ map: T.pelepah(), alphaTest: 0.4, alphaToCoverage: true, side: THREE.DoubleSide, color: tint });
  const batang = bahan("#b08a68", { roughness: 1, map: T.kayu().map });
  for (let x = x0 - 3, i = 0; x < x1 + 4; x += 3.6 + r() * 1.6, i++) { const t = kelapa3D(seed * 50 + i, 4.2 + r() * 1.6, batang, kd); t.position.set(x, 0, -13 - r() * 8); t.scale.setScalar(1); scene.add(t); }

  // pagar bambu
  for (let x = x0 - 2; x < x1 + 2; x += 1.45) pipa(scene, [x, -0.1, -2.05], [x + (r() - 0.5) * 0.12, 0.78 + r() * 0.12, -2.05], 0.045, kb);
  for (const y of [0.32, 0.62]) for (let x = x0 - 2; x < x1; x += 2.9) pipa(scene, [x, y + r() * 0.05, -2.0], [x + 3, y + r() * 0.05, -2.0], 0.026, kb);

  // saung beratap jerami
  if (o.saung !== undefined) {
    const g = new THREE.Group(); g.position.set(o.saung, 0, -9.5); g.rotation.y = 0.35; scene.add(g);
    for (const x of [-1, 1]) for (const z of [-0.8, 0.8]) pipa(g, [x, 0, z], [x, 2.1, z], 0.06, kb);
    kotak(g, [2.4, 0.09, 2], [0, 0.95, 0], kb);
    for (const s of [-1, 1]) for (let i = 0; i < 6; i++) kotak(g, [3, 0.09, 0.42], [0, 2.85 - i * 0.17, s * (0.12 + i * 0.235)], bahan(i % 2 ? "#b98d4c" : "#a87c3e", { roughness: 1, normalMap: T.kayu().normalMap }), [s * 0.66, 0, 0]);
  }

  // batu: dua warna, ada yang tertanam
  for (const [warnaBatu, jml, sd] of [["#a8583a", 620, 0], ["#8b6a58", 330, 1]] as const) {
    const batu = new THREE.InstancedMesh(new THREE.DodecahedronGeometry(1, 1), bahan(warnaBatu, { roughness: 0.9, flatShading: true }), jml);
    for (let i = 0; i < jml; i++) { const s = 0.009 + Math.pow(r(), 5) * 0.06 + sd * 0.002; d.position.set(x0 - 1 + r() * (x1 - x0 + 2), s * 0.35, -2.2 + r() * 8.2); d.scale.set(s * (1 + r() * 0.6), s * 0.75, s); d.rotation.set(r() * 0.6, r() * 6, r() * 0.6); d.updateMatrix(); batu.setMatrixAt(i, d.matrix); }
    batu.castShadow = batu.receiveShadow = true; batu.frustumCulled = false; scene.add(batu);
  }
  // rumput liar & bunga di depan (buram)
  const bg = D.bunga(), rp = T.sekali("rumput", D.rumput);
  for (let x = x0; x < x1; x += 0.8 + r() * 0.9) { const z = 1.7 + r() * 2.2; papan(r() > 0.45 ? rp : bg, 0.3, 0.32, x, 0, z, { shadow: true, tint: P.tint }); if (r() > 0.4) papan(rp, 0.36, 0.3, x + 0.3, 0, -1.9 + r() * 0.2, { tint: P.tint, shadow: true }); }

  scene.add(new THREE.HemisphereLight(P.fill, P.ground, P.fillPower));
  const sun = new THREE.DirectionalLight(P.sun, P.sunPower); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
  Object.assign(sun.shadow.camera, { left: -6, right: 6, top: 6, bottom: -6, near: 0.5, far: 32 }); sun.shadow.bias = -0.0006; sun.shadow.normalBias = 0.02;
  scene.add(sun, sun.target);
  const ikuti = (x: number) => { sun.position.set(P.sunPos[0] * 1.3 + x, P.sunPos[1] * 1.3, P.sunPos[2] * 1.3); sun.target.position.set(x, 0, 0); };
  ikuti(0);

  const papanKarakter = (w: number, h: number, pw: number, ph: number) => { const b = new Board(w, h, pw, ph, P.tint); scene.add(b.mesh); faceCamera.push(b.mesh); return b; };
  // bayangan kontak lembut: "menempelkan" benda ke tanah
  const bmap = T.sekali("blob", D.blob);
  const blob = (w: number, h: number) => {
    const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: bmap, transparent: true, depthWrite: false, color: P.bayang })); m.rotation.x = -Math.PI / 2; m.position.y = 0.006; scene.add(m);
    return (x: number, z: number, k = 1) => { m.position.x = x; m.position.z = z; m.material.opacity = 0.75 * k; };
  };
  const dm = Array.from({ length: 3 }, (_, i) => T.sekali("debu" + i, () => D.debu(i)));
  /** kepulan debu: fungsi dari umur (detik) */
  const debu = (x: number, y: number, z: number, count = 6, besar = 1) => {
    const q = rng(Math.round(x * 100 + z * 10) + 5);
    const ps = Array.from({ length: count }, (_, i) => ({ m: papan(dm[i % 3], 1, 1, x, y, z, { soft: true, tint: P.debu }), vx: (q() - 0.5) * 1.7, vy: 0.08 + q() * 0.5, s: (0.28 + q() * 0.36) * besar, u: 0.55 + q() * 0.6, a: (q() - 0.5) * 2 }));
    return (umur: number, ox = 0) => ps.forEach((p) => { const k = umur / p.u; p.m.visible = k > 0 && k < 1; if (!p.m.visible) return; const e = 1 - (1 - k) ** 3; p.m.position.set(x + ox + p.vx * e, y + p.vy * e - 0.12, z + 0.2); p.m.scale.setScalar(p.s * (0.45 + e * 1.2)); p.m.rotation.z = p.a * e; p.m.material.opacity = 0.62 * Math.pow(1 - k, 1.3); });
  };
  const awanX = awan.map((a) => a.position.x);
  const hidup = (t: number) => { uT.value = t; awan.forEach((a, i) => (a.position.x = awanX[i] + t * (0.12 + (i % 3) * 0.07))); };
  return { scene, env, faceCamera, papanKarakter, debu, blob, hidup, ikuti };
};

// ---------- kendaraan ----------
const extrude = (bentuk: THREE.Shape, tebal: number, bevel: number) => { const g = new THREE.ExtrudeGeometry(bentuk, { depth: tebal, bevelSize: bevel, bevelThickness: bevel, bevelSegments: 5, curveSegments: 18, steps: 1 }); g.translate(0, 0, -tebal / 2); return g; };
const mesh = (p: THREE.Object3D, g: THREE.BufferGeometry, m: THREE.Material, at: V3 = [0, 0, 0]) => { const x = new THREE.Mesh(g, m); x.position.set(...at); x.castShadow = x.receiveShadow = true; p.add(x); return x; };
const roda = (R: number, lebar: number, jari: number) => {
  const w = new THREE.Group(), karet = bahan("#1f1f23", { roughness: 0.9 }), krom = bahan("#d3d8de", { metalness: 0.75, roughness: 0.28 });
  mesh(w, new THREE.TorusGeometry(R - lebar * 0.5, lebar * 0.5, 14, 40), karet).scale.z = 1.0;
  mesh(w, new THREE.TorusGeometry(R - lebar * 1.05, lebar * 0.16, 8, 36), krom);
  for (let i = 0; i < 28; i++) { const a = (i / 28) * Math.PI * 2, b = kotak(w, [0.022, lebar * 0.16, lebar * 0.8], [Math.cos(a) * R, Math.sin(a) * R, 0], karet, [0, 0, a + Math.PI / 2]); b.castShadow = false; }
  for (let i = 0; i < jari; i++) { const a = (i / jari) * Math.PI * 2; pipa(w, [0, 0, 0], [Math.cos(a) * (R - lebar), Math.sin(a) * (R - lebar), 0], jari > 6 ? 0.007 : 0.024, krom); }
  const h = mesh(w, new THREE.CylinderGeometry(R * 0.17, R * 0.17, lebar * 0.9, 18), krom); h.rotation.x = Math.PI / 2; return w;
};

/** motor bebek 3D, menghadap +x */
export const buatMotor = () => {
  const g = new THREE.Group(), bodi = new THREE.Group(); g.add(bodi);
  const merah = new THREE.MeshPhysicalMaterial({ color: "#c91f26", roughness: 0.32, clearcoat: 0.9, clearcoatRoughness: 0.15 }), hitam = bahan("#232328", { roughness: 0.6 }), krom = bahan("#cfd5db", { metalness: 0.85, roughness: 0.25 }), abu = bahan("#6b7078", { metalness: 0.5, roughness: 0.5 });
  const s = new THREE.Shape(); s.moveTo(-0.78, 0.62); s.quadraticCurveTo(-0.5, 0.7, -0.1, 0.58); s.quadraticCurveTo(0.12, 0.4, 0.26, 0.42); s.quadraticCurveTo(0.38, 0.6, 0.42, 0.86); s.lineTo(0.55, 0.88); s.quadraticCurveTo(0.6, 0.5, 0.42, 0.28); s.quadraticCurveTo(0.2, 0.2, -0.08, 0.3); s.quadraticCurveTo(-0.3, 0.46, -0.72, 0.5); s.closePath();
  mesh(bodi, extrude(s, 0.13, 0.05), merah);
  const l = new THREE.Shape(); l.moveTo(-0.7, 0.68); l.quadraticCurveTo(-0.35, 0.86, 0.06, 0.66); l.lineTo(0.04, 0.58); l.quadraticCurveTo(-0.35, 0.68, -0.7, 0.62); l.closePath(); mesh(bodi, extrude(l, 0.16, 0.035), hitam);
  // strip & panel
  const st = new THREE.Shape(); st.moveTo(-0.62, 0.575); st.lineTo(-0.2, 0.52); st.lineTo(-0.24, 0.47); st.closePath(); mesh(bodi, extrude(st, 0.235, 0.004), bahan("#f7f3ea"));
  kotak(bodi, [0.3, 0.22, 0.2], [-0.02, 0.27, 0], abu); for (let i = 0; i < 4; i++) kotak(bodi, [0.2, 0.012, 0.24], [0.1, 0.2 + i * 0.045, 0], krom);
  pipa(bodi, [0.05, 0.2, 0.15], [-0.75, 0.3, 0.17], 0.035, krom, 0.05); // knalpot
  kotak(bodi, [0.62, 0.025, 0.4], [-0.62, 0.79, 0], krom); for (const z of [-0.15, 0.15]) pipa(bodi, [-0.8, 0.78, z], [-0.62, 0.34, z * 0.7], 0.014, krom); // rak
  const depan = new THREE.Group(); bodi.add(depan);
  for (const z of [-0.085, 0.085]) pipa(depan, [0.5, 0.86, z], [0.72, 0.3, z], 0.024, krom);
  mesh(depan, new THREE.SphereGeometry(0.13, 20, 16), merah, [0.51, 0.97, 0]).scale.set(1, 0.95, 1.15);
  const lm = new THREE.Mesh(new THREE.SphereGeometry(0.085, 18, 14), new THREE.MeshBasicMaterial({ color: "#fff4cf" })); lm.scale.set(0.5, 1, 1.1); lm.position.set(0.625, 0.97, 0); depan.add(lm);
  pipa(depan, [0.42, 1.06, -0.3], [0.42, 1.06, 0.3], 0.018, krom); for (const z of [-0.27, 0.27]) { pipa(depan, [0.42, 1.06, z - 0.05], [0.42, 1.06, z + 0.06], 0.028, hitam); pipa(depan, [0.44, 1.06, z * 0.8], [0.4, 1.24, z * 1.05], 0.008, krom); const sp = mesh(depan, new THREE.SphereGeometry(0.055, 14, 10), hitam, [0.4, 1.27, z * 1.05]); sp.scale.x = 0.35; }
  for (const [x, a0] of [[0.72, 0.7], [-0.62, 1.1]]) { const f = new THREE.Mesh(new THREE.TorusGeometry(0.33, 0.055, 8, 24, 1.7), x > 0 ? merah : hitam); f.position.set(x, 0.3, 0); f.rotation.z = a0; f.scale.z = 1.3; f.castShadow = true; bodi.add(f); }
  const rd = [-0.62, 0.72].map((x) => { const w = roda(0.3, 0.085, 14); w.position.set(x, 0.3, 0); g.add(w); return w; });
  return { g, bodi, roda: rd };
};

/** pikap kabin pendek 3D, menghadap +x */
export const buatPikap = () => {
  const g = new THREE.Group(), bodi = new THREE.Group(); g.add(bodi);
  const cat = new THREE.MeshPhysicalMaterial({ color: "#e4f1ff", roughness: 0.3, clearcoat: 1, clearcoatRoughness: 0.12, emissive: "#ffffff", emissiveIntensity: 0.1 });
  const hitam = bahan("#1f2126", { roughness: 0.6 }), kaca = new THREE.MeshPhysicalMaterial({ color: "#24384a", roughness: 0.06, metalness: 0.35, clearcoat: 1 }), krom = bahan("#d5dade", { metalness: 0.85, roughness: 0.22 }), abu = bahan("#767b83", { roughness: 0.7 }), garis = bahan("#8c929a");
  // kabin dengan lengkung roda
  const k = new THREE.Shape(); k.moveTo(0.16, 0.4); k.lineTo(0.62, 0.4); k.absarc(0.98, 0.34, 0.385, Math.PI * 0.95, Math.PI * 0.05, true); k.lineTo(1.56, 0.38); k.quadraticCurveTo(1.66, 0.42, 1.65, 0.6); k.quadraticCurveTo(1.64, 0.9, 1.5, 1.02); k.lineTo(1.13, 1.66); k.quadraticCurveTo(1.07, 1.78, 0.92, 1.79); k.lineTo(0.3, 1.79); k.quadraticCurveTo(0.17, 1.78, 0.16, 1.62); k.closePath();
  mesh(bodi, extrude(k, 1.34, 0.06), cat);
  const jd = new THREE.Shape(); jd.moveTo(0.36, 1.08); jd.lineTo(1.3, 1.08); jd.quadraticCurveTo(1.34, 1.1, 1.3, 1.16); jd.lineTo(1.06, 1.57); jd.quadraticCurveTo(1.02, 1.64, 0.94, 1.64); jd.lineTo(0.42, 1.64); jd.quadraticCurveTo(0.35, 1.63, 0.35, 1.56); jd.closePath(); mesh(bodi, extrude(jd, 1.462, 0.006), kaca);
  const kd = kotak(bodi, [0.02, 0.66, 1.2], [1.375, 1.355, 0], kaca, [0, 0, 0.525]); kd.castShadow = false;
  for (const z of [-0.28, 0.18]) pipa(bodi, [1.535, 1.09, z], [1.4, 1.32, z + 0.3], 0.011, hitam);
  for (const s of [-1, 1]) {
    const z = s * 0.733; const G = (a: V3, b: V3) => pipa(bodi, a, b, 0.0055, garis);
    G([0.31, 0.46, z], [0.31, 1.68, z]); G([0.31, 0.46, z], [0.6, 0.46, z]); G([1.36, 0.78, z], [1.34, 1.08, z]); G([0.31, 0.98, z], [1.42, 0.98, z]);
    kotak(bodi, [0.15, 0.034, 0.03], [0.46, 0.9, s * 0.745], hitam); kotak(bodi, [0.95, 0.05, 0.02], [0.83, 0.78, s * 0.735], hitam).scale.x = 1.05;
    const sp = kotak(bodi, [0.07, 0.21, 0.14], [1.32, 1.24, s * 0.87], hitam); sp.rotation.y = s * 0.2; pipa(bodi, [1.3, 1.16, s * 0.73], [1.32, 1.18, s * 0.85], 0.014, hitam);
    const l = new THREE.Mesh(new THREE.SphereGeometry(0.13, 22, 16), new THREE.MeshPhysicalMaterial({ color: "#fffbe8", emissive: "#fff1c4", emissiveIntensity: 0.75, roughness: 0.1, clearcoat: 1 })); l.scale.set(0.42, 0.78, 1.35); l.position.set(1.655, 0.82, s * 0.5); bodi.add(l);
    const sein = new THREE.Mesh(new THREE.SphereGeometry(0.05, 14, 10), bahan("#ff9d2a", { emissive: "#ff7a00", emissiveIntensity: 0.4 })); sein.scale.set(0.5, 1, 1.1); sein.position.set(1.675, 0.8, s * 0.665); bodi.add(sein);
  }
  kotak(bodi, [0.12, 0.2, 1.5], [1.66, 0.42, 0], hitam); kotak(bodi, [0.02, 0.09, 0.62], [1.722, 0.44, 0], bahan("#111")); kotak(bodi, [0.015, 0.1, 0.3], [1.735, 0.42, 0], bahan("#f3f3ee"));
  kotak(bodi, [0.03, 0.11, 0.66], [1.705, 0.82, 0], hitam); kotak(bodi, [0.035, 0.018, 0.62], [1.71, 0.82, 0], krom);
  // bak kayu-baja berusuk
  kotak(bodi, [2.02, 0.07, 1.5], [-0.93, 0.66, 0], abu); for (const z of [-0.36, 0.36]) kotak(bodi, [2.3, 0.13, 0.1], [-0.75, 0.55, z], hitam);
  for (const s of [-1, 1]) { kotak(bodi, [2.02, 0.36, 0.035], [-0.93, 0.87, s * 0.74], cat); kotak(bodi, [2.04, 0.045, 0.06], [-0.93, 1.05, s * 0.74], cat); for (let i = 0; i < 6; i++) if (s < 0 || i === 0 || i === 5) kotak(bodi, [0.045, 0.34, 0.05], [-1.9 + i * 0.388, 0.87, s * 0.752], cat); for (const x of [-1.55, -0.3]) kotak(bodi, [0.05, 0.08, 0.02], [x, 0.71, s * 0.77], krom); }
  kotak(bodi, [0.035, 0.36, 1.5], [-1.93, 0.87, 0], cat); kotak(bodi, [0.035, 0.36, 1.5], [0.07, 0.87, 0], cat);
  for (const y of [1.2, 1.42]) pipa(bodi, [0.07, y, -0.68], [0.07, y, 0.68], 0.02, hitam); for (const z of [-0.68, 0, 0.68]) pipa(bodi, [0.07, 1.04, z], [0.07, 1.44, z], 0.02, hitam);
  for (const s of [-1, 1]) kotak(bodi, [0.03, 0.15, 0.13], [-1.955, 0.74, s * 0.6], bahan("#d3201f", { emissive: "#a00", emissiveIntensity: 0.4 }));
  const teks = new THREE.Mesh(new THREE.PlaneGeometry(1.2, 0.2), new THREE.MeshBasicMaterial({ transparent: true, map: textureOf(768, 128, (c) => { c.fillStyle = "#c8232c"; c.font = "104px 'Archivo Black', sans-serif"; c.textAlign = "center"; c.fillText("GRAN MAX", 384, 100); }) })); teks.position.set(-0.93, 0.87, 0.765); bodi.add(teks);
  for (const s of [-1, 1]) kotak(bodi, [0.03, 0.26, 0.24], [-1.62, 0.38, s * 0.6], hitam);
  const rd: THREE.Object3D[] = [];
  for (const x of [-1.2, 0.98]) for (const s of [-1, 1]) { const w = roda(0.33, 0.19, 5); w.position.set(x, 0.33, s * 0.62); g.add(w); rd.push(w); const pl = mesh(w, new THREE.CylinderGeometry(0.17, 0.2, 0.05, 28), krom, [0, 0, s * 0.045]); pl.rotation.x = (s * Math.PI) / 2; }
  return { g, bodi, roda: rd };
};
void clamp;
