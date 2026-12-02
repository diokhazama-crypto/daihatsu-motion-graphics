// Efek: partikel, serpihan balok 3D, gelombang kejut, titik lintasan, tulisan memantul
import * as THREE from 'three';
import { rand, pick } from './util.js';

function tex(draw, s = 64) {
  const c = document.createElement('canvas'); c.width = c.height = s; draw(c.getContext('2d'), s);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}
const TEX = {
  soft:  () => tex((g, s) => { const gr = g.createRadialGradient(s / 2, s / 2, 0, s / 2, s / 2, s / 2); gr.addColorStop(0, '#fff'); gr.addColorStop(.5, '#ffffffaa'); gr.addColorStop(1, '#ffffff00'); g.fillStyle = gr; g.fillRect(0, 0, s, s); }),
  star:  () => tex((g, s) => { g.fillStyle = '#fff'; g.beginPath(); for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5 - Math.PI / 2, r = i % 2 ? s * .2 : s * .48; g.lineTo(s / 2 + Math.cos(a) * r, s / 2 + Math.sin(a) * r); } g.fill(); }),
  heart: () => tex((g, s) => { g.fillStyle = '#fff'; g.beginPath(); const x = s / 2, y = s * .62, k = s * .42; g.moveTo(x, y + k * .3);
    g.bezierCurveTo(x - k, y - k * .4, x - k * .45, y - k * 1.1, x, y - k * .5); g.bezierCurveTo(x + k * .45, y - k * 1.1, x + k, y - k * .4, x, y + k * .3); g.fill(); }),
  rect:  () => tex((g, s) => { g.fillStyle = '#fff'; g.fillRect(s * .2, s * .35, s * .6, s * .3); }),
  ring:  () => tex((g, s) => { g.strokeStyle = '#fff'; g.lineWidth = s * .08; g.beginPath(); g.arc(s / 2, s / 2, s * .4, 0, 7); g.stroke(); g.fillStyle = '#ffffff33'; g.fill(); }),
};

class Particles {
  constructor(scene, map, cap, additive = false) {
    this.cap = cap; this.list = [];
    this.mesh = new THREE.InstancedMesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map, transparent:true, depthWrite:false,
      blending:additive ? THREE.AdditiveBlending : THREE.NormalBlending, fog:false }), cap);
    this.mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage); this.mesh.frustumCulled = false; this.mesh.count = 0;
    this.mesh.setColorAt(0, new THREE.Color()); scene.add(this.mesh);
    this.m = new THREE.Matrix4(); this.q = new THREE.Quaternion(); this.e = new THREE.Euler(); this.v = new THREE.Vector3(); this.s = new THREE.Vector3(); this.c = new THREE.Color();
  }
  add(p) { if (this.list.length >= this.cap) this.list.shift(); p.max = p.life; p.rot = p.rot || 0; p.vr = p.vr || 0; p.g = p.g ?? 0; p.drag = p.drag ?? 0; this.list.push(p); }
  update(dt) {
    let n = 0; const keep = [];
    for (const p of this.list) {
      p.life -= dt; if (p.life <= 0) continue; keep.push(p);
      p.vy -= p.g * dt; const d = Math.exp(-p.drag * dt); p.vx *= d; p.vy *= d; p.vz *= d;
      p.x += p.vx * dt; p.y += p.vy * dt; p.z += p.vz * dt; p.rot += p.vr * dt;
      if (p.floor && p.y < 2) { p.y = 2; p.vy *= -.3; p.vx *= .6; }
      const k = p.life / p.max, sc = p.size * (p.grow ? 1 + (1 - k) * p.grow : 1) * (p.fade === false ? 1 : Math.min(1, k * 2.5));
      this.e.set(0, 0, p.rot); this.q.setFromEuler(this.e); this.m.compose(this.v.set(p.x, p.y, p.z), this.q, this.s.set(sc * (p.sx || 1), sc, 1));
      this.mesh.setMatrixAt(n, this.m); this.mesh.setColorAt(n, this.c.set(p.color)); n++;
    }
    this.list = keep; this.mesh.count = n; this.mesh.instanceMatrix.needsUpdate = true; if (this.mesh.instanceColor) this.mesh.instanceColor.needsUpdate = true;
  }
  clear() { this.list = []; this.mesh.count = 0; }
}

class Shards {
  constructor(scene, cap) {
    this.cap = cap; this.list = [];
    this.mesh = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshStandardMaterial({ roughness:.7 }), cap);
    this.mesh.castShadow = true; this.mesh.frustumCulled = false; this.mesh.count = 0; this.mesh.setColorAt(0, new THREE.Color());
    this.trans = new THREE.InstancedMesh(new THREE.TetrahedronGeometry(1), new THREE.MeshStandardMaterial({ roughness:.1, metalness:.1, transparent:true, opacity:.7 }), cap);
    this.trans.frustumCulled = false; this.trans.count = 0; this.trans.setColorAt(0, new THREE.Color());
    scene.add(this.mesh, this.trans);
    this.m = new THREE.Matrix4(); this.q = new THREE.Quaternion(); this.e = new THREE.Euler(); this.v = new THREE.Vector3(); this.s = new THREE.Vector3(); this.c = new THREE.Color();
  }
  add(p) { if (this.list.length >= this.cap) this.list.shift(); this.list.push(p); }
  update(dt) {
    let a = 0, b = 0; const keep = [];
    for (const p of this.list) {
      p.life -= dt; if (p.life <= 0) continue; keep.push(p);
      p.vy -= 900 * dt; p.x += p.vx * dt; p.y += p.vy * dt; p.z += p.vz * dt;
      p.rx += p.wx * dt; p.ry += p.wy * dt; p.rz += p.wz * dt;
      if (p.y < p.sz * .5) { p.y = p.sz * .5; p.vy *= -.35; p.vx *= .7; p.vz *= .7; p.wx *= .7; p.wz *= .7; }
      const k = Math.min(1, p.life * 1.5);
      this.e.set(p.rx, p.ry, p.rz); this.q.setFromEuler(this.e);
      this.m.compose(this.v.set(p.x, p.y, p.z), this.q, this.s.set(p.sx * k, p.sz * k, p.sd * k));
      if (p.glass) { this.trans.setMatrixAt(b, this.m); this.trans.setColorAt(b, this.c.set(p.color)); b++; }
      else { this.mesh.setMatrixAt(a, this.m); this.mesh.setColorAt(a, this.c.set(p.color)); a++; }
    }
    this.list = keep;
    for (const [mesh, n] of [[this.mesh, a], [this.trans, b]]) { mesh.count = n; mesh.instanceMatrix.needsUpdate = true; if (mesh.instanceColor) mesh.instanceColor.needsUpdate = true; }
  }
  clear() { this.list = []; this.mesh.count = 0; this.trans.count = 0; }
}

export function createFx(scene, camera, popLayer) {
  const T = Object.fromEntries(Object.entries(TEX).map(([k, f]) => [k, f()]));
  const P = {
    soft:  new Particles(scene, T.soft, 500),
    glow:  new Particles(scene, T.soft, 300, true),
    star:  new Particles(scene, T.star, 300),
    heart: new Particles(scene, T.heart, 200),
    rect:  new Particles(scene, T.rect, 400),
    ring:  new Particles(scene, T.ring, 30),
  };
  const shards = new Shards(scene, 420);
  let quality = 1;

  // titik lintasan bidikan
  const dots = new THREE.InstancedMesh(new THREE.SphereGeometry(11, 14, 10), new THREE.MeshBasicMaterial({ color:'#ffffff', fog:false, depthTest:false }), 80);
  const dotsO = new THREE.InstancedMesh(new THREE.SphereGeometry(15, 14, 10), new THREE.MeshBasicMaterial({ color:'#be185d', fog:false, depthTest:false }), 80);
  dots.count = dotsO.count = 0; dots.frustumCulled = dotsO.frustumCulled = false; dots.renderOrder = 11; dotsO.renderOrder = 10; scene.add(dotsO, dots);
  const mm = new THREE.Matrix4(), vv = new THREE.Vector3(), ss = new THREE.Vector3(), qq = new THREE.Quaternion();

  const fx = {
    setQuality(q) { quality = q; },
    update(dt) { for (const k in P) P[k].update(dt); shards.update(dt); },
    clear() { for (const k in P) P[k].clear(); shards.clear(); dots.count = dotsO.count = 0; },
    dust(x, y, n = 10, color = '#e8dcc8') { n = Math.ceil(n * quality);
      for (let i = 0; i < n; i++) P.soft.add({ x:x + rand(-20, 20), y:y + rand(0, 10), z:rand(-30, 40), vx:rand(-160, 160), vy:rand(20, 140), vz:rand(-80, 80), g:-20, drag:2.5, life:rand(.6, 1.1), size:rand(26, 50), grow:1.2, color }); },
    sparkle(x, y, n = 12, colors = ['#fff7ae', '#ffffff', '#ffd1f0']) { n = Math.ceil(n * quality);
      for (let i = 0; i < n; i++) { const a = rand(0, 6.28), s = rand(120, 420); P.star.add({ x, y, z:rand(10, 50), vx:Math.cos(a) * s, vy:Math.sin(a) * s + 100, vz:rand(-60, 60), g:500, drag:.8, life:rand(.6, 1.1), size:rand(14, 28), rot:rand(0, 6), vr:rand(-8, 8), color:pick(colors) }); } },
    hearts(x, y, n = 10, color = '#f472b6') { n = Math.ceil(n * quality);
      for (let i = 0; i < n; i++) { const a = rand(0, 6.28), s = rand(150, 420); P.heart.add({ x, y, z:rand(10, 60), vx:Math.cos(a) * s, vy:Math.sin(a) * s + 120, vz:rand(-60, 60), g:400, drag:1, life:rand(.7, 1.2), size:rand(20, 40), color:pick([color, '#ffffff', '#fda4cf']) }); } },
    confetti(x, y, n = 60, spread = 1) { n = Math.ceil(n * quality);
      const cols = ['#f472b6', '#facc15', '#2dd4bf', '#a78bfa', '#fb923c', '#60a5fa', '#4ade80'];
      for (let i = 0; i < n; i++) { const a = rand(0, 6.28), s = rand(150, 600) * spread; P.rect.add({ x, y, z:rand(-20, 80), vx:Math.cos(a) * s, vy:Math.sin(a) * s + 300, vz:rand(-120, 120), g:500, drag:1.4, life:rand(1.4, 2.4), size:rand(14, 22), sx:.6, rot:rand(0, 6), vr:rand(-12, 12), color:pick(cols), floor:true, fade:false }); } },
    trail(x, y, color, kind = 'soft', size = 24) {
      const L = kind === 'star' ? P.star : kind === 'heart' ? P.heart : kind === 'bubble' ? P.ring : P.glow;
      L.add({ x:x + rand(-4, 4), y:y + rand(-4, 4), z:rand(-5, 5), vx:rand(-20, 20), vy:rand(-10, 30), vz:0, life:kind === 'soft' ? .45 : .8, size:rand(size * .7, size), rot:rand(0, 6), color }); },
    shock(x, y, color = '#ffffff', size = 260) { P.ring.add({ x, y, z:40, vx:0, vy:0, vz:0, life:.5, size:size * .3, grow:3, color }); P.glow.add({ x, y, z:45, vx:0, vy:0, vz:0, life:.25, size:size * .9, color:'#fff7d6' }); },
    glow(x, y, color, size, life = .3) { P.glow.add({ x, y, z:50, vx:0, vy:0, vz:0, life, size, color }); },
    snowflakes(x, y, n = 10) { for (let i = 0; i < n; i++) P.soft.add({ x, y, z:rand(-20, 40), vx:rand(-150, 150), vy:rand(0, 220), vz:rand(-60, 60), g:200, drag:1.5, life:rand(.6, 1), size:rand(10, 20), color:'#e0f2fe' }); },
    // serpihan saat balok hancur
    shatter(b, color, mat) {
      const n = Math.ceil((mat === 'glass' || mat === 'ice' ? 14 : 10) * quality), glass = mat === 'glass' || mat === 'ice';
      for (let i = 0; i < n; i++) {
        const s = rand(.12, .3) * Math.min(b.w, b.h) + 6;
        shards.add({ x:b.x + rand(-b.w / 2, b.w / 2), y:b.y + rand(-b.h / 2, b.h / 2), z:rand(-25, 25), vx:rand(-260, 260) + (b.vx || 0) * 20, vy:rand(80, 420), vz:rand(-180, 180),
          rx:rand(0, 6), ry:rand(0, 6), rz:rand(0, 6), wx:rand(-10, 10), wy:rand(-10, 10), wz:rand(-10, 10), sx:s, sz:s * rand(.4, 1), sd:s * rand(.4, 1),
          life:rand(1.2, 2.2), color, glass });
      }
      if (mat === 'stone') fx.dust(b.x, b.y, 12, '#cfcac2');
      else if (mat === 'ice') fx.snowflakes(b.x, b.y, 12);
      else if (glass) fx.sparkle(b.x, b.y, 8, ['#e0f7ff', '#ffffff']);
      else fx.dust(b.x, b.y, 6, '#e8d2b0');
    },
    // titik-titik arah lemparan
    setDots(pts, k = 1) {
      dots.count = dotsO.count = pts.length;
      pts.forEach((p, i) => { const s = (1 - i / pts.length * .45) * k; mm.compose(vv.set(p.x, p.y, 40), qq, ss.set(s, s, s)); dots.setMatrixAt(i, mm); dotsO.setMatrixAt(i, mm); });
      dots.instanceMatrix.needsUpdate = true; dotsO.instanceMatrix.needsUpdate = true;
    },
    // tulisan memantul (DOM, huruf tajam)
    pop(x, y, z, text, cls = '', life = 1.1) {
      const v = new THREE.Vector3(x, y, z).project(camera);
      const el = document.createElement('div'); el.className = 'pop ' + cls; el.textContent = text;
      el.style.left = ((v.x + 1) / 2 * 100) + '%'; el.style.top = ((1 - v.y) / 2 * 100) + '%'; el.style.animationDuration = life + 's';
      popLayer.appendChild(el); setTimeout(() => el.remove(), life * 1000);
    },
  };
  return fx;
}
