import * as THREE from "three";
import { staticFile } from "remotion";
import { GLTFLoader } from "three/examples/jsm/loaders/GLTFLoader.js";
import { VRM, VRMLoaderPlugin, VRMUtils } from "@pixiv/three-vrm";
import { Hand, V3, v3 } from "../glow/world";

/** Muat karakter VRM + pengatur tangan (IK 2 tulang) yang dipakai ulang antar video. Posisi tangan relatif ke kepala. */
export const muatKarakter = async (file: string, sc: THREE.Scene) => {
  const L = new GLTFLoader(); L.register((p) => new VRMLoaderPlugin(p)); const vrm = (await L.loadAsync(staticFile(file))).userData.vrm as VRM; VRMUtils.rotateVRM0(vrm); sc.add(vrm.scene); vrm.scene.traverse((q) => (q.frustumCulled = false));
  const bone = (n: string) => vrm.humanoid.getNormalizedBoneNode(n as never)!; vrm.scene.updateMatrixWorld(true); const HEAD = bone("head").getWorldPosition(new THREE.Vector3());
  vrm.materials?.forEach((m) => { const q = m as unknown as { isMToonMaterial?: boolean; parametricRimColorFactor: THREE.Color; parametricRimFresnelPowerFactor: number; parametricRimLiftFactor: number; rimLightingMixFactor: number }; if (q.isMToonMaterial) { q.parametricRimColorFactor.set("#FFC7B0").multiplyScalar(0.5); q.parametricRimFresnelPowerFactor = 3.4; q.parametricRimLiftFactor = 0.02; q.rimLightingMixFactor = 0; } });
  const Q = () => new THREE.Quaternion(), tmp = new THREE.Vector3();
  const aim = (b: THREE.Object3D, c: THREE.Object3D, d: THREE.Vector3) => { const pw = b.parent!.getWorldQuaternion(Q()).invert(); b.quaternion.setFromUnitVectors(c.position.clone().normalize(), d.clone().applyQuaternion(pw).normalize()); b.updateMatrixWorld(true); };
  const basis = (x: THREE.Vector3, n: THREE.Vector3) => { const X = x.clone().normalize(), Z = n.clone().addScaledVector(X, -n.dot(X)).normalize(); return new THREE.Matrix4().makeBasis(X, Z, new THREE.Vector3().crossVectors(X, Z)); };
  const arm = (side: "left" | "right", h: Hand, org: THREE.Vector3) => {
    const u = bone(side + "UpperArm"), l = bone(side + "LowerArm"), w = bone(side + "Hand"), s = side === "left" ? 1 : -1; l.quaternion.identity(); const S = u.getWorldPosition(new THREE.Vector3()), D = org.clone().add(v3(h.p)).sub(S), a = l.position.length(), b = w.position.length(); const d = Math.min(D.length(), (a + b) * 0.995); D.normalize();
    const pole = new THREE.Vector3(s * 0.55, -1, -0.12); pole.addScaledVector(D, -pole.dot(D)).normalize(); const ca = (a * a + d * d - b * b) / (2 * a * d); const el = D.clone().multiplyScalar(ca * a).addScaledVector(pole, Math.sqrt(Math.max(0, 1 - ca * ca)) * a); aim(u, l, el); aim(l, w, D.clone().multiplyScalar(d).sub(el));
    const rx = w.position.clone().normalize(); const want = Q().setFromRotationMatrix(basis(v3(h.f), v3(h.n)).multiply(basis(rx, new THREE.Vector3(0, -1, 0)).invert())); const lq = l.getWorldQuaternion(Q()).invert().multiply(want); const pr = rx.clone().multiplyScalar(tmp.set(lq.x, lq.y, lq.z).dot(rx)); const tw = new THREE.Quaternion(pr.x, pr.y, pr.z, lq.w).normalize(); if (tw.w < 0) tw.set(-tw.x, -tw.y, -tw.z, -tw.w);
    l.quaternion.multiply(Q().slerp(tw, 0.55)); l.updateMatrixWorld(true); w.quaternion.copy(l.getWorldQuaternion(Q()).invert().multiply(want)); w.updateMatrixWorld(true); const g = -Math.sign(rx.x);
    ["Index", "Middle", "Ring", "Little"].forEach((f, i) => ["Proximal", "Intermediate", "Distal"].forEach((j, k) => { const q = vrm.humanoid.getNormalizedBoneNode((side + f + j) as never); if (q) q.rotation.set(0, k ? 0 : g * (i - 1.3) * 0.055, g * h.c * (1 + i * (h.c > 0.6 ? 0.05 : 0.22)) * (k === 1 ? 1.35 : 1)); })); const th = vrm.humanoid.getNormalizedBoneNode((side + "ThumbProximal") as never); if (th) th.rotation.set(0, g * 0.12 + g * (h.c > 0.6 ? 0.35 : 0), 0);
  };
  const joints = [...(vrm.springBoneManager?.joints ?? [])]; const base = joints.map((j) => ({ g: j.settings.gravityPower, d: j.settings.gravityDir.clone() }));
  const angin = (g: number) => joints.forEach((j, i) => { j.settings.gravityDir.copy(base[i].d).multiplyScalar(Math.max(0.03, base[i].g)).add(tmp.set(-g, 0, g * 0.15)); j.settings.gravityPower = j.settings.gravityDir.length(); j.settings.gravityDir.normalize(); });
  const raw = (n: string) => vrm.humanoid.getRawBoneNode(n as never)!.getWorldPosition(new THREE.Vector3());
  return { vrm, bone, HEAD, arm, angin, raw };
};
export type { V3 };
