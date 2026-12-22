import * as THREE from "three";
import { random, staticFile } from "remotion";
import { GLTFLoader } from "three/examples/jsm/loaders/GLTFLoader.js";
import { RoundedBoxGeometry } from "three/examples/jsm/geometries/RoundedBoxGeometry.js";
import { VRM, VRMLoaderPlugin, VRMUtils } from "@pixiv/three-vrm";

export type V3 = [number, number, number];
export const v3 = (a: V3) => new THREE.Vector3(...a);
export const FPS = 60;
export const ss = (t: number, a: number, b: number) => { const k = Math.max(0, Math.min(1, (t - a) / (b - a))); return k * k * (3 - 2 * k); };
export const lerp = THREE.MathUtils.lerp;
export const B = { cuci: 2.3, lembap: 4.9, spf: 7.4, akhir: 9.8, end: 12 }; // awal tiap babak (detik)

// ---------------------------------------------------------------- pose tangan
// p: pergelangan relatif ke tulang kepala; f: arah jari; n: arah telapak; c: tekukan jari. x>0 = tangan kiri tokoh
export type Hand = { p: V3; f: V3; n: V3; c: number };
type Pose = { t: number; L: Hand; R: Hand };
export const mir = (h: Hand): Hand => ({ p: [-h.p[0], h.p[1], h.p[2]], f: [-h.f[0], h.f[1], h.f[2]], n: [-h.n[0], h.n[1], h.n[2]], c: h.c });
export const clasp: Hand = { p: [0.075, -0.4, 0.17], f: [-0.75, -0.45, 0.35], n: [-0.3, -0.2, -1], c: 0.35 };
export const cheek: Hand = { p: [0.094, -0.088, 0.078], f: [-0.14, 1, 0.1], n: [-0.9, 0, -0.42], c: 0.16 };
export const rest: Hand = { p: [0.12, -0.36, 0.17], f: [-0.8, 0.1, 0.4], n: [-0.2, 0.1, -1], c: 0.35 };
export const dab: Hand = { p: [0.08, -0.082, 0.112], f: [-0.3, 0.95, -0.02], n: [-0.75, 0, -0.65], c: 0.3 };
export const show: Hand = { p: [0.165, -0.2, 0.2], f: [0.2, 0.45, 0.75], n: [-0.35, 0.85, -0.1], c: 0.18 };
export const sunUp: Hand = { p: [0.178, 0.0, 0.19], f: [0.22, 0.97, 0.05], n: [-0.1, 0.1, 1], c: 0.12 };
export const flower: Hand = { p: [0.052, -0.115, 0.095], f: [0.62, 0.78, -0.05], n: [-0.62, 0.62, -0.3], c: 0.14 };
const POSES: Pose[] = [
  { t: 0, L: clasp, R: mir(clasp) }, { t: B.cuci - 0.25, L: clasp, R: mir(clasp) },
  { t: B.cuci + 0.4, L: cheek, R: mir(cheek) }, { t: B.lembap - 0.25, L: cheek, R: mir(cheek) },
  { t: B.lembap + 0.45, L: show, R: mir(dab) }, { t: B.spf - 0.2, L: show, R: mir(dab) },
  { t: B.spf + 0.5, L: sunUp, R: mir(rest) }, { t: B.akhir - 0.2, L: sunUp, R: mir(rest) },
  { t: B.akhir + 0.45, L: flower, R: mir(flower) }, { t: 99, L: flower, R: mir(flower) },
];
const handAt = (t: number, k: "L" | "R"): Hand => {
  let i = 0; while (i < POSES.length - 2 && t > POSES[i + 1].t) i++;
  const u = ss(t, POSES[i].t, POSES[i + 1].t), a = POSES[i][k], b = POSES[i + 1][k];
  const m = (x: V3, y: V3) => x.map((q, j) => lerp(q, y[j], u)) as V3;
  const h = { p: m(a.p, b.p), f: m(a.f, b.f), n: m(a.n, b.n), c: lerp(a.c, b.c, u) };
  if (a !== b) h.p[2] += Math.sin(u * Math.PI) * 0.06; // ayunan ke depan supaya tidak menembus badan
  const w = ss(t, B.cuci + 0.35, B.cuci + 0.6) * (1 - ss(t, B.lembap - 0.4, B.lembap - 0.2)); const s = k === "L" ? 1 : -1;
  h.p[0] += s * Math.cos(t * 9) * 0.007 * w; h.p[1] += Math.sin(t * 9) * 0.014 * w;
  const d = k === "R" ? ss(t, B.lembap + 0.4, B.lembap + 0.6) * (1 - ss(t, B.spf - 0.4, B.spf - 0.2)) : 0; h.p[0] -= Math.abs(Math.sin(t * 5.5)) * 0.016 * d; h.p[1] += Math.cos(t * 5.5) * 0.006 * d;
  if (k === "L") { const g = ss(t, B.spf + 0.4, B.spf + 0.8) * (1 - ss(t, B.akhir - 0.3, B.akhir)); h.f[0] += Math.sin(t * 4) * 0.12 * g; }
  return h;
};

// ---------------------------------------------------------------- bahan
export const fresnel = (inner: string, edge: string, a0: number, a1: number, p = 2.4) => new THREE.ShaderMaterial({
  transparent: true, depthWrite: false, uniforms: { i: { value: new THREE.Color(inner) }, e: { value: new THREE.Color(edge) }, k: { value: 1 } },
  vertexShader: "varying vec3 n;varying vec3 v;void main(){vec4 m=modelViewMatrix*instance0()*vec4(position,1.);n=normalize(normalMatrix*mat3(instance0())*normal);v=normalize(-m.xyz);gl_Position=projectionMatrix*m;}".replace("void main", "\n#ifdef USE_INSTANCING\nmat4 instance0(){return instanceMatrix;}\n#else\nmat4 instance0(){return mat4(1.);}\n#endif\nvoid main"),
  fragmentShader: `varying vec3 n;varying vec3 v;uniform vec3 i,e;uniform float k;void main(){float f=pow(1.-max(dot(normalize(n),normalize(v)),0.),${p.toFixed(1)});vec3 r=.5+.5*cos(6.28*(f*.9+vec3(0.,.33,.67)));vec3 c=mix(i,mix(e,r,.22),f);float s=pow(max(dot(normalize(n),normalize(vec3(-.45,.7,.6))),0.),60.);gl_FragColor=vec4(c+s,clamp((mix(${a0.toFixed(2)},${a1.toFixed(2)},f)+s)*k,0.,1.));\n#include <colorspace_fragment>\n}`,
});
export const std = (c: string, r = 0.5, o: THREE.MeshStandardMaterialParameters = {}) => new THREE.MeshStandardMaterial({ color: c, roughness: r, ...o });
export const lights = (s: THREE.Scene, k = 1) => { s.add(new THREE.HemisphereLight("#fff6fb", "#f3b7c4", 2.0 * k)); const d = new THREE.DirectionalLight("#ffe2bd", 2.4 * k); d.position.set(2, 3, 2.5); s.add(d); };
export const label = (a: string, b: string, c: string) => { const cv = document.createElement("canvas"); cv.width = 1024; cv.height = 256; const g = cv.getContext("2d")!; g.fillStyle = c; g.textAlign = "center"; g.font = "italic 700 92px 'Playfair Display'"; g.fillText(a, 512, 120); g.font = "700 38px Montserrat"; g.fillText(b, 512, 186); const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return new THREE.MeshBasicMaterial({ map: t, transparent: true }); };

export const starShape = () => { const s = new THREE.Shape(); for (let i = 0; i < 4; i++) { const a = (i * Math.PI) / 2, n = a + Math.PI / 2; if (!i) s.moveTo(1, 0); s.quadraticCurveTo(0.08 * Math.cos(a + Math.PI / 4), 0.08 * Math.sin(a + Math.PI / 4), Math.cos(n), Math.sin(n)); } return new THREE.ShapeGeometry(s, 10); };

// bunga: instanced; kelopak = bola pipih
export const flowers = (scene: THREE.Scene, list: { p: V3; s: number; c: string }[], stem = true) => {
  const pg = new THREE.SphereGeometry(1, 14, 10); pg.scale(0.5, 0.13, 0.36); pg.translate(0.52, 0, 0);
  const pm = new THREE.InstancedMesh(pg, std("#fff", 0.6), list.length * 6), cm = new THREE.InstancedMesh(new THREE.SphereGeometry(0.24, 12, 10), std("#FFD35C", 0.5), list.length), sm = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.045, 0.05, 1, 6).translate(0, -0.5, 0), std("#8CC48A", 0.7), list.length);
  scene.add(pm, cm); if (stem) scene.add(sm); const o = new THREE.Object3D(), q = new THREE.Object3D(); q.add(o); const col = new THREE.Color();
  list.forEach((f, i) => { for (let j = 0; j < 6; j++) pm.setColorAt(i * 6 + j, col.set(f.c).offsetHSL(0, 0, (j % 2) * 0.025)); });
  return (t: number) => {
    list.forEach((f, i) => { const w = Math.sin(t * 1.7 + f.p[0] * 2.5 + i) * 0.13;
      q.position.set(f.p[0] + w * f.s, f.p[1], f.p[2]); q.rotation.set(0.85 + random(`r${i}`) * 0.4, random(`y${i}`) * 0.8 - 0.4, w); q.scale.setScalar(f.s);
      for (let j = 0; j < 6; j++) { o.rotation.set(0, (j * Math.PI) / 3, 0.28); q.updateMatrixWorld(true); pm.setMatrixAt(i * 6 + j, o.matrixWorld); }
      o.rotation.set(0, 0, 0); q.updateMatrixWorld(true); cm.setMatrixAt(i, o.matrixWorld); q.rotation.set(0, 0, w * 0.6); q.scale.set(f.s, f.s * 3.4, f.s); q.updateMatrixWorld(true); sm.setMatrixAt(i, o.matrixWorld); });
    [pm, cm, sm].forEach((m) => (m.instanceMatrix.needsUpdate = true));
  };
};
export const PINKS = ["#FFB3CC", "#FFFFFF", "#FFD9E6", "#D9C6FF", "#FFE3B8", "#FF8FB3"];

export const createWorld = async (cv: { bg: HTMLCanvasElement; ch: HTMLCanvasElement; fg: HTMLCanvasElement }) => {
  const mk = (c: HTMLCanvasElement, w: number, h: number) => { const r = new THREE.WebGLRenderer({ canvas: c, alpha: true, antialias: true, preserveDrawingBuffer: true }); r.setSize(w, h, false); return r; };
  const rb = mk(cv.bg, 540, 960), rc = mk(cv.ch, 1080, 1920), rf = mk(cv.fg, 540, 960);
  const sb = new THREE.Scene(), sc = new THREE.Scene(), sf = new THREE.Scene(); const cam = new THREE.PerspectiveCamera(26, 9 / 16, 0.05, 60);
  lights(sb); lights(sf);

  // ---- latar: padang bunga, bukit, awan, gerbang bunga
  const hill = (c: string, x: number, y: number, z: number, r: number, sy: number) => { const m = new THREE.Mesh(new THREE.SphereGeometry(r, 48, 24), std(c, 0.9)); m.scale.y = sy; m.position.set(x, y, z); sb.add(m); };
  hill("#CDE9C2", 0, -1.4, -5, 7, 0.32); hill("#C2E3D0", -7, -1.2, -13, 8, 0.4); hill("#D5D8F2", 6, -1.2, -16, 9, 0.42); hill("#E9D3EE", -2, -1.4, -22, 13, 0.36);
  const cloudM = new THREE.MeshStandardMaterial({ color: "#ffffff", roughness: 1, emissive: "#FFD9E4", emissiveIntensity: 0.35 }); const clouds: THREE.Group[] = [];
  [[-3.4, 4.6, -15, 1], [2.9, 5.9, -17, 1.25], [0.4, 3.5, -19, 1.1], [4.4, 3.4, -15, 0.7]].forEach(([x, y, z, s], i) => { const g = new THREE.Group(); for (let j = 0; j < 7; j++) { const m = new THREE.Mesh(new THREE.SphereGeometry(0.42 + random(`c${i}${j}`) * 0.4, 20, 14), cloudM); m.position.set((j - 3) * 0.48, random(`d${i}${j}`) * 0.45 + (3 - Math.abs(j - 3)) * 0.14, random(`e${i}${j}`) * 0.4); g.add(m); } g.position.set(x, y, z); g.scale.setScalar(s); clouds.push(g); sb.add(g); });
  const field = Array.from({ length: 330 }, (_, i) => { const z = -0.9 - Math.pow(random(`fz${i}`), 1.5) * 7; return { p: [(random(`fx${i}`) - 0.5) * (2.6 + Math.abs(z) * 1.1), 0.62 + random(`fy${i}`) * 0.24 + Math.abs(z) * 0.055, z] as V3, s: 0.075 + random(`fs${i}`) * 0.07, c: PINKS[i % 6] }; });
  const arch = Array.from({ length: 130 }, (_, i) => { const a = (i / 129) * Math.PI; const r = 0.92 + (random(`ar${i}`) - 0.5) * 0.2; return { p: [Math.cos(a) * r, 1.02 + Math.sin(a) * r * 1.08, -1.5 + (random(`az${i}`) - 0.5) * 0.25] as V3, s: 0.07 + random(`as${i}`) * 0.075, c: PINKS[(i * 7) % 6] }; });
  const f1 = flowers(sb, field), f2 = flowers(sb, arch, false);
  const leaf = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 10, 8), std("#A9D8A4", 0.7), 200); const o = new THREE.Object3D(); for (let i = 0; i < 200; i++) { const a = random(`la${i}`) * Math.PI, r = 0.93 + (random(`lr${i}`) - 0.5) * 0.26; o.position.set(Math.cos(a) * r, 1.0 + Math.sin(a) * r * 1.08, -1.62 - random(`lz${i}`) * 0.1); o.rotation.set(random(`l1${i}`) * 3, random(`l2${i}`) * 3, random(`l3${i}`) * 6); o.scale.set(0.085, 0.012, 0.04); o.updateMatrix(); leaf.setMatrixAt(i, o.matrix); } sb.add(leaf);
  const near = flowers(sf, Array.from({ length: 16 }, (_, i) => ({ p: [(i % 2 ? 1 : -1) * (0.2 + random(`nx${i}`) * 0.24), 0.8 + random(`ny${i}`) * 0.12, 0.72 + random(`nz${i}`) * 0.2] as V3, s: 0.05 + random(`ns${i}`) * 0.025, c: PINKS[i % 6] })));

  // ---- kelopak beterbangan (di depan & sekitar tokoh)
  const petG = new THREE.SphereGeometry(1, 12, 8); petG.scale(1, 0.1, 0.62); const NP = 46; const pet = new THREE.InstancedMesh(petG, new THREE.MeshBasicMaterial({ color: "#fff" }), NP); const cc = new THREE.Color(); for (let i = 0; i < NP; i++) pet.setColorAt(i, cc.set(["#FFB0C9", "#FFD3E0", "#FF94B7", "#FFF"][i % 4])); sc.add(pet); pet.frustumCulled = false;

  // ---- tokoh
  const L = new GLTFLoader(); L.register((p) => new VRMLoaderPlugin(p));
  const vrm = (await L.loadAsync(staticFile("vrm/a.vrm"))).userData.vrm as VRM; VRMUtils.rotateVRM0(vrm); sc.add(vrm.scene); vrm.scene.traverse((q) => (q.frustumCulled = false));
  const amb = new THREE.AmbientLight("#ffe6ee", 1.05), key = new THREE.DirectionalLight("#fff1ea", 1.8); key.position.set(1.4, 1.6, 2.4); sc.add(amb, key);
  const H = vrm.humanoid; const bone = (n: string) => H.getNormalizedBoneNode(n as never)!;
  vrm.scene.updateMatrixWorld(true); const HEAD = bone("head").getWorldPosition(new THREE.Vector3());
  vrm.materials?.forEach((m) => { const q = m as unknown as { isMToonMaterial?: boolean; parametricRimColorFactor: THREE.Color; parametricRimFresnelPowerFactor: number; parametricRimLiftFactor: number; rimLightingMixFactor: number }; if (q.isMToonMaterial) { q.parametricRimColorFactor.set("#FFC7B0").multiplyScalar(0.55); q.parametricRimFresnelPowerFactor = 3.4; q.parametricRimLiftFactor = 0.02; q.rimLightingMixFactor = 0; } });
  const joints = [...(vrm.springBoneManager?.joints ?? [])]; const base = joints.map((j) => ({ g: j.settings.gravityPower, d: j.settings.gravityDir.clone() }));
  const look = new THREE.Object3D(); sc.add(look); if (vrm.lookAt) vrm.lookAt.target = look;

  // ---- benda ajaib
  const gold = std("#F0C48A", 0.25, { metalness: 0.35, emissive: "#C98B4A", emissiveIntensity: 0.25 });
  const mesh = (g: THREE.BufferGeometry, m: THREE.Material, p: V3 = [0, 0, 0], to: THREE.Object3D) => { const x = new THREE.Mesh(g, m); x.position.set(...p); to.add(x); return x; };
  const lathe = (p: number[][]) => new THREE.LatheGeometry(p.map(([x, y]) => new THREE.Vector2(x, y)), 48);
  const bottle = new THREE.Group(), jar = new THREE.Group(), tube = new THREE.Group(); sc.add(bottle, jar, tube);
  mesh(lathe([[0, 0], [0.027, 0], [0.03, 0.004], [0.03, 0.082], [0.026, 0.092], [0.012, 0.097], [0.012, 0.104]]), std("#BDEBE3", 0.18), [0, 0, 0], bottle); mesh(new THREE.CylinderGeometry(0.014, 0.014, 0.016, 28), gold, [0, 0.107, 0], bottle); mesh(new THREE.CylinderGeometry(0.004, 0.004, 0.02, 12), gold, [0, 0.122, 0], bottle); mesh(new RoundedBoxGeometry(0.04, 0.01, 0.016, 4, 0.004), gold, [-0.009, 0.134, 0], bottle);
  mesh(new THREE.CylinderGeometry(0.0305, 0.0305, 0.024, 40, 1, true, -0.95, 1.9), label("Cleanse", "GENTLE FOAM", "#2F6F68"), [0, 0.045, 0], bottle);
  mesh(lathe([[0, 0], [0.036, 0], [0.041, 0.005], [0.041, 0.038], [0.036, 0.042], [0, 0.042]]), std("#FFB9CC", 0.16), [0, 0, 0], jar); mesh(lathe([[0, 0.042], [0.042, 0.042], [0.043, 0.045], [0.043, 0.06], [0.04, 0.064], [0, 0.064]]), gold, [0, 0, 0], jar); mesh(new THREE.CylinderGeometry(0.0415, 0.0415, 0.03, 40, 1, true, -0.95, 1.9), label("Moisture", "LIGHT GEL", "#A23C62"), [0, 0.021, 0], jar);
  const tg = new THREE.CylinderGeometry(0.03, 0.026, 0.1, 40, 12); { const a = tg.attributes.position; for (let i = 0; i < a.count; i++) { const k = (a.getY(i) + 0.05) / 0.1; a.setZ(i, a.getZ(i) * (1 - 0.88 * k * k)); a.setX(i, a.getX(i) * (1 + 0.12 * k)); } tg.computeVertexNormals(); }
  mesh(tg, std("#FFE29A", 0.22), [0, 0.075, 0], tube); mesh(new THREE.CylinderGeometry(0.025, 0.025, 0.026, 36), gold, [0, 0.012, 0], tube); mesh(new THREE.PlaneGeometry(0.056, 0.014), label("Sunscreen", "SPF 50", "#A8650B"), [0, 0.07, 0.0275], tube);
  [bottle, jar, tube].forEach((g) => g.traverse((q) => { const m = (q as THREE.Mesh).material as THREE.MeshStandardMaterial; if (m?.isMeshStandardMaterial && m !== gold) { m.emissive.copy(m.color); m.emissiveIntensity = 0.38; } })); gold.emissive.set("#F0B878"); gold.emissiveIntensity = 0.4;
  const spec = new THREE.PointLight("#fff", 0.35, 2); spec.position.set(-0.3, 1.7, 1.2); sc.add(spec);
  // busa di pipi
  const NF = 44; const foam = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 18, 14), std("#FFFFFF", 0.35, { emissive: "#DDF3FF", emissiveIntensity: 0.35 }), NF); foam.frustumCulled = false; sc.add(foam);
  const NB = 26; const bubM = fresnel("#ffffff", "#8FD8FF", 0.06, 0.95); const bub = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 28, 20), bubM, NB); bub.frustumCulled = false; bub.renderOrder = 5; sc.add(bub);
  // krim di pipi
  const cream = [0, 1, 2].map(() => { const m = new THREE.Mesh(new THREE.SphereGeometry(1, 20, 14), std("#FFFFFF", 0.3, { emissive: "#FFE9F0", emissiveIntensity: 0.4 })); sc.add(m); return m; });
  // perisai UV + cahaya
  const shM = fresnel("#FFE9A8", "#FFB83D", 0.05, 1, 2.2); const shield = new THREE.Mesh(new THREE.SphereGeometry(1, 64, 48), shM); shield.renderOrder = 6; sc.add(shield);
  const rayM = new THREE.MeshBasicMaterial({ color: "#A77BFF", transparent: true, opacity: 0.85 }); const rays = Array.from({ length: 9 }, () => { const m = new THREE.Mesh(new THREE.CapsuleGeometry(0.0045, 0.07, 6, 12), rayM); sc.add(m); return m; });
  // kilau
  const NS = 34; const spk = new THREE.InstancedMesh(starShape(), new THREE.MeshBasicMaterial({ color: "#FFFFFF", side: THREE.DoubleSide, depthTest: true, transparent: true }), NS); spk.frustumCulled = false; spk.renderOrder = 8; sc.add(spk); for (let i = 0; i < NS; i++) spk.setColorAt(i, cc.set(["#fff", "#FFE9A8", "#FFD0E0"][i % 3]));

  // ---------------------------------------------------------------- kerangka
  const Q = () => new THREE.Quaternion(); const pw = Q(), tmp = new THREE.Vector3();
  const aim = (b: THREE.Object3D, child: THREE.Object3D, dir: THREE.Vector3) => { b.parent!.getWorldQuaternion(pw); b.quaternion.setFromUnitVectors(child.position.clone().normalize(), dir.clone().applyQuaternion(pw.invert()).normalize()); b.updateMatrixWorld(true); };
  const basis = (x: THREE.Vector3, n: THREE.Vector3) => { const X = x.clone().normalize(), Y = n.clone().addScaledVector(X, -n.dot(X)).normalize(); return new THREE.Matrix4().makeBasis(X, Y, new THREE.Vector3().crossVectors(X, Y)); };
  const arm = (side: "left" | "right", h: Hand, origin: THREE.Vector3) => {
    const u = bone(side + "UpperArm"), l = bone(side + "LowerArm"), w = bone(side + "Hand"); const s = side === "left" ? 1 : -1;
    l.quaternion.identity(); const S = u.getWorldPosition(new THREE.Vector3()); const T = origin.clone().add(v3(h.p)); const a = l.position.length(), b = w.position.length();
    const D = T.sub(S); const d = Math.min(D.length(), (a + b) * 0.995); D.normalize(); const pole = new THREE.Vector3(s * 0.55, -1, -0.12); pole.addScaledVector(D, -pole.dot(D)).normalize();
    const ca = (a * a + d * d - b * b) / (2 * a * d); const el = D.clone().multiplyScalar(ca * a).addScaledVector(pole, Math.sqrt(Math.max(0, 1 - ca * ca)) * a);
    aim(u, l, el); aim(l, w, D.clone().multiplyScalar(d).sub(el));
    // tangan: jari & telapak, separuh puntiran dibagi ke lengan bawah
    const rx = w.position.clone().normalize(); // arah jari saat istirahat
    const m = basis(v3(h.f), v3(h.n)).multiply(basis(rx, new THREE.Vector3(0, -1, 0)).invert()); const want = Q().setFromRotationMatrix(m);
    const lq = l.getWorldQuaternion(Q()).invert().multiply(want); const pr = rx.clone().multiplyScalar(tmp.set(lq.x, lq.y, lq.z).dot(rx)); const tw = new THREE.Quaternion(pr.x, pr.y, pr.z, lq.w).normalize(); if (tw.w < 0) tw.set(-tw.x, -tw.y, -tw.z, -tw.w);
    l.quaternion.multiply(Q().slerp(tw, 0.55)); l.updateMatrixWorld(true); w.quaternion.copy(l.getWorldQuaternion(Q()).invert().multiply(want)); w.updateMatrixWorld(true);
    ["Index", "Middle", "Ring", "Little"].forEach((f, i) => ["Proximal", "Intermediate", "Distal"].forEach((j, k) => { const q = H.getNormalizedBoneNode((side + f + j) as never); if (q) q.rotation.set(0, k ? 0 : -Math.sign(rx.x) * (i - 1.3) * -0.055, -Math.sign(rx.x) * h.c * (1 + i * 0.22) * (k === 1 ? 1.35 : 1)); }));
    const th = H.getNormalizedBoneNode((side + "ThumbProximal") as never); if (th) th.rotation.set(0, -Math.sign(rx.x) * 0.12, 0);
  };
  const BL = [0.55, 1.75, 5.35, 6.7, 8.9, 11.4];
  const pose = (t: number) => {
    const E = vrm.expressionManager!; const set = (n: string, v: number) => E.setValue(n, v);
    const w = ss(t, B.cuci + 0.2, B.cuci + 0.5) * (1 - ss(t, B.lembap - 0.45, B.lembap - 0.15)), sn = ss(t, B.spf + 0.1, B.spf + 0.6) * (1 - ss(t, B.akhir - 0.3, B.akhir)), fi = ss(t, B.akhir, B.akhir + 0.5), lm = ss(t, B.lembap, B.lembap + 0.4) * (1 - ss(t, B.spf - 0.2, B.spf + 0.2)), intro = 1 - ss(t, 0.15, 1.15);
    const wink = ss(t, 10.75, 10.87) * (1 - ss(t, 11.25, 11.4));
    set("blink", Math.max(w * 0.98, ...BL.map((b) => Math.max(0, 1 - Math.abs(t - b) / 0.085)))); set("blinkLeft", wink); set("relaxed", 0.35 * lm + 0.2 * w); set("happy", 0.5 * (1 - w) * (1 - wink * 0.6) * (1 - lm)); set("aa", 0.32 * sn * ss(t, B.spf + 0.4, B.spf + 0.7) * (1 - ss(t, B.spf + 1.4, B.spf + 1.8)) + 0.3 * ss(t, 10.2, 10.45) * (1 - ss(t, 11.6, 11.9)));
    const br = Math.sin(t * 2.2);
    bone("hips").rotation.set(0, intro * 0.55 + Math.sin(t * 0.9) * 0.05 - 0.12 * sn, Math.sin(t * 1.3) * 0.025);
    bone("spine").rotation.set(0.02 + br * 0.008, intro * 0.2, -Math.sin(t * 1.3) * 0.03); bone("chest").rotation.set(br * 0.012, 0, 0);
    // tulang ternormalisasi VRM0 menghadap -Z: tanda rotasi x & z terbalik
    bone("neck").rotation.set(0, -intro * 0.25 + Math.sin(t * 0.8) * 0.04, 0.05 * Math.sin(t * 1.1));
    bone("head").rotation.set(0.03 + 0.07 * w * Math.sin(t * 4.5) + 0.11 * sn, -intro * 0.2 + 0.14 * lm + 0.2 * sn, 0.05 * Math.sin(t * 1.1 + 0.4) + 0.1 * lm - 0.13 * fi + 0.05 * w * Math.sin(t * 4.5));
    vrm.scene.updateMatrixWorld(true); const h = bone("head").getWorldPosition(new THREE.Vector3()); arm("left", handAt(t, "L"), h); arm("right", handAt(t, "R"), h);
    camera(t); look.position.copy(cam.position).lerp(new THREE.Vector3(0.7, HEAD.y + 0.75, 1.3), sn * 0.75); look.updateMatrixWorld();
    const gust = 0.05 + 0.05 * Math.sin(t * 1.9) + 0.04 * Math.sin(t * 4.3 + 1) + 0.12 * intro; joints.forEach((j, i) => { j.settings.gravityDir.copy(base[i].d).multiplyScalar(Math.max(0.03, base[i].g)).add(tmp.set(-gust, 0, gust * 0.15)); j.settings.gravityPower = j.settings.gravityDir.length(); j.settings.gravityDir.normalize(); });
  };
  const camera = (t: number) => {
    const K = [[0, 0.1, 1.34, 0.085, 0.02], [2.0, -0.12, 1.5, 0.07, 0.0], [2.7, -0.1, 1.86, 0.03, 0.02], [4.7, 0.08, 1.74, 0.03, 0.01], [5.3, 0.12, 1.86, 0.02, 0.03], [7.2, -0.02, 1.74, 0.02, 0.03], [7.9, -0.2, 2.15, 0.05, 0.04], [9.6, -0.08, 2.05, 0.05, 0.04], [10.3, 0.0, 1.62, 0.035, 0], [12.2, 0.06, 1.48, 0.045, 0]];
    let i = 0; while (i < K.length - 2 && t > K[i + 1][0]) i++; const u = ss(t, K[i][0], K[i + 1][0]); const [, a, d, y, x] = K[i].map((q, j) => lerp(q, K[i + 1][j], u));
    const c = new THREE.Vector3(x, HEAD.y + y, HEAD.z); cam.position.set(c.x + Math.sin(a) * d, c.y + 0.01 + Math.sin(t * 0.8) * 0.006, c.z + Math.cos(a) * d); cam.lookAt(c); cam.setViewOffset(1080, 1920, 0, -95, 1080, 1920); cam.updateMatrixWorld();
  };

  let sim = -1; const W = new THREE.Matrix4();
  const step = (f: number) => { if (f < sim) sim = -1; if (sim < 0) { pose(0); vrm.update(0); vrm.springBoneManager?.reset(); for (let i = 0; i < 40; i++) { pose(0); vrm.update(1 / FPS); } sim = 0; } while (sim < f) { sim++; pose(sim / FPS); vrm.update(1 / FPS); } };
  const bell = (t: number, a: number, b: number, e = 0.35) => ss(t, a, a + e) * (1 - ss(t, b - e, b));

  const draw = (f: number) => {
    const t = f / FPS; step(f); vrm.scene.updateMatrixWorld(true);
    const hb = H.getRawBoneNode("head" as never)!; const hp = hb.getWorldPosition(new THREE.Vector3()); const nh = bone("head"); W.compose(hp, nh.getWorldQuaternion(Q()).multiply(vrm.scene.quaternion.clone().invert()), new THREE.Vector3(1, 1, 1));
    const onHead = (p: V3) => v3(p).applyMatrix4(W);
    clouds.forEach((g, i) => (g.position.x += (([-3.4, 2.9, 0.4, 4.4][i] + t * 0.06) - g.position.x))); f1(t); f2(t); near(t);
    for (let i = 0; i < NP; i++) { const sp = 0.1 + random(`ps${i}`) * 0.09, y = ((random(`py${i}`) - t * sp) % 1 + 1) % 1; o.position.set(((random(`px${i}`) - t * 0.09 + Math.sin(t * 1.2 + i) * 0.02) % 1 + 1) % 1 * 1.5 - 0.75, HEAD.y - 0.55 + y * 1.15, i % 5 === 0 ? 0.3 + random(`pz${i}`) * 0.25 : -0.25 - random(`pz${i}`) * 0.9); o.rotation.set(t * 1.4 + i, t * 1.1 + i * 2, t * 0.9 + i); o.scale.setScalar(0.0085 + random(`pq${i}`) * 0.007); o.updateMatrix(); pet.setMatrixAt(i, o.matrix); } pet.instanceMatrix.needsUpdate = true;
    const float = (g: THREE.Group, a: number, b: number, p: V3, s: number) => { const k = ss(t, a, a + 0.5), q = 1 - ss(t, b - 0.35, b); g.visible = k * q > 0.001; const over = 1 + 0.35 * Math.sin(Math.min(1, (t - a) / 0.7) * Math.PI) * (1 - k * 0.6); g.position.set(HEAD.x + p[0], HEAD.y + p[1] - (1 - k) * 0.12 + Math.sin(t * 2.4) * 0.006, HEAD.z + p[2]); g.rotation.set(0.12, (1 - k) * -5 + Math.sin(t * 1.6) * 0.3, 0.1 + Math.sin(t * 1.9) * 0.05); g.scale.setScalar(Math.max(0.001, s * k * q * over)); };
    float(bottle, B.cuci + 0.15, B.lembap - 0.05, [0.15, -0.165, 0.29], 0.95); float(jar, B.lembap + 0.35, B.spf, [0.142, -0.12, 0.3], 0.95); float(tube, B.spf + 0.3, B.akhir, [-0.15, -0.15, 0.28], 1.05);
    const fo = bell(t, B.cuci + 0.45, B.lembap + 0.05, 0.4); foam.visible = fo > 0.001;
    for (let i = 0; i < NF; i++) { const s = i % 2 ? 1 : -1, a = random(`fa${i}`) * 6.28, r = Math.sqrt(random(`fr${i}`)) * 0.027; const p = onHead([s * (0.043 + Math.cos(a) * r * 0.75), 0.012 + Math.sin(a) * r, 0.087 - Math.max(0, Math.cos(a) * r) * 0.95 + Math.sin(t * 8 + i) * 0.0015]); o.position.copy(p); o.rotation.set(0, 0, 0); o.scale.setScalar(Math.max(1e-5, (0.006 + random(`fq${i}`) * 0.0065) * fo * (1 + 0.12 * Math.sin(t * 6 + i * 2)))); o.updateMatrix(); foam.setMatrixAt(i, o.matrix); } foam.instanceMatrix.needsUpdate = true;
    for (let i = 0; i < NB; i++) { const born = B.cuci + 0.3 + i * 0.085, u = (t - born) / 2.1; const k = u > 0 && u < 1 ? Math.min(1, u * 7) * (1 - ss(u, 0.93, 1)) : 0; const s = i % 2 ? 1 : -1; o.position.set(HEAD.x + s * (0.08 + random(`bx${i}`) * 0.16 + u * 0.05) + Math.sin(t * 2.5 + i) * 0.012, HEAD.y - 0.06 + u * (0.24 + random(`by${i}`) * 0.2), HEAD.z + 0.1 + random(`bz${i}`) * 0.18); o.scale.setScalar(Math.max(1e-5, (0.009 + random(`bs${i}`) * 0.02) * k)); o.updateMatrix(); bub.setMatrixAt(i, o.matrix); } bub.instanceMatrix.needsUpdate = true;
    const cr = bell(t, B.lembap + 0.55, B.spf - 0.35, 0.3); cream.forEach((m, i) => { m.visible = cr > 0.001; m.position.copy(onHead(([[0.037, 0.02, 0.09], [0.0, 0.021, 0.103], [-0.037, 0.02, 0.09]] as V3[])[i])); const spread = ss(t, B.lembap + 1.1, B.spf - 0.5); m.scale.set((0.0085 + spread * 0.006) * cr, (0.0065 + spread * 0.002) * cr, 0.003 * cr * (1 - spread * 0.5)); });
    const sh = bell(t, B.spf + 0.55, B.akhir + 0.05, 0.4); shield.visible = sh > 0.001; shield.position.set(HEAD.x, HEAD.y - 0.06, HEAD.z); shield.scale.set(0.34 * (0.7 + 0.3 * sh), 0.44 * (0.7 + 0.3 * sh), 0.34 * (0.7 + 0.3 * sh)); shM.uniforms.k.value = sh * (0.8 + 0.12 * Math.sin(t * 5));
    rays.forEach((m, i) => { const u = ((t - B.spf - 0.7) * 1.15 + i * 0.37) % 1; const on = t > B.spf + 0.75 && t < B.akhir - 0.2; m.visible = on; const a = 0.35 + (i / 8) * 0.95; const hit = 0.66; const dist = u < hit ? lerp(0.78, 0.44, u / hit) : lerp(0.44, 0.66, (u - hit) / (1 - hit)); const dir = u < hit ? a : a + (i % 2 ? 0.35 : -0.35) * ((u - hit) / (1 - hit)); m.position.set(HEAD.x + Math.cos(dir) * dist * 0.8, HEAD.y - 0.06 + Math.sin(dir) * dist, HEAD.z + 0.12); m.rotation.set(0, 0, dir - Math.PI / 2); m.scale.setScalar(u < hit ? 1 : Math.max(0.01, 1 - (u - hit) / (1 - hit))); });
    const act = Math.max(0.25 * (1 - ss(t, 1.8, 2.2)), 0.5 * bell(t, B.lembap + 0.5, B.spf), 0.45 * sh, ss(t, B.akhir, B.akhir + 0.4));
    for (let i = 0; i < NS; i++) { const per = 1.1 + random(`t${i}`) * 0.7, u = ((t + random(`to${i}`) * per) % per) / per, n = Math.floor((t + random(`to${i}`) * per) / per); const a = random(`ka${i}${n}`) * 6.28, r = 0.15 + random(`kr${i}${n}`) * 0.17; o.position.set(HEAD.x + Math.cos(a) * r, HEAD.y + 0.05 + Math.sin(a) * r * 1.25, HEAD.z + 0.08 + random(`kz${i}${n}`) * 0.12); o.quaternion.copy(cam.quaternion); o.rotateZ(u * 0.8); o.scale.setScalar(Math.max(1e-5, (0.008 + random(`ks${i}${n}`) * 0.015) * Math.sin(u * Math.PI) ** 2 * (i / NS < act ? 1 : 0))); o.updateMatrix(); spk.setMatrixAt(i, o.matrix); } spk.instanceMatrix.needsUpdate = true;
    rb.render(sb, cam); rc.render(sc, cam); rf.render(sf, cam);
  };
  return { draw };
};
