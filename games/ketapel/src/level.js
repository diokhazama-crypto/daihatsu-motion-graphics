// Pembuat benteng acak + pembuat benda fisik & 3D
import * as THREE from 'three';
import Matter from 'matter-js';
import { rand, randi, pick, clamp, shuffle } from './util.js';
import { MICE, mouseFrames, getTex, texAspect } from './assets.js';

const { Bodies, Body, Composite, Constraint } = Matter;
export const DEPTH = 70;

// bahan balok
export const MAT = {
  wood:  { name:'kayu',  hp:60,  density:.0012, friction:.8,  rest:.05 },
  glass: { name:'kaca',  hp:22,  density:.0009, friction:.45, rest:.05 },
  ice:   { name:'es',    hp:34,  density:.0009, friction:.12, rest:.05 },
  stone: { name:'batu',  hp:150, density:.0026, friction:.9,  rest:.02 },
};
// warna untuk belajar
export const COLORS = { merah:'#ef4444', biru:'#3b82f6', kuning:'#facc15', hijau:'#22c55e', ungu:'#a855f7', oranye:'#fb923c', pink:'#ec4899' };
export const COLOR_KEYS = Object.keys(COLORS);
export const SHAPE_NAME = { box:'kotak', plank:'balok panjang', tri:'segitiga', circle:'lingkaran', star:'bintang' };

// ================== generator ==================
export function genLevel(round, { boss = false, sandbox = false, theme = 'taman' } = {}) {
  const d = Math.min(round, 14);
  const L = { blocks:[], mice:[], specials:[], balloons:[], pads:[], plats:[], theme };
  const matPool = ['wood', 'wood', 'wood', ...(d >= 1 ? ['glass'] : []), ...(theme === 'salju' ? ['ice', 'ice'] : d >= 2 ? ['ice'] : []), ...(d >= 3 ? ['stone'] : [])];
  const palette = shuffle(COLOR_KEYS).slice(0, randi(3, 5));
  const col = () => pick(palette);
  const B = (shape, x, y, w, h, mat, extra = {}) => { L.blocks.push({ shape, x, y, w, h, mat, color:extra.color || col(), angle:extra.angle || 0 }); };
  const mouseSlots = [];

  // --- bentuk-bentuk benteng ---
  const house = (x0, y0, levels, W) => {
    const m = pick(matPool); let y = y0;
    for (let i = 0; i < levels; i++) {
      const h = rand(92, 120), pm = Math.random() < .3 ? pick(matPool) : m;
      B('box', x0 + 11, y + h / 2, 22, h, pm); B('box', x0 + W - 11, y + h / 2, 22, h, pm);
      mouseSlots.push({ x:x0 + W / 2, y, inside:true });
      B('plank', x0 + W / 2, y + h + 10, W + 18, 20, m); y += h + 20;
    }
    roof(x0 + W / 2, y, W); return y;
  };
  const roof = (cx, top, W) => {
    const r = Math.random();
    if (r < .35) { const rr = Math.min(W * .5, 70); L.blocks.push({ shape:'tri', x:cx, y:top + rr * .5 + 1, r:rr, mat:pick(matPool), color:col() }); }
    else if (r < .55) { L.blocks.push({ shape:'circle', x:cx, y:top + 24, r:24, mat:pick(matPool), color:col() }); }
    else if (r < .7) { L.blocks.push({ shape:'star', x:cx, y:top + 26, r:26, mat:'wood', color:'kuning' }); }
    else mouseSlots.push({ x:cx, y:top, top:true });
  };
  const pyramid = (x0, y0, rows) => {
    const s = rand(44, 52), m = pick(matPool);
    for (let i = 0; i < rows; i++) for (let k = 0; k < rows - i; k++) B('box', x0 + s / 2 + k * s + i * s / 2, y0 + s / 2 + i * s, s - 1, s - 1, Math.random() < .25 ? pick(matPool) : m);
    mouseSlots.push({ x:x0 + rows * s / 2, y:y0 + rows * s, top:true });
    return rows * s;
  };
  const tower = (x0, y0, n) => {
    let y = y0; const m = pick(matPool);
    for (let i = 0; i < n; i++) { const s = rand(50, 62); B('box', x0 + 45, y + s / 2, s, s, m); y += s; if (i < n - 1 && Math.random() < .6) { B('plank', x0 + 45, y + 9, 96, 18, pick(matPool)); y += 18; } }
    mouseSlots.push({ x:x0 + 45, y, top:true }); return 90;
  };
  const bridge = (x0, y0) => {
    const h = rand(100, 140), m = pick(matPool), W = rand(240, 300);
    B('box', x0 + 15, y0 + h / 2, 30, h, m); B('box', x0 + W - 15, y0 + h / 2, 30, h, m);
    B('plank', x0 + W / 2, y0 + h + 10, W + 10, 20, pick(matPool));
    mouseSlots.push({ x:x0 + W / 2, y:y0 + h + 20, top:true }); mouseSlots.push({ x:x0 + W / 2, y:y0, inside:true });
    return W;
  };

  // --- susun benteng ---
  let x = rand(760, 880) + Math.min(d * 12, 120);
  const nTowers = sandbox ? randi(3, 4) : boss ? 2 : clamp(2 + Math.floor(d / 3) + randi(0, 1), 2, 4);
  for (let t = 0; t < nTowers; t++) {
    let y0 = 0;
    if (!sandbox && Math.random() < .3 && d >= 2) {   // bukit tempat benteng berdiri
      const w = rand(200, 300), h = rand(60, 120); L.plats.push({ x:x + w / 2, y:h / 2, w, h }); y0 = h;
    }
    const kind = pick(d < 2 ? ['house', 'pyramid', 'tower'] : ['house', 'house', 'pyramid', 'tower', 'bridge']);
    let w;
    if (kind === 'house') { const W = rand(130, 190); house(x, y0, clamp(randi(2, 2 + Math.floor(d / 2)), 2, 4), W); w = W + 18; }
    else if (kind === 'pyramid') w = pyramid(x, y0, randi(3, Math.min(6, 3 + Math.floor(d / 2))));
    else if (kind === 'tower') w = tower(x, y0, randi(3, Math.min(5, 3 + Math.floor(d / 2))));
    else w = bridge(x, y0);
    x += w + rand(70, 150);
  }

  // --- bos: dinding depan + bos di belakangnya ---
  if (boss) {
    const wx = x - 40, m = d >= 3 ? 'stone' : 'wood';
    for (let i = 0; i < 3; i++) B('box', wx + 16, 50 + i * 100, 32, 98, i === 2 ? pick(matPool) : m);
    B('plank', wx + 40, 318, 100, 20, 'wood');
    L.mice.push({ type:'gugu', x:wx + 260, y:MICE.gugu.r + 1 });
    x = wx + 420;
  }

  // --- tikus ---
  if (!sandbox) {
    const pool = ['prof', 'prof', ...(d >= 1 ? ['roket'] : []), ...(d >= 2 ? ['ninja'] : []), ...(d >= 3 ? ['robo'] : []), ...(d >= 5 ? ['listrik'] : [])];
    const want = clamp(2 + Math.floor(d / 2) + randi(0, 1), 2, 7) - (boss ? 1 : 0);
    const slots = shuffle(mouseSlots);
    for (let i = 0; i < Math.min(want, slots.length); i++) {
      const s = slots[i], type = pick(pool);
      L.mice.push({ type, x:s.x, y:s.y + MICE[type].r + 1 });
    }
    while (L.mice.filter(m => m.type !== 'gugu').length < Math.min(2, want)) L.mice.push({ type:'prof', x:x + rand(0, 80), y:MICE.prof.r + 1 });
    // tikus berbalon
    if (Math.random() < (d >= 1 ? .35 : 0)) L.balloons.push({ type:pick(pool), x:rand(700, x - 100), y:rand(300, 430) });
  }
  // --- kejutan ---
  if (Math.random() < .45) L.specials.push({ kind:'chest', x:rand(980, x - 60), y:20 });
  if (d >= 1 && Math.random() < .4) L.specials.push({ kind:'gift', x:rand(1000, x - 60), y:23 });
  if (Math.random() < .3) L.pads.push({ x:rand(620, 780) });
  if (sandbox) for (let i = 0; i < 4; i++) L.specials.push({ kind:Math.random() < .5 ? 'gift' : 'chest', x:rand(1000, x), y:25 });
  L.width = x + 200;
  return L;
}

// ================== tekstur bahan ==================
function canvasTex(draw, w = 128, h = 128) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t;
}
let MT = null;
function matTextures() {
  if (MT) return MT;
  MT = {
    wood: canvasTex((g, w, h) => { g.fillStyle = '#f3dfbf'; g.fillRect(0, 0, w, h);
      for (let i = 0; i < 14; i++) { g.strokeStyle = `rgba(150,105,55,${rand(.25, .5)})`; g.lineWidth = rand(1, 3); g.beginPath(); const y = rand(0, h); g.moveTo(0, y); g.bezierCurveTo(w * .3, y + rand(-8, 8), w * .7, y + rand(-8, 8), w, y + rand(-6, 6)); g.stroke(); }
      g.strokeStyle = 'rgba(120,80,40,.6)'; g.lineWidth = 6; g.strokeRect(0, 0, w, h); }),
    stone: canvasTex((g, w, h) => { g.fillStyle = '#dcdcdc'; g.fillRect(0, 0, w, h);
      for (let i = 0; i < 400; i++) { g.fillStyle = `rgba(${Math.random() < .5 ? '90,90,90' : '255,255,255'},${rand(.1, .3)})`; g.fillRect(rand(0, w), rand(0, h), rand(2, 5), rand(2, 5)); }
      g.strokeStyle = 'rgba(90,90,90,.45)'; g.lineWidth = 3; g.beginPath(); g.moveTo(0, h / 2); g.lineTo(w, h / 2); g.moveTo(w / 2, 0); g.lineTo(w / 2, h / 2); g.moveTo(w / 4, h / 2); g.lineTo(w / 4, h); g.stroke(); g.strokeRect(0, 0, w, h); }),
    glass: canvasTex((g, w, h) => { g.fillStyle = '#f2fbff'; g.fillRect(0, 0, w, h);
      g.strokeStyle = 'rgba(255,255,255,.95)'; g.lineWidth = 8; g.beginPath(); g.moveTo(w * .15, h * .9); g.lineTo(w * .55, h * .1); g.stroke(); g.lineWidth = 4; g.beginPath(); g.moveTo(w * .4, h * .95); g.lineTo(w * .75, h * .25); g.stroke();
      g.strokeStyle = 'rgba(140,190,230,.8)'; g.lineWidth = 5; g.strokeRect(0, 0, w, h); }),
    ice: canvasTex((g, w, h) => { g.fillStyle = '#e8f8ff'; g.fillRect(0, 0, w, h);
      g.strokeStyle = 'rgba(255,255,255,.9)'; g.lineWidth = 2; for (let i = 0; i < 6; i++) { g.beginPath(); let x = rand(0, w), y = rand(0, h); g.moveTo(x, y); for (let k = 0; k < 4; k++) { x += rand(-25, 25); y += rand(-25, 25); g.lineTo(x, y); } g.stroke(); }
      g.strokeStyle = 'rgba(150,210,240,.8)'; g.lineWidth = 5; g.strokeRect(0, 0, w, h); }),
    crack: [1, 2].map(stage => canvasTex((g, w, h) => {
      g.strokeStyle = 'rgba(40,25,10,.75)'; g.lineCap = 'round';
      for (let i = 0; i < stage * 3; i++) { g.lineWidth = rand(2, 4); g.beginPath(); let x = w / 2 + rand(-20, 20), y = h / 2 + rand(-20, 20); g.moveTo(x, y);
        for (let k = 0; k < 5; k++) { x += rand(-22, 22); y += rand(-22, 22); g.lineTo(x, y); } g.stroke(); } }, 128, 128)),
  };
  return MT;
}
const GEO = {};
function tinted(hex, mat) { const c = new THREE.Color(hex); if (mat === 'glass' || mat === 'ice') c.lerp(new THREE.Color('#ffffff'), .55); if (mat === 'stone') c.lerp(new THREE.Color('#ffffff'), .35); return c; }
function blockMaterial(mat, hex) {
  const T = matTextures();
  const o = { map:T[mat], color:tinted(hex, mat), roughness:mat === 'glass' ? .08 : mat === 'ice' ? .15 : .8, metalness:mat === 'glass' ? .1 : 0 };
  if (mat === 'glass') Object.assign(o, { transparent:true, opacity:.62 });
  if (mat === 'ice') Object.assign(o, { transparent:true, opacity:.85 });
  return new THREE.MeshStandardMaterial(o);
}
function starShape(r) { const s = new THREE.Shape(); for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5 + Math.PI / 2, q = i % 2 ? r * .48 : r; const x = Math.cos(a) * q, y = Math.sin(a) * q; i ? s.lineTo(x, y) : s.moveTo(x, y); } s.closePath(); return s; }

// ================== pembuat entitas ==================
let nextId = 1;
export function makeBlock(spec, scene, world) {
  const M = MAT[spec.mat], opts = { density:M.density, friction:M.friction, frictionStatic:1, restitution:M.rest, slop:.03, label:'block' };
  let body, geo;
  if (spec.shape === 'box' || spec.shape === 'plank') { body = Bodies.rectangle(spec.x, spec.y, spec.w, spec.h, opts); geo = new THREE.BoxGeometry(spec.w, spec.h, DEPTH); }
  else if (spec.shape === 'circle') { body = Bodies.circle(spec.x, spec.y, spec.r, opts); geo = new THREE.CylinderGeometry(spec.r, spec.r, DEPTH, 28); geo.rotateX(Math.PI / 2); }
  else if (spec.shape === 'star') { body = Bodies.circle(spec.x, spec.y, spec.r, { ...opts, friction:1 }); geo = new THREE.ExtrudeGeometry(starShape(spec.r * 1.15), { depth:DEPTH * .6, bevelEnabled:true, bevelSize:3, bevelThickness:3, bevelSegments:2 }); geo.translate(0, 0, -DEPTH * .3); }
  else {   // segitiga, alas datar
    body = Bodies.polygon(spec.x, spec.y, 3, spec.r, { ...opts, angle:Math.PI / 6 });
    const s = new THREE.Shape(); body.vertices.forEach((v, i) => { const x = v.x - body.position.x, y = v.y - body.position.y; i ? s.lineTo(x, y) : s.moveTo(x, y); }); s.closePath();
    geo = new THREE.ExtrudeGeometry(s, { depth:DEPTH, bevelEnabled:true, bevelSize:2, bevelThickness:2, bevelSegments:1 }); geo.translate(0, 0, -DEPTH / 2);
    const uv = geo.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, uv.getX(i) / (spec.r * 2) + .5, uv.getY(i) / (spec.r * 2) + .5);
  }
  const mesh = new THREE.Mesh(geo, blockMaterial(spec.shape === 'star' ? 'wood' : spec.mat, spec.shape === 'star' ? '#facc15' : COLORS[spec.color]));
  mesh.castShadow = true; mesh.receiveShadow = true;
  if (spec.shape === 'box' || spec.shape === 'plank') {   // retakan
    const dm = new THREE.MeshBasicMaterial({ map:matTextures().crack[0], transparent:true, opacity:0, depthWrite:false });
    const decal = new THREE.Mesh(new THREE.PlaneGeometry(spec.w * .96, spec.h * .96), dm); decal.position.z = DEPTH / 2 + .8; mesh.add(decal); mesh.userData.decal = decal;
  }
  scene.add(mesh); Composite.add(world, body);
  const e = { id:nextId++, kind:'block', shape:spec.shape, body, mesh, mat:spec.mat, color:spec.color, hp:M.hp * (spec.shape === 'plank' ? .8 : 1), max:M.hp, angle0:body.angle, alive:true,
              home:{ x:spec.x, y:spec.y }, w:spec.w || spec.r * 2, h:spec.h || spec.r * 2 };
  body.ent = e; return e;
}
export function setCrack(e) {
  const d = e.mesh.userData.decal, k = e.hp / e.max;
  if (d) { const T = matTextures(); d.material.map = T.crack[k < .4 ? 1 : 0]; d.material.opacity = k < .75 ? .9 : 0; d.material.needsUpdate = true; }
  else if (k < .6) e.mesh.material.color.multiplyScalar(.85);
}

export function makeSpecial(spec, scene, world) {
  const isGift = spec.kind === 'gift', w = isGift ? 46 : 54, h = isGift ? 46 : 40;
  const body = Bodies.rectangle(spec.x, spec.y, w, h, { density:.0012, friction:.8, frictionStatic:1, restitution:.05, label:'special' });
  const grp = new THREE.Group();
  const box = new THREE.Mesh(new THREE.BoxGeometry(w, h, 56), new THREE.MeshStandardMaterial({ color:isGift ? '#ef4472' : '#d99a2b', roughness:.5, metalness:isGift ? 0 : .3 }));
  const band = new THREE.Mesh(new THREE.BoxGeometry(isGift ? 10 : w + 2, isGift ? h + 2 : 8, 58), new THREE.MeshStandardMaterial({ color:isGift ? '#ffe066' : '#fff3b0', roughness:.4 }));
  grp.add(box, band);
  if (isGift) { const bow = new THREE.Mesh(new THREE.TorusGeometry(10, 4, 8, 16), band.material); bow.position.y = h / 2 + 8; grp.add(bow); const bow2 = bow.clone(); bow2.rotation.y = Math.PI / 2; grp.add(bow2); }
  else { const st = new THREE.Mesh(new THREE.ExtrudeGeometry(starShape(11), { depth:4, bevelEnabled:false }), new THREE.MeshBasicMaterial({ color:'#fff7ae' })); st.position.set(0, 0, 29); grp.add(st); }
  grp.traverse(o => { if (o.isMesh) o.castShadow = true; });
  scene.add(grp); Composite.add(world, body);
  const e = { id:nextId++, kind:'special', sk:spec.kind, body, mesh:grp, hp:isGift ? 8 : 30, max:isGift ? 8 : 30, angle0:0, alive:true, w, h, mat:'wood' };
  body.ent = e; return e;
}

export function makePlat(spec, scene, world, T) {
  const body = Bodies.rectangle(spec.x, spec.y, spec.w, spec.h, { isStatic:true, friction:1, label:'plat' });
  const top = new THREE.MeshStandardMaterial({ color:T.ground, roughness:.95 }), side = new THREE.MeshStandardMaterial({ color:T.dirt, roughness:1 });
  const mesh = new THREE.Mesh(new THREE.BoxGeometry(spec.w, spec.h, 260), [side, side, top, side, side, side]);  // depan di z=+35, tidak menutupi tikus
  mesh.position.set(spec.x, spec.y, -95); mesh.receiveShadow = true; mesh.castShadow = true; scene.add(mesh); Composite.add(world, body);
  return { id:nextId++, kind:'plat', body, mesh, alive:true };
}
export function makePad(spec, scene, world) {
  const body = Bodies.rectangle(spec.x, 10, 130, 20, { isStatic:true, restitution:1.25, friction:.2, label:'pad' });
  const grp = new THREE.Group();
  const top = new THREE.Mesh(new THREE.BoxGeometry(130, 12, 90), new THREE.MeshStandardMaterial({ color:'#22d3ee', roughness:.3 }));
  top.position.y = 14; grp.add(top);
  for (const sx of [-45, 0, 45]) { const s = new THREE.Mesh(new THREE.TorusGeometry(8, 3, 6, 12), new THREE.MeshStandardMaterial({ color:'#9ca3af', metalness:.6, roughness:.3 })); s.position.set(sx, 5, 0); s.rotation.x = Math.PI / 2; grp.add(s); }
  grp.position.set(spec.x, 0, 0); grp.traverse(o => { if (o.isMesh) o.castShadow = true; }); scene.add(grp); Composite.add(world, body);
  const e = { id:nextId++, kind:'pad', body, mesh:grp, alive:true, top, bounce:0 }; body.ent = e; return e;
}

// sprite (gambar 2D di dunia 3D)
export function spritePlane(tex, h, flip = false) {
  const g = new THREE.PlaneGeometry(1, 1); g.translate(0, .5, 0);
  const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ map:tex, transparent:true, alphaTest:.35, side:THREE.DoubleSide, fog:false }));
  m.userData.h = h; m.userData.flip = flip; setSpriteTex(m, tex); return m;
}
export function setSpriteTex(m, tex) {
  if (m.material.map !== tex) { m.material.map = tex; m.material.needsUpdate = true; }
  const a = texAspect(tex), h = m.userData.h; m.scale.set(h * a * (m.userData.flip ? -1 : 1), h, 1);
}
export function blobShadow(w) {
  const c = document.createElement('canvas'); c.width = c.height = 64; const g = c.getContext('2d');
  const gr = g.createRadialGradient(32, 32, 0, 32, 32, 32); gr.addColorStop(0, 'rgba(0,0,0,.35)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(0, 0, 64, 64);
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, w * .45), new THREE.MeshBasicMaterial({ map:new THREE.CanvasTexture(c), transparent:true, depthWrite:false }));
  m.rotation.x = -Math.PI / 2; return m;
}

export function makeMouse(spec, scene, world) {
  const D = MICE[spec.type], F = mouseFrames(spec.type);
  const body = Bodies.circle(spec.x, spec.y, D.r, { density:D.boss ? .003 : .0016, friction:1, frictionStatic:1, restitution:.1, frictionAir:.02, label:'mouse' });
  Body.setInertia(body, Infinity);
  const grp = new THREE.Group(); const spr = spritePlane(getTex(F.idle[0]), D.h, true); spr.position.y = -D.r - 2; grp.add(spr);
  const sh = blobShadow(D.r * 2.4); sh.position.set(0, -D.r + 1, 0); grp.add(sh);
  scene.add(grp); Composite.add(world, body);
  const e = { id:nextId++, kind:'mouse', type:spec.type, D, F, body, mesh:grp, spr, hp:D.hp, max:D.hp, alive:true, boss:!!D.boss, t:Math.random() * 5, react:0, taunt:0, hurt:0, angle0:0 };
  body.ent = e; return e;
}
export function makeBalloon(spec, scene, world) {
  const m = makeMouse({ type:spec.type, x:spec.x, y:spec.y }, scene, world);
  const body = Bodies.circle(spec.x, spec.y + 110, 32, { density:.0004, frictionAir:.05, restitution:.3, label:'balloon' });
  const col = pick(['#f472b6', '#60a5fa', '#facc15', '#4ade80', '#c084fc']);
  const mesh = new THREE.Mesh(new THREE.SphereGeometry(34, 24, 18), new THREE.MeshStandardMaterial({ color:col, roughness:.25, metalness:.05 }));
  mesh.scale.set(1, 1.2, 1); mesh.castShadow = true; scene.add(mesh);
  const string = new THREE.Line(new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(), new THREE.Vector3()]), new THREE.LineBasicMaterial({ color:'#555' }));
  scene.add(string);
  const c = Constraint.create({ bodyA:m.body, bodyB:body, length:95, stiffness:.08, damping:.1 });
  Composite.add(world, [body, c]);
  const e = { id:nextId++, kind:'balloon', body, mesh, string, mouse:m, c, alive:true, hp:1, max:1, angle0:0, color:col };
  body.ent = e; m.balloon = e; return [m, e];
}
