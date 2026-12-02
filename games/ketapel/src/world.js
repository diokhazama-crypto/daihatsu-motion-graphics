// Dunia 3D: langit, tanah, latar berlapis (parallax), dan kehidupan sekitar (awan, ombak, salju, kupu-kupu...)
import * as THREE from 'three';
import { rand, pick } from './util.js';

export const THEMES = {
  taman:  { name:'Taman Bunga',   emoji:'🌷', sky:['#5ec4f2','#bde9ff','#e9fbff'], ground:'#6fcf6a', groundD:'#4caf50', dirt:'#8d5a2b', far:'#9fd6c3', mid:'#7cc58a', sun:'#fff4d6', amb:.95, fog:'#d9f3ff',
            say:'Ini Taman Bunga! Ada banyak bunga dan kupu-kupu.' },
  pantai: { name:'Pantai Ceria',  emoji:'🏖️', sky:['#38b6f0','#a9e4ff','#fff3d6'], ground:'#f3d48b', groundD:'#e4bd6a', dirt:'#d9a75a', far:'#8ccfe0', mid:'#9be0c9', sun:'#fff1c9', amb:1,  fog:'#e8f8ff',
            say:'Ini Pantai! Ada pasir dan ombak laut.' },
  salju:  { name:'Negeri Salju',  emoji:'❄️', sky:['#7d93e8','#c7d4ff','#f3f6ff'], ground:'#f4f8ff', groundD:'#d7e3f7', dirt:'#9fb3d1', far:'#c6d3f2', mid:'#e3ebfa', sun:'#f3f6ff', amb:1,  fog:'#eef3ff',
            say:'Ini Negeri Salju! Dingin sekali, brrr!' },
  malam:  { name:'Malam Bintang', emoji:'🌙', sky:['#1b2363','#4a4fa8','#8a7bc8'], ground:'#4fa978', groundD:'#3a8a62', dirt:'#5b4030', far:'#5a5eb0', mid:'#4a8088', sun:'#d6ddff', amb:.8, fog:'#3b3f8f',
            say:'Ini Malam Bintang! Lihat bulan dan bintang di langit.' },
  permen: { name:'Negeri Permen', emoji:'🍭', sky:['#ff9ad5','#ffd1ec','#fff2fa'], ground:'#ffb3d9', groundD:'#f28dc2', dirt:'#c76fa3', far:'#ffc6e6', mid:'#d8b4fe', sun:'#fff0fa', amb:1,  fog:'#ffe6f4',
            say:'Ini Negeri Permen! Manis sekali, ada permen di mana-mana.' },
};
export const THEME_KEYS = Object.keys(THEMES);

function canvasTex(w, h, draw, repeat) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace;
  if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(repeat[0], repeat[1]); }
  return t;
}
function skyTex(T) {
  return canvasTex(8, 512, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, T.sky[0]); gr.addColorStop(.6, T.sky[1]); gr.addColorStop(1, T.sky[2]); g.fillStyle = gr; g.fillRect(0, 0, w, h); });
}
function ridgeTex(color, peaks, snow) {
  return canvasTex(2048, 512, (g, w, h) => {
    g.fillStyle = color; g.beginPath(); g.moveTo(0, h);
    const pts = [];
    for (let x = 0; x <= w; x += 16) {
      let y = 0; for (const [f, a, p] of peaks) y += Math.sin(x / w * Math.PI * 2 * f + p) * a;
      pts.push([x, h * .45 - y]); g.lineTo(x, h * .45 - y);
    }
    g.lineTo(w, h); g.closePath(); g.fill();
    if (snow) { g.fillStyle = '#ffffffcc'; g.beginPath(); pts.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); for (let i = pts.length - 1; i >= 0; i--) g.lineTo(pts[i][0], pts[i][1] + 26 + Math.sin(i) * 6); g.fill(); }
    const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#ffffff00'); gr.addColorStop(1, '#ffffff33'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
  }, [1, 1]);
}
function groundTex(T, theme) {
  return canvasTex(256, 256, (g, w, h) => {
    g.fillStyle = T.ground; g.fillRect(0, 0, w, h);
    for (let i = 0; i < 900; i++) {
      g.fillStyle = Math.random() < .5 ? T.groundD + '88' : '#ffffff22';
      const x = Math.random() * w, y = Math.random() * h;
      if (theme === 'pantai' || theme === 'salju') { g.fillRect(x, y, 2, 2); }
      else { g.fillRect(x, y, 2, 5); }
    }
  }, [60, 6]);
}

export function createWorld(canvas) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias:true, powerPreference:'high-performance' });
  renderer.setPixelRatio(Math.min(2, window.devicePixelRatio || 1));
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.05;

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(36, 16 / 9, 10, 12000);
  camera.position.set(600, 300, 1800);

  const hemi = new THREE.HemisphereLight(0xffffff, 0x88aa77, .9); scene.add(hemi);
  const sun = new THREE.DirectionalLight(0xffffff, 1.6);
  sun.position.set(-400, 1400, 900); sun.castShadow = true;
  sun.shadow.mapSize.set(2048, 1024);
  Object.assign(sun.shadow.camera, { left:-1600, right:1600, top:900, bottom:-200, near:100, far:4000 });
  sun.shadow.bias = -0.0008; sun.shadow.normalBias = 1.5;
  scene.add(sun); scene.add(sun.target);

  let group = null, T = null, themeName = '';
  const anim = { clouds:null, cloudData:[], sea:null, seaBase:null, snow:null, fire:null, flies:[], birds:[], leaves:null, grassMat:null, lamps:[] };
  const time = { value:0 };

  function setTheme(name) {
    themeName = name; T = THEMES[name];
    if (group) { scene.remove(group); group.traverse(o => { if (o.geometry) o.geometry.dispose(); if (o.material) { const ms = Array.isArray(o.material) ? o.material : [o.material]; ms.forEach(m => { if (m.map) m.map.dispose(); m.dispose(); }); } }); }
    group = new THREE.Group(); scene.add(group);
    Object.assign(anim, { clouds:null, cloudData:[], sea:null, seaBase:null, snow:null, fire:null, flies:[], birds:[], leaves:null, grassMat:null, lamps:[] });

    scene.background = skyTex(T);
    scene.fog = new THREE.Fog(T.fog, 3200, 9000);
    hemi.color.set(T.sun); hemi.groundColor.set(T.groundD); hemi.intensity = Math.max(.85, .75 * T.amb + .2);
    sun.color.set(T.sun); sun.intensity = name === 'malam' ? 1.1 : 1.6;

    // tanah utama
    const gm = new THREE.MeshStandardMaterial({ map:groundTex(T, name), roughness:.95 });
    const dm = new THREE.MeshStandardMaterial({ color:T.dirt, roughness:1 });
    const ground = new THREE.Mesh(new THREE.BoxGeometry(16000, 1600, 1500), [dm, dm, gm, dm, dm, dm]);
    ground.position.set(3000, -800, -350); ground.receiveShadow = true; group.add(ground);

    // gunung jauh & bukit tengah (bergerak lebih lambat = parallax)
    const far = new THREE.Mesh(new THREE.PlaneGeometry(22000, 1700), new THREE.MeshBasicMaterial({ map:ridgeTex(T.far, [[3, 70, 0], [7, 40, 1], [13, 18, 2]], name === 'salju'), transparent:true, fog:true }));
    far.material.map.repeat.set(5, 1); far.material.map.wrapS = THREE.RepeatWrapping;
    far.position.set(2000, 380, -4200); group.add(far);
    const mid = new THREE.Mesh(new THREE.PlaneGeometry(16000, 900), new THREE.MeshBasicMaterial({ map:ridgeTex(T.mid, [[5, 40, 2], [11, 20, 0]], false), transparent:true, fog:true }));
    mid.material.map.repeat.set(4, 1); mid.material.map.wrapS = THREE.RepeatWrapping;
    mid.position.set(2000, 60, -2300); group.add(mid);

    // laut (pantai)
    if (name === 'pantai') {
      const g = new THREE.PlaneGeometry(16000, 1800, 120, 24); g.rotateX(-Math.PI / 2);
      const sea = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ color:'#3ec5e8', roughness:.3, metalness:.1, transparent:true, opacity:.92 }));
      sea.position.set(2000, -6, -2000); group.add(sea); anim.sea = sea; anim.seaBase = g.attributes.position.array.slice();
      const foam = new THREE.Mesh(new THREE.PlaneGeometry(16000, 40), new THREE.MeshBasicMaterial({ color:'#ffffff', transparent:true, opacity:.7 }));
      foam.rotation.x = -Math.PI / 2; foam.position.set(2000, -2, -1105); group.add(foam);
    }

    // pohon & hiasan (instanced supaya ringan)
    const decoN = 46, xs = [], zs = [];
    for (let i = 0; i < decoN; i++) { xs.push(rand(-1800, 6000)); zs.push(name === 'pantai' ? rand(-1050, -380) : rand(-1300, -320)); }
    addTrees(group, name, xs, zs);
    // semak depan (dekat kamera, bergerak paling cepat)
    addBushes(group, name);
    // rumput / hiasan tanah bergoyang
    addTufts(group, name, time, anim);
    // awan
    addClouds(group, name, anim);
    // efek khusus tema
    if (name === 'salju') anim.snow = addSnow(group);
    if (name === 'malam') { addStarsMoon(group); anim.fire = addFireflies(group); addLamps(group, anim); }
    if (name === 'taman' || name === 'permen') for (let i = 0; i < 7; i++) anim.flies.push(addButterfly(group, name));
    if (name === 'pantai' || name === 'taman') for (let i = 0; i < 3; i++) anim.birds.push(addBird(group));
    if (name === 'taman') anim.leaves = addLeaves(group);
  }

  function update(dt, camX) {
    time.value += dt;
    const t = time.value;
    sun.position.set(camX - 500, 1400, 900); sun.target.position.set(camX + 200, 0, 0);
    if (anim.clouds) {
      anim.cloudData.forEach((c, i) => { c.x += c.v * dt; if (c.x > camX + 4500) c.x -= 9000; if (c.x < camX - 4500) c.x += 9000;
        const m = new THREE.Matrix4().compose(new THREE.Vector3(c.x + c.dx, c.y, c.z), new THREE.Quaternion(), new THREE.Vector3(c.s, c.s * .8, c.s * .7)); anim.clouds.setMatrixAt(i, m); });
      anim.clouds.instanceMatrix.needsUpdate = true;
    }
    if (anim.sea) {
      const p = anim.sea.geometry.attributes.position, b = anim.seaBase;
      for (let i = 0; i < p.count; i++) { const x = b[i * 3], z = b[i * 3 + 2]; p.array[i * 3 + 1] = Math.sin(x * .004 + t * 1.6) * 9 + Math.cos(z * .01 + t * 1.1) * 6; }
      p.needsUpdate = true; anim.sea.geometry.computeVertexNormals();
    }
    if (anim.snow) { const p = anim.snow.geometry.attributes.position;
      for (let i = 0; i < p.count; i++) { let y = p.getY(i) - (40 + (i % 5) * 12) * dt; if (y < 0) y += 1600; p.setY(i, y); p.setX(i, p.getX(i) + Math.sin(t + i) * 12 * dt); }
      p.needsUpdate = true; anim.snow.position.x = camX - 1500; }
    if (anim.fire) { anim.fire.material.opacity = .6 + Math.sin(t * 3) * .3; const p = anim.fire.geometry.attributes.position;
      for (let i = 0; i < p.count; i++) { p.setY(i, p.getY(i) + Math.sin(t * 2 + i) * 18 * dt); p.setX(i, p.getX(i) + Math.cos(t * 1.3 + i * 2) * 14 * dt); } p.needsUpdate = true; }
    for (const l of anim.lamps) l.intensity = 1.6 + Math.sin(t * 7 + l.position.x) * .15;
    for (const f of anim.flies) {
      f.u += dt * f.sp; f.obj.position.set(f.cx + Math.sin(f.u) * f.rx, f.cy + Math.sin(f.u * 2.3) * 40, f.cz + Math.cos(f.u * .7) * 80);
      const flap = Math.sin(t * 18 + f.cx) * .9; f.l.rotation.y = flap; f.r.rotation.y = -flap; f.obj.rotation.z = Math.cos(f.u) * .3;
    }
    for (const b of anim.birds) {
      b.obj.position.x += b.v * dt; if (b.obj.position.x > camX + 3000) b.obj.position.x = camX - 3000;
      b.obj.position.y = b.y + Math.sin(t * 1.5 + b.y) * 30; const fl = Math.sin(t * 9 + b.y) * .5; b.l.rotation.z = fl; b.r.rotation.z = -fl;
    }
    if (anim.leaves) { const p = anim.leaves.geometry.attributes.position;
      for (let i = 0; i < p.count; i++) { let y = p.getY(i) - 50 * dt; if (y < 0) y += 900; p.setY(i, y); p.setX(i, p.getX(i) + Math.sin(t * 1.5 + i) * 40 * dt); }
      p.needsUpdate = true; anim.leaves.position.x = camX - 1500; }
  }

  return { renderer, scene, camera, sun, setTheme, update, get theme() { return themeName; }, get T() { return T; } };
}

// ---------- hiasan ----------
function addTrees(group, name, xs, zs) {
  const n = xs.length, dummy = new THREE.Object3D();
  if (name === 'pantai') {   // pohon kelapa
    const trunk = new THREE.InstancedMesh(new THREE.CylinderGeometry(9, 15, 300, 7), new THREE.MeshStandardMaterial({ color:'#a47148', flatShading:true }), n);
    const leaf = new THREE.InstancedMesh(new THREE.ConeGeometry(30, 200, 4), new THREE.MeshStandardMaterial({ color:'#2fae5a', flatShading:true }), n * 5);
    for (let i = 0; i < n; i++) {
      const s = rand(.7, 1.2); dummy.position.set(xs[i], 150 * s, zs[i]); dummy.rotation.set(0, 0, rand(-.18, .18)); dummy.scale.setScalar(s); dummy.updateMatrix(); trunk.setMatrixAt(i, dummy.matrix);
      for (let k = 0; k < 5; k++) { dummy.position.set(xs[i] + Math.cos(k * 1.26) * 60 * s, 300 * s, zs[i] + Math.sin(k * 1.26) * 60 * s); dummy.rotation.set(Math.sin(k * 1.26) * 1.2, 0, -Math.cos(k * 1.26) * 1.2); dummy.scale.set(s, s, .4 * s); dummy.updateMatrix(); leaf.setMatrixAt(i * 5 + k, dummy.matrix); }
    }
    [trunk, leaf].forEach(m => { m.castShadow = true; group.add(m); }); return;
  }
  if (name === 'permen') {   // pohon lolipop
    const stick = new THREE.InstancedMesh(new THREE.CylinderGeometry(6, 6, 240, 6), new THREE.MeshStandardMaterial({ color:'#fff' }), n);
    const candy = new THREE.InstancedMesh(new THREE.CylinderGeometry(80, 80, 24, 24), new THREE.MeshStandardMaterial({ roughness:.35 }), n);
    const cols = ['#ff6fb5', '#8fd3ff', '#ffe066', '#b892ff', '#7ee8a1'];
    for (let i = 0; i < n; i++) {
      const s = rand(.6, 1.2); dummy.rotation.set(0, 0, 0);
      dummy.position.set(xs[i], 120 * s, zs[i]); dummy.scale.setScalar(s); dummy.updateMatrix(); stick.setMatrixAt(i, dummy.matrix);
      dummy.position.set(xs[i], 240 * s + 60 * s, zs[i]); dummy.rotation.set(Math.PI / 2, 0, 0); dummy.updateMatrix(); candy.setMatrixAt(i, dummy.matrix);
      candy.setColorAt(i, new THREE.Color(pick(cols)));
    }
    [stick, candy].forEach(m => { m.castShadow = true; group.add(m); }); return;
  }
  const pine = name === 'salju';
  const trunk = new THREE.InstancedMesh(new THREE.CylinderGeometry(10, 16, 120, 6), new THREE.MeshStandardMaterial({ color:'#8b5a2b', flatShading:true }), n);
  const top = new THREE.InstancedMesh(pine ? new THREE.ConeGeometry(90, 260, 7) : new THREE.IcosahedronGeometry(100, 1),
    new THREE.MeshStandardMaterial({ flatShading:true, roughness:.9 }), n);
  const cols = pine ? ['#2f7d5b', '#3b8c68', '#2a6f53'] : name === 'malam' ? ['#2f6f5a', '#3c7d64', '#2b5f52'] : ['#4caf50', '#66bb6a', '#7cc96a', '#43a047'];
  for (let i = 0; i < n; i++) {
    const s = rand(.65, 1.35); dummy.rotation.set(0, rand(0, 6), 0);
    dummy.position.set(xs[i], 60 * s, zs[i]); dummy.scale.setScalar(s); dummy.updateMatrix(); trunk.setMatrixAt(i, dummy.matrix);
    dummy.position.set(xs[i], (pine ? 230 : 200) * s, zs[i]); dummy.updateMatrix(); top.setMatrixAt(i, dummy.matrix);
    top.setColorAt(i, new THREE.Color(pick(cols)));
  }
  [trunk, top].forEach(m => { m.castShadow = true; group.add(m); });
  if (pine) {  // salju di puncak cemara
    const cap = new THREE.InstancedMesh(new THREE.ConeGeometry(48, 90, 7), new THREE.MeshStandardMaterial({ color:'#ffffff', flatShading:true }), n);
    for (let i = 0; i < n; i++) { top.getMatrixAt(i, dummy.matrix); dummy.matrix.decompose(dummy.position, dummy.quaternion, dummy.scale); dummy.position.y += 85 * dummy.scale.y; dummy.updateMatrix(); cap.setMatrixAt(i, dummy.matrix); }
    group.add(cap);
  }
}
function addBushes(group, name) {
  const n = 26, dummy = new THREE.Object3D();
  const cols = { taman:['#5cb85c', '#7ccf6b'], pantai:['#5fbf7a', '#e8c776'], salju:['#ffffff', '#e8efff'], malam:['#2f6f5a', '#3e7f68'], permen:['#ff8cc6', '#c9a3ff'] }[name];
  const m = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(60, 1), new THREE.MeshStandardMaterial({ flatShading:true, roughness:.9 }), n);
  for (let i = 0; i < n; i++) { const bx = Math.random() < .5 ? rand(-1800, -250) : rand(2900, 6000); dummy.position.set(bx, rand(-5, 15), rand(260, 420)); dummy.scale.set(rand(.8, 1.6), rand(.5, .9), rand(.6, 1)); dummy.updateMatrix(); m.setMatrixAt(i, dummy.matrix); m.setColorAt(i, new THREE.Color(pick(cols))); }
  group.add(m);
  if (name === 'taman' || name === 'permen') {   // bunga di tanah
    const f = new THREE.InstancedMesh(new THREE.SphereGeometry(7, 6, 5), new THREE.MeshStandardMaterial({ roughness:.6 }), 160);
    const fc = ['#ff6fa8', '#ffd84d', '#ffffff', '#b58cff', '#ff9f43'];
    for (let i = 0; i < 160; i++) { dummy.position.set(rand(-1500, 5500), 6, rand(-900, 380)); dummy.scale.setScalar(rand(.7, 1.3)); dummy.updateMatrix(); f.setMatrixAt(i, dummy.matrix); f.setColorAt(i, new THREE.Color(pick(fc))); }
    group.add(f);
  }
  if (name === 'pantai') {   // kerang & bintang laut kecil
    const s = new THREE.InstancedMesh(new THREE.ConeGeometry(10, 8, 5), new THREE.MeshStandardMaterial({ roughness:.5 }), 80);
    for (let i = 0; i < 80; i++) { dummy.position.set(rand(-1500, 5500), 3, rand(-900, 380)); dummy.rotation.set(0, rand(0, 6), 0); dummy.updateMatrix(); s.setMatrixAt(i, dummy.matrix); s.setColorAt(i, new THREE.Color(pick(['#ff8fa3', '#ffd6a5', '#ffffff', '#fdba74']))); }
    group.add(s);
  }
}
function addTufts(group, name, time, anim) {
  if (name === 'salju') return;
  const n = 260, dummy = new THREE.Object3D();
  const g = new THREE.PlaneGeometry(14, 30); g.translate(0, 15, 0);
  const col = { taman:'#5fbf4f', pantai:'#9acd61', malam:'#3d8a5f', permen:'#ff7ab8' }[name];
  const mat = new THREE.MeshStandardMaterial({ color:col, side:THREE.DoubleSide, roughness:1 });
  mat.onBeforeCompile = sh => { sh.uniforms.uTime = time;
    sh.vertexShader = 'uniform float uTime;\n' + sh.vertexShader.replace('#include <begin_vertex>',
      '#include <begin_vertex>\n float sw = sin(uTime * 2.0 + instanceMatrix[3].x * .02) * .35 * (position.y / 30.0);\n transformed.x += sw * 12.0;'); };
  const m = new THREE.InstancedMesh(g, mat, n);
  for (let i = 0; i < n; i++) { const z = Math.random() < .5 ? rand(-700, -70) : rand(70, 400);
    dummy.position.set(rand(-1500, 5500), 0, z); dummy.rotation.set(0, rand(-.6, .6), 0); dummy.scale.set(rand(.6, 1.3), rand(.6, 1.4), 1); dummy.updateMatrix(); m.setMatrixAt(i, dummy.matrix); }
  group.add(m); anim.grassMat = mat;
}
function addClouds(group, name, anim) {
  const n = 18;
  const col = name === 'malam' ? '#8f93c9' : name === 'permen' ? '#ffe0f2' : '#ffffff';
  const m = new THREE.InstancedMesh(new THREE.IcosahedronGeometry(120, 2), new THREE.MeshStandardMaterial({ color:col, roughness:1, flatShading:false, transparent:true, opacity:name === 'malam' ? .55 : .95 }), n * 3);
  for (let i = 0; i < n; i++) {
    const x = rand(-3000, 6000), y = rand(900, 1500), z = rand(-3200, -1800), s = rand(.8, 1.6), v = rand(8, 22);
    for (let k = 0; k < 3; k++) anim.cloudData.push({ x, dx:(k - 1) * 150 * s, y:y + (k === 1 ? 50 : 0), z, s:s * (k === 1 ? 1.25 : .9), v });
  }
  group.add(m); anim.clouds = m;
}
function addSnow(group) {
  const n = 700, g = new THREE.BufferGeometry(), p = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) { p[i * 3] = rand(0, 4000); p[i * 3 + 1] = rand(0, 1600); p[i * 3 + 2] = rand(-900, 500); }
  g.setAttribute('position', new THREE.BufferAttribute(p, 3));
  const pts = new THREE.Points(g, new THREE.PointsMaterial({ color:'#ffffff', size:9, transparent:true, opacity:.9, depthWrite:false }));
  group.add(pts); return pts;
}
function addStarsMoon(group) {
  const n = 400, g = new THREE.BufferGeometry(), p = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) { p[i * 3] = rand(-6000, 9000); p[i * 3 + 1] = rand(900, 3200); p[i * 3 + 2] = -4000; }
  g.setAttribute('position', new THREE.BufferAttribute(p, 3));
  group.add(new THREE.Points(g, new THREE.PointsMaterial({ color:'#fffbe0', size:14, fog:false })));
  const moon = new THREE.Mesh(new THREE.CircleGeometry(220, 40), new THREE.MeshBasicMaterial({ color:'#fff6c8', fog:false }));
  moon.position.set(2600, 2200, -3900); group.add(moon);
  const halo = new THREE.Mesh(new THREE.CircleGeometry(380, 40), new THREE.MeshBasicMaterial({ color:'#fff6c8', transparent:true, opacity:.18, fog:false }));
  halo.position.set(2600, 2200, -3910); group.add(halo);
}
function addFireflies(group) {
  const n = 80, g = new THREE.BufferGeometry(), p = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) { p[i * 3] = rand(-800, 4000); p[i * 3 + 1] = rand(30, 400); p[i * 3 + 2] = rand(-600, 300); }
  g.setAttribute('position', new THREE.BufferAttribute(p, 3));
  const pts = new THREE.Points(g, new THREE.PointsMaterial({ color:'#fff27a', size:12, transparent:true, opacity:.8, depthWrite:false, blending:THREE.AdditiveBlending }));
  group.add(pts); return pts;
}
function addLamps(group, anim) {
  for (const x of [380, 2300]) {
    const post = new THREE.Mesh(new THREE.CylinderGeometry(6, 8, 300, 8), new THREE.MeshStandardMaterial({ color:'#4b4b6b' }));
    post.position.set(x, 150, -260); post.castShadow = true; group.add(post);
    const bulb = new THREE.Mesh(new THREE.SphereGeometry(22, 16, 12), new THREE.MeshBasicMaterial({ color:'#fff3a8' }));
    bulb.position.set(x, 310, -260); group.add(bulb);
    const light = new THREE.PointLight('#ffd98a', 1.6, 1400, 1.2); light.position.set(x, 300, -200); group.add(light); anim.lamps.push(light);
  }
}
function addButterfly(group, name) {
  const obj = new THREE.Group(), col = pick(name === 'permen' ? ['#ffffff', '#ffe066', '#8fd3ff'] : ['#ff8fc8', '#ffd84d', '#8fd3ff', '#c4a5ff']);
  const wm = new THREE.MeshBasicMaterial({ color:col, side:THREE.DoubleSide });
  const wg = new THREE.CircleGeometry(12, 10); wg.translate(12, 0, 0);
  const l = new THREE.Mesh(wg, wm), r = new THREE.Mesh(wg, wm); r.rotation.y = Math.PI;
  const lp = new THREE.Group(); lp.add(l); const rp = new THREE.Group(); rp.add(r);
  obj.add(lp, rp); group.add(obj);
  return { obj, l:lp, r:rp, u:rand(0, 10), sp:rand(.3, .7), cx:rand(-200, 3000), cy:rand(80, 380), cz:rand(-400, 200), rx:rand(150, 400) };
}
function addBird(group) {
  const obj = new THREE.Group(), m = new THREE.MeshBasicMaterial({ color:'#3b3b5c', side:THREE.DoubleSide });
  const wg = new THREE.PlaneGeometry(36, 6); wg.translate(18, 0, 0);
  const l = new THREE.Mesh(wg, m), r = new THREE.Mesh(wg, m); r.rotation.y = Math.PI;
  const lp = new THREE.Group(); lp.add(l); const rp = new THREE.Group(); rp.add(r);
  obj.add(lp, rp); const y = rand(800, 1300); obj.position.set(rand(-2000, 3000), y, rand(-1800, -900)); group.add(obj);
  return { obj, l:lp, r:rp, y, v:rand(60, 120) };
}
function addLeaves(group) {
  const n = 60, g = new THREE.BufferGeometry(), p = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) { p[i * 3] = rand(0, 4000); p[i * 3 + 1] = rand(0, 900); p[i * 3 + 2] = rand(-800, 300); }
  g.setAttribute('position', new THREE.BufferAttribute(p, 3));
  const pts = new THREE.Points(g, new THREE.PointsMaterial({ color:'#f6a73b', size:11, transparent:true, opacity:.85, depthWrite:false }));
  group.add(pts); return pts;
}
