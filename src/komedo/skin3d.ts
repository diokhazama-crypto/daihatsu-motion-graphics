import * as THREE from "three";
import { random } from "remotion";

// Balok kulit terbelah. y=0 permukaan kulit, z=0 bidang potong (depan), pori di x=0.
const clamp = (v: number, a = 0, b = 1) => Math.max(a, Math.min(b, v));
export const ss = (t: number, a: number, b: number) => { const k = clamp((t - a) / (b - a)); return k * k * (3 - 2 * k); };
const lerp = THREE.MathUtils.lerp;
const W = 3.15, DEPTH = 3, BOT = -4.1;
const PROF: [number, number][] = [[0.06, 0.56], [-0.12, 0.43], [-0.4, 0.36], [-0.9, 0.43], [-1.5, 0.45], [-2.1, 0.33], [-2.6, 0.3], [-2.95, 0.36], [-3.2, 0.24], [-3.3, 0.02]];
const curve = new THREE.CatmullRomCurve3(PROF.map(([y, r]) => new THREE.Vector3(r, y, 0)));
const PTS = curve.getPoints(90);
export const R = (y: number) => { if (y >= PTS[0].y) return PTS[0].x; for (let i = 1; i < PTS.length; i++) if (PTS[i].y <= y) { const a = PTS[i - 1], b = PTS[i]; return Math.max(0, lerp(a.x, b.x, (a.y - y) / (a.y - b.y || 1))); } return 0; };
const top = (x: number) => 0.045 * Math.sin(x * 2.1 + 1) + 0.025 * Math.sin(x * 5.3);
const e1 = (x: number) => -0.2 + 0.03 * Math.sin(x * 4);
const e2 = (x: number) => -1.02 + 0.13 * Math.sin(x * 3.4 + 0.6);
const e3 = (x: number) => -3.15 + 0.12 * Math.sin(x * 1.7);
const mat = (c: string, rough = 0.6, o: THREE.MeshStandardMaterialParameters = {}) => new THREE.MeshStandardMaterial({ color: c, roughness: rough, ...o });

const GLAND = new THREE.Vector3(1.38, -1.62, 0.02);
const DUCT = new THREE.CatmullRomCurve3([GLAND.clone(), new THREE.Vector3(0.85, -1.3, 0.12), new THREE.Vector3(0.42, -1.12, 0.1), new THREE.Vector3(0.05, -0.95, 0.05)]);
export const ANCHOR = { gland: [1.75, -1.5, 0.45], plug: [0.3, -0.45, 0.3], tip: [0, 0.12, 0.15], cell: [-0.2, -0.62, 0.36] } as Record<string, number[]>;

const textSprite = (s: string) => {
  const c = document.createElement("canvas"); c.width = c.height = 256; const g = c.getContext("2d")!;
  g.font = "800 120px Montserrat"; g.fillStyle = "#fff"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("O", 112, 128); g.font = "800 74px Montserrat"; g.fillText("2", 184, 166);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  return new THREE.Sprite(new THREE.SpriteMaterial({ map: t, depthTest: false }));
};

export const cameraAt = (t: number, cam: THREE.PerspectiveCamera) => {
  const keys = [ // t, sudut, tinggi, jarak, target x,y
    [1.4, -0.5, 2.6, 15.5, 0, -1.55], [3.6, -0.16, 1.7, 14.2, 0.1, -1.4], [4.6, 0.12, 1.1, 9.4, 0.12, -0.95], [6.0, 0.24, 1.3, 8.4, 0.05, -0.62],
    [6.9, 0.06, 1.9, 7.6, 0, -0.1], [8.0, -0.12, 2.2, 7.8, 0, -0.15], [9.0, -0.34, 4.3, 14.8, 0, -1.35], [10.2, -0.22, 4.1, 14.4, 0, -1.35],
  ];
  let i = 0; while (i < keys.length - 2 && t > keys[i + 1][0]) i++;
  const k = ss(t, keys[i][0], keys[i + 1][0]);
  const [, a, h, d, x, y] = keys[i].map((v, j) => lerp(v, keys[i + 1][j], k));
  cam.position.set(x + Math.sin(a) * d, y + h, Math.cos(a) * d); cam.lookAt(x, y, -0.5);
  cam.setViewOffset(1080, 1920, 0, -170, 1080, 1920); // turunkan objek, ruang judul di atas
  cam.updateMatrixWorld(); cam.updateProjectionMatrix();
};

export const createSkin = (canvas: HTMLCanvasElement) => {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true });
  renderer.setPixelRatio(1); renderer.setSize(1080, 1920, false);
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFShadowMap;
  const scene = new THREE.Scene(); const cam = new THREE.PerspectiveCamera(30, 1080 / 1920, 0.1, 60);
  scene.add(new THREE.HemisphereLight("#fff4ea", "#c98a90", 1.75));
  const sun = new THREE.DirectionalLight("#fff1dc", 2.5); sun.position.set(-4, 7, 7); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.radius = 5; sun.shadow.bias = -0.0006; sun.shadow.normalBias = 0.02;
  Object.assign(sun.shadow.camera, { left: -5, right: 5, top: 5, bottom: -5, near: 1, far: 22 }); scene.add(sun);
  const rim = new THREE.DirectionalLight("#8fd3ff", 1.0); rim.position.set(6, 3, -2); scene.add(rim);
  const add = (g: THREE.BufferGeometry, m: THREE.Material, p?: THREE.Vector3 | number[], cast = true) => { const o = new THREE.Mesh(g, m); if (p) o.position.set(...((Array.isArray(p) ? p : p.toArray()) as [number, number, number])); o.castShadow = cast; o.receiveShadow = true; scene.add(o); return o; };

  // --- lapisan: irisan-irisan tipis supaya rongga pori benar-benar cekung
  const layers: [(x: number) => number, (x: number) => number, string][] = [[top, e1, "#FFD9BD"], [e1, e2, "#F59B8B"], [e2, e3, "#F7B6A4"], [e3, () => BOT, "#FFD66E"]];
  const slab = (up: (x: number) => number, lo: (x: number) => number, x0: number, x1: number, z: number, d: number, m: THREE.Material, hole: number) => {
    // hole: 0 = tanpa pori, -1/1 = sisi kiri/kanan pori
    const s = new THREE.Shape(); const pts: [number, number][] = []; const N = 40;
    const edge = (y: number) => { const r = R(y); return Math.sqrt(Math.max(0, r * r - z * z)); };
    if (hole === 0) { for (let i = 0; i <= N; i++) { const x = lerp(x0, x1, i / N); pts.push([x, up(x)]); } for (let i = N; i >= 0; i--) { const x = lerp(x0, x1, i / N); pts.push([x, lo(x)]); } }
    else {
      const yT = up(hole * 0.4), yB = lo(hole * 0.3); const eT = edge(yT), eB = edge(yB);
      for (let i = 0; i <= N; i++) { const x = hole * lerp(W, eT, i / N); pts.push([x, lerp(up(x), yT, ss(i / N, 0.75, 1))]); }
      for (let i = 1; i <= 24; i++) { const y = lerp(yT, yB, i / 24); pts.push([hole * edge(y), y]); }
      for (let i = 1; i <= N; i++) { const x = hole * lerp(eB, W, i / N); pts.push([x, lerp(yB, lo(x), ss(i / N, 0, 0.25))]); }
    }
    pts.forEach(([x, y], i) => (i ? s.lineTo(x, y) : s.moveTo(x, y)));
    add(new THREE.ExtrudeGeometry(s, { depth: d, bevelEnabled: false }), m, [0, 0, z - d]);
  };
  const SL = 16, RM = 0.58;
  layers.forEach(([u, l, c]) => { const m = mat(c, 0.62); for (let i = 0; i < SL; i++) { const z = (-RM * i) / SL; [-1, 1].forEach((h) => slab(u, l, 0, 0, z, RM / SL, m, h)); } slab(u, l, -W, W, -RM, DEPTH - RM, m, 0); });
  // dinding folikel
  const wall = PTS.map((p) => new THREE.Vector2(Math.max(0.001, p.x * 0.99), p.y));
  add(new THREE.LatheGeometry(wall, 48, Math.PI / 2, Math.PI), mat("#E8776F", 0.5, { side: THREE.DoubleSide }), undefined, false);
  [-1, 1].forEach((h) => add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(PTS.filter((_, i) => i % 5 === 0).map((p) => new THREE.Vector3(h * p.x, p.y, 0))), 80, 0.035, 8), mat("#D9605F", 0.5)));

  // --- sel epidermis pada bidang potong
  const cellG = new THREE.SphereGeometry(1, 16, 12); const dummy = new THREE.Object3D();
  const inst = (n: number, m: THREE.Material, f: (i: number, o: THREE.Object3D) => string | null) => {
    const im = new THREE.InstancedMesh(cellG, m, n); im.castShadow = im.receiveShadow = true; const col = new THREE.Color();
    for (let i = 0; i < n; i++) { dummy.rotation.set(0, 0, 0); const c = f(i, dummy); if (!c) dummy.scale.setScalar(0); dummy.updateMatrix(); im.setMatrixAt(i, dummy.matrix); im.setColorAt(i, col.set(c ?? "#fff")); } scene.add(im); return im;
  };
  const cols = 25, rows = 5;
  const cell = (i: number) => { const r = Math.floor(i / cols), c = i % cols; const x = -W + 0.13 + (c + (r % 2) * 0.5) * 0.25; const k = (r + 0.5) / rows; const y = lerp(e1(x) - 0.01, e2(x) + 0.02, k); return { x, y, ok: Math.abs(x) > R(y) + 0.14 && x < W - 0.1, k }; };
  inst(cols * rows, mat("#fff", 0.45), (i, o) => { const { x, y, ok, k } = cell(i); o.position.set(x, y, 0.01); o.scale.set(0.115, 0.068 + k * 0.012, 0.06); return ok ? ["#FFB9A6", "#FFAA9B", "#F99C92", "#F48D88", "#EC7C7F"][Math.round(k * 5 - 0.5)] : null; });
  inst(cols * rows, mat("#C2476A", 0.4), (i, o) => { const { x, y, ok } = cell(i); o.position.set(x, y, 0.065); o.scale.set(0.034, 0.026, 0.018); return ok ? "#fff" : null; });
  // sel lemak
  inst(56, mat("#fff", 0.35), (i, o) => { const r = Math.floor(i / 14); const x = -W + 0.24 + (i % 14 + (r % 2) * 0.5) * 0.45; const y = -3.42 - r * 0.29; o.position.set(x, y, -0.05); o.scale.set(0.23, 0.2, 0.17); return r < 3 && x < W - 0.12 && y < e3(x) - 0.12 ? ["#FFE08A", "#FFD25E", "#FFE9A8"][i % 3] : null; });
  // kolagen + pembuluh
  const tube = (p: number[][], r: number, c: string) => add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(p.map((q) => new THREE.Vector3(q[0], q[1], q[2] ?? 0))), 70, r, 10), mat(c, 0.35));
  for (let i = 0; i < 16; i++) { const s = i % 2 ? 1 : -1; const x = s * (0.75 + random(`c${i}`) * 1.5), y = -1.35 - random(`d${i}`) * 1.55; if (s > 0 && y > -2.5) continue; tube([[x, y], [x + 0.2, y + 0.07], [x + 0.4, y - 0.05], [x + 0.6, y + 0.04]].map((q) => [Math.max(-W + 0.05, Math.min(W - 0.05, q[0])), q[1], 0]), 0.022, "#FBD3C6"); }
  tube([[-W, -2.75], [-2.3, -2.55], [-1.5, -2.8], [-0.7, -3.0], [-0.1, -3.42], [0.8, -3.0], [1.8, -2.75], [W, -2.95]], 0.075, "#E0394B");
  tube([[-W, -2.98], [-2.2, -2.8], [-1.4, -3.05], [-0.6, -3.2], [0, -3.62], [0.9, -3.2], [1.9, -2.98], [W, -3.15]], 0.06, "#4D7BD6");
  tube([[-1.9, -2.66], [-1.7, -2.1], [-1.9, -1.6], [-1.65, -1.25]], 0.04, "#E0394B");
  // rambut halus
  tube([[-0.02, -3.1, -0.02], [-0.03, -2.2, -0.05], [-0.1, -1.2, -0.12], [-0.2, -0.3, -0.2], [-0.3, 0.3, -0.2], [-0.5, 0.68, -0.12]], 0.03, "#5A3A32");
  add(new THREE.SphereGeometry(0.19, 24, 18), mat("#7A4A3E"), [0, -3.05, 0]).scale.y = 1.15;
  // pori lain di permukaan
  for (let i = 0; i < 12; i++) { const x = -2.7 + random(`px${i}`) * 5.4, z = -0.85 - random(`pz${i}`) * 1.95; const p = add(new THREE.SphereGeometry(0.075, 14, 10), mat("#D98F78"), [x, top(x) - 0.005, z], false); p.scale.y = 0.18; }

  // --- kelenjar minyak
  const gland = new THREE.Group(); scene.add(gland); const gm = mat("#FFC23D", 0.22, { emissive: "#F08A00", emissiveIntensity: 0.12 });
  [[0, 0, 0.42], [0.42, 0.16, 0.34], [0.38, -0.32, 0.36], [-0.05, -0.42, 0.33], [0.72, -0.1, 0.3], [0.2, 0.36, 0.28], [0.5, -0.62, 0.24]].forEach(([x, y, r]) => { const m = new THREE.Mesh(new THREE.SphereGeometry(r, 32, 24), gm); m.position.set(x, y, 0); m.scale.z = 0.8; m.castShadow = m.receiveShadow = true; gland.add(m); });
  gland.position.copy(GLAND); add(new THREE.TubeGeometry(DUCT, 40, 0.11, 14), gm);

  // --- partikel sebum & sel mati
  const dropM = mat("#FFD13B", 0.12, { emissive: "#FF9D00", emissiveIntensity: 0.28 });
  const ND = 34, NC = 22;
  const drops = Array.from({ length: ND }, () => add(new THREE.SphereGeometry(1, 18, 14), dropM));
  const flakes = Array.from({ length: NC }, (_, i) => { const m = add(cellG, mat(["#FFF0E2", "#F6D9C6", "#EBC6B2"][i % 3], 0.7)); m.scale.set(0.1, 0.028, 0.075); return m; });
  // --- sumbatan
  const PN = 44, PS = 40; const plugG = new THREE.LatheGeometry(Array.from({ length: PN + 1 }, () => new THREE.Vector2(0.1, 0)), PS);
  plugG.setAttribute("color", new THREE.BufferAttribute(new Float32Array(plugG.attributes.position.count * 3), 3));
  const plug = add(plugG, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.38 }));
  const cA = new THREE.Color("#FBE3A6"), cB = new THREE.Color("#F0BE68"), cD = new THREE.Color("#241611"), cM = new THREE.Color("#8A4B22"), tmp = new THREE.Color();
  // --- oksigen
  const ox = Array.from({ length: 7 }, () => { const g = new THREE.Group(); const m = mat("#39A9F0", 0.15, { emissive: "#0B6DC4", emissiveIntensity: 0.25 }); [-0.12, 0.12].forEach((x) => { const s = new THREE.Mesh(new THREE.SphereGeometry(0.17, 26, 20), m); s.position.x = x; s.castShadow = true; g.add(s); }); const l = textSprite("O₂"); l.scale.setScalar(0.36); l.position.z = 0.25; g.add(l); scene.add(g); return g; });

  const draw = (t: number) => {
    const fill = ss(t, 3.7, 5.9), dark = ss(t, 6.5, 7.9);
    gland.scale.setScalar(1 + 0.045 * Math.sin(t * 7)); gm.emissiveIntensity = 0.12 + 0.35 * ss(t, 2.1, 2.6) * (1 - ss(t, 4, 5)) * (0.6 + 0.4 * Math.sin(t * 7));
    drops.forEach((m, i) => { // kelenjar -> saluran -> naik
      const born = 1.7 + i * 0.125, u = (t - born) / 1.5; const limit = -1.35; m.visible = u > 0 && born < 5.6;
      if (!m.visible) return; const a = clamp(u / 0.42); const p = DUCT.getPoint(a); const jx = (random(`jx${i}`) - 0.5) * 0.42;
      if (u > 0.42) { const v = (u - 0.42) / 0.58; const topY = fill > 0.05 ? lerp(0.05, -0.25, fill) : 0.12; p.x = lerp(p.x, jx, clamp(v * 2)); p.y = -0.95 + clamp(v) * (topY + 0.95); p.z = lerp(0.05, 0.12, clamp(v)); if (born > 4.5) p.y = lerp(-0.95, limit - random(`q${i}`) * 0.8, clamp(v)); }
      const s = (0.062 + random(`s${i}`) * 0.045) * clamp(u * 6); const gone = born <= 4.5 ? 1 - ss(u, 0.98, 1.25) : 1; m.scale.set(s * gone, s * gone * 1.12, s * gone); m.position.copy(p);
      if (s * gone < 0.001) m.visible = false;
    });
    flakes.forEach((m, i) => { // sel mati lepas dari dinding lalu terkumpul
      const born = 3.65 + i * 0.075; const u = clamp((t - born) / 1.1); const side = i % 2 ? 1 : -1; const y0 = -0.25 - random(`fy${i}`) * 0.95; const y1 = -0.08 - (i / NC) * 1.05; const e = u * u * (3 - 2 * u);
      const x = lerp(side * R(y0) * 0.95, (random(`fx${i}`) - 0.5) * 1.3 * R(y1), e); m.visible = u > 0;
      const zz = Math.sqrt(Math.max(0, (R(y1) * 0.95) ** 2 - x * x)); m.position.set(x, lerp(y0, y1, e), lerp(0.05, zz * 0.98, e)); m.rotation.set(0.3 + (1 - e) * 5, Math.atan2(x, zz || 1) * e, side * (0.4 + (1 - e) * 3 + i));
      (m.material as THREE.MeshStandardMaterial).color.set(["#FFF0E2", "#F6D9C6", "#EBC6B2"][i % 3]).lerp(cD, dark * ss(m.position.y, -0.55, -0.12));
    });
    plug.visible = fill > 0.01; const pos = plugG.attributes.position as THREE.BufferAttribute, col = plugG.attributes.color as THREE.BufferAttribute;
    const y0 = -1.28, y1 = lerp(-1.1, 0.1, fill); let n = 0;
    for (let s = 0; s <= PS; s++) for (let j = 0; j <= PN; j++, n++) {
      const k = j / PN, a = (s / PS) * Math.PI * 2; const y = lerp(y0, y1, 0.5 - 0.5 * Math.cos(k * Math.PI)); const cap = Math.sqrt(Math.max(0, 1 - Math.abs(2 * k - 1) ** 7));
      const r = R(Math.min(y, -0.05)) * 0.94 * cap * lerp(0.75, 1, fill) + 0.012 * Math.sin(a * 5 + y * 14) * cap; const dome = 0.09 * ss(y, y1 - 0.12, y1) * (1 - ss(r, 0, 0.35));
      pos.setXYZ(n, Math.sin(a) * r, y + dome, Math.cos(a) * r);
      const d = dark * ss(y, lerp(0.1, -0.5, dark), 0.0); tmp.copy(cB).lerp(cA, 0.5 + 0.5 * Math.sin(y * 17 + a * 3)); tmp.lerp(cM, clamp(d * 2)).lerp(cD, clamp(d * 2 - 0.7)); col.setXYZ(n, tmp.r, tmp.g, tmp.b);
    }
    pos.needsUpdate = col.needsUpdate = true; plugG.computeVertexNormals();
    ox.forEach((g, i) => { const born = 5.95 + i * 0.13, u = (t - born) / 0.95; g.visible = u > 0 && u < 1.08; if (!g.visible) return; const a = (i - 3) * 0.42; const k = u * u; g.position.set(lerp(a * 1.0, a * 0.12, k), lerp(0.95 + (i % 2) * 0.32, 0.2, k), lerp(0.9, 0.12, k)); g.rotation.z = Math.sin(t * 5 + i) * 0.3; g.scale.setScalar(0.72 * clamp(u * 5) * (1 - ss(u, 0.92, 1.12))); });
    cameraAt(t, cam); renderer.render(scene, cam);
  };
  return { draw };
};
