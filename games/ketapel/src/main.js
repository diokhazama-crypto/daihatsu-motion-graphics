// Ketapel Super Enci — inti permainan
import * as THREE from 'three';
import Matter from 'matter-js';
import { $, rand, pick, clamp, damp, store, vibrate } from './util.js';
import { initAudio, startMusic, setMusicSource, setTranspose, SFX, say, stopSay, numWord, preloadVoice } from './audio.js';
import { HEROES, FRIENDS, MICE, COSTUME, preloadAll, getTex, emojiTex, mouseIcon } from './assets.js';
import { createWorld, THEMES, THEME_KEYS } from './world.js';
import { createFx } from './fx.js';
import { genLevel, makeBlock, makeSpecial, makePlat, makePad, makeMouse, makeBalloon, setCrack, spritePlane, setSpriteTex, blobShadow, COLORS, SHAPE_NAME, MAT } from './level.js';
import { ask, quizOpen, closeQuiz, settings, recordStat } from './edu.js';
import { showOnly, toast, holdBtn, curtain, FS_OK, fs, isFS, enterFS, COST, unlockCostume, openWardrobe, TR, unlockTrail, openTrail, openParent, imgSrc } from './ui.js';

const { Engine, Composite, Bodies, Body, Events } = Matter;
const STEP = 1000 / 60, G_STEP = 0.2778;            // gravitasi Matter per langkah (px/langkah²)
const SLING = { x:230, y:180 }, MAX_PULL = 175, LAUNCH_K = .132;

// ================== setup ==================
const world = createWorld($('c'));
const { scene, camera, renderer } = world;
const fx = createFx(scene, camera, $('pops'));
const engine = Engine.create({ enableSleeping:true, positionIterations:8, velocityIterations:6 });
engine.gravity.y = -1;
const ground = Bodies.rectangle(3000, -100, 16000, 200, { isStatic:true, friction:1, label:'ground' });
Composite.add(engine.world, ground);

// ketapel 3D
const sling = (() => {
  const g = new THREE.Group(), wood = new THREE.MeshStandardMaterial({ color:'#9a5b2e', roughness:.7 });
  const stem = new THREE.Mesh(new THREE.CylinderGeometry(9, 12, 120, 10), wood); stem.position.set(SLING.x, 60, 0);
  const armL = new THREE.Mesh(new THREE.CylinderGeometry(7, 9, 80, 10), wood); armL.position.set(SLING.x, 145, -22); armL.rotation.x = -.45;
  const armR = armL.clone(); armR.position.z = 22; armR.rotation.x = .45;
  [stem, armL, armR].forEach(m => { m.castShadow = true; g.add(m); });
  const bandMat = new THREE.MeshStandardMaterial({ color:'#7c2d12', roughness:.6 });
  const bandA = new THREE.Mesh(new THREE.CylinderGeometry(3.5, 3.5, 1, 6), bandMat), bandB = bandA.clone();
  const pouch = new THREE.Mesh(new THREE.BoxGeometry(16, 26, 50), new THREE.MeshStandardMaterial({ color:'#5b2a0e' }));
  g.add(bandA, bandB, pouch); scene.add(g);
  const tipA = new THREE.Vector3(SLING.x, 180, -38), tipB = new THREE.Vector3(SLING.x, 180, 38), up = new THREE.Vector3(0, 1, 0), tmp = new THREE.Vector3();
  const setBand = (m, a, b) => { tmp.subVectors(b, a); const L = tmp.length(); m.position.copy(a).addScaledVector(tmp, .5); m.scale.set(1, L, 1); m.quaternion.setFromUnitVectors(up, tmp.normalize()); };
  const rest = new THREE.Vector3(SLING.x - 6, SLING.y, 0), cur = rest.clone(), vel = new THREE.Vector3();
  return {
    set(p) { cur.set(p.x - 14, p.y, 0); vel.set(0, 0, 0); },
    release() {},
    update(dt, held) {
      if (!held) { const k = 260, d = 9; vel.x += (-k * (cur.x - rest.x) - d * vel.x) * dt; vel.y += (-k * (cur.y - rest.y) - d * vel.y) * dt; cur.x += vel.x * dt; cur.y += vel.y * dt; }
      pouch.position.copy(cur); setBand(bandA, tipA, cur); setBand(bandB, tipB, cur);
    },
  };
})();

// ================== keadaan ==================
const S = {
  round:store.get('ketapel-round', 0), stars:store.get('ketapel-stars', 0), trophy:store.get('ketapel-trophy', 0),
  sinceBoss:store.get('ketapel-since-boss', 0), friends:store.get('ketapel-friends', {}), tut:store.get('ketapel-tut', 0),
};
const saveS = () => { store.set('ketapel-round', S.round); store.set('ketapel-stars', S.stars); store.set('ketapel-trophy', S.trophy); store.set('ketapel-since-boss', S.sinceBoss); store.set('ketapel-friends', S.friends); store.set('ketapel-tut', S.tut); };
let scene_ = 'loading', G = null, lastTheme = '';
const ents = new Map();          // id -> entitas
let settling = false;

function newG(mode) {
  return { mode, ents:[], mice:[], proj:null, subs:[], hero:'gadis', state:'idle', throws:0, miceDown:0, blocksDown:0, L:null,
           aim:null, cam:{ x:900, y:300, d:2000, mode:'overview', shake:0 }, slow:0, slowCool:0, misses:0, assist:false, lastThrow:null,
           rec:null, best:null, challenge:null, chalT:0, bossEnt:null, ending:false, endT:0, eduSayT:0, playSecs:0, statT:0, tornados:[], playT:0 };
}

// ================== membangun dunia ==================
function disposeObj(o) {
  scene.remove(o);
  o.traverse(c => { if (c.geometry) c.geometry.dispose(); if (c.material) (Array.isArray(c.material) ? c.material : [c.material]).forEach(m => m.dispose()); });
}
function clearLevel() {
  for (const e of ents.values()) { if (e.mesh) disposeObj(e.mesh); if (e.string) disposeObj(e.string); if (e.marker) scene.remove(e.marker); }
  ents.clear(); Composite.clear(engine.world, false); Composite.add(engine.world, ground); fx.clear();
}
function addEnt(e) { ents.set(e.id, e); return e; }
function buildLevel(L) {
  clearLevel();
  for (const p of L.plats) addEnt(makePlat(p, scene, engine.world, THEMES[L.theme]));
  for (const p of L.pads) addEnt(makePad(p, scene, engine.world));
  for (const b of L.blocks) addEnt(makeBlock(b, scene, engine.world));
  for (const s of L.specials) addEnt(makeSpecial(s, scene, engine.world));
  for (const m of L.mice) addEnt(makeMouse(m, scene, engine.world));
  for (const b of L.balloons) { const [m, bal] = makeBalloon(b, scene, engine.world); addEnt(m); addEnt(bal); }
  // biarkan benteng mengendap dulu (tanpa kerusakan)
  settling = true; for (let i = 0; i < 200; i++) { beforeStep(); Engine.update(engine, STEP); } settling = false;
  for (const e of ents.values()) if (e.body) { e.home = { x:e.body.position.x, y:e.body.position.y, a:e.body.angle }; if (e.kind === 'block' || e.kind === 'mouse' || e.kind === 'special') Body.setVelocity(e.body, { x:0, y:0 }); }
  for (const e of ents.values()) if ((e.kind === 'mouse') && e.body.position.y < -50) killMouse(e, true);
  syncMeshes(0);
}

// ================== ketapel & proyektil ==================
function heroDef(id) { return HEROES.find(h => h.id === id) || FRIENDS.find(f => f.id === id); }
function heroTex(id, pose) { const f = FRIENDS.find(x => x.id === id); return getTex(f ? `img/item/item${f.item}.png` : `img/${id}_${pose}.png`); }
function makeProjMesh(id) {
  const D = heroDef(id), h = id === 'gadis' ? 150 : FRIENDS.some(f => f.id === id) ? 105 : 125;
  const grp = new THREE.Group(), spr = spritePlane(heroTex(id, 'idle'), h); spr.position.y = -h * .5; grp.add(spr);
  const wear = COST.wear[id];
  if (wear && wear.hat && COSTUME[wear.hat]) { const hat = new THREE.Mesh(new THREE.PlaneGeometry(h * .36, h * .36), new THREE.MeshBasicMaterial({ map:emojiTex(COSTUME[wear.hat].e), transparent:true, alphaTest:.3, side:THREE.DoubleSide }));
    hat.position.set(h * .04, h * .46, 2); hat.rotation.z = -.15; grp.add(hat); grp.userData.hat = hat; }
  const sh = blobShadow(D.r * 2.2); scene.add(sh); grp.userData.shadow = sh;
  scene.add(grp); return { grp, spr, h };
}
function loadSling(id) {
  if (G.proj && G.proj.state === 'sling') { disposeObj(G.proj.mesh); disposeObj(G.proj.mesh.userData.shadow); }
  const D = heroDef(id), { grp, spr, h } = makeProjMesh(id);
  G.hero = id; grp.position.set(SLING.x, SLING.y, 0);
  G.proj = { id:'p' + Math.random(), kind:'proj', hero:id, D, mesh:grp, spr, h, state:'sling', t:0, trailT:0, dealt:0, miceHit:0, skill:false, landed:false, slowT:0, dizzy:0, reacted:new Set(), pop:0 };
  sling.set(SLING); G.proj.pop = 1; G.state = 'ready'; renderSel();
}
function aimPull(p) { const l = Math.hypot(p.x, p.y); return l > MAX_PULL ? { x:p.x / l * MAX_PULL, y:p.y / l * MAX_PULL } : p; }
function predict(pos, v, n, every, toGround) {
  const pts = []; let x = pos.x, y = pos.y, vx = v.x, vy = v.y;
  for (let i = 1; i <= n * every; i++) { vy -= G_STEP; x += vx; y += vy; vx *= .9975; vy *= .9975; if (i % every === 0) pts.push({ x, y }); if (toGround && y < 10) break; }
  return pts;
}
function launch(pull) {
  const P = G.proj, D = P.D, pos = { x:SLING.x + pull.x, y:SLING.y + pull.y };
  let v = { x:-pull.x * LAUNCH_K, y:-pull.y * LAUNCH_K };
  const body = Bodies.circle(pos.x, pos.y, D.r, { density:D.density, friction:.6, restitution:D.id === 'kura' ? .75 : .25, frictionAir:.0025, label:'proj' });
  Body.setVelocity(body, v); Body.setAngularVelocity(body, -.05);
  Composite.add(engine.world, body);
  P.body = body; P.angle0 = 0; P.alive = true; P.state = 'fly'; body.ent = P; P.id = 'proj' + (G.throws + 1); addEnt(P);
  G.throws++; G.state = 'fly'; G.cam.mode = 'follow'; G.rec = { frames:[], projId:P.id, ents:new Map() };
  const sb = $('skillBtn'); sb.querySelector('img').src = imgSrc(heroImgIdle(P.hero)); sb.querySelector('b').textContent = D.icon; sb.classList.remove('hidden');
  G.skillTold = (G.skillTold || 0) + 1; if (G.skillTold <= 4 || Math.random() < .3) setTimeout(() => { if (P.state === 'fly' && !P.skill) say('Ketuk sekarang untuk jurus!', true); }, 350);
  setSpriteTex(P.spr, heroTex(P.hero, 'jump'));
  SFX.launch(); vibrate(15); sling.release();
  fx.dust(SLING.x, 20, 6);
  if (G.pullCount >= 3) { fx.pop(pos.x, pos.y + 80, 0, 'LEMPAR!', 'pink'); say('Lempar!', true); } else say('Wuuush!', true);
  G.idleT = 0;
  if (S.tut === 0) { S.tut = 1; saveS(); setTimeout(() => { if (G && G.proj === P && P.state === 'fly' && !P.skill) { tutorialTapHint(); } }, 450); }
  renderSel();
}
function useSkill() {
  const P = G.proj; if (!P || P.state !== 'fly' || P.skill || P.landed) return;
  P.skill = true; const b = P.body, v = b.velocity, x = b.position.x, y = b.position.y;
  $('skillBtn').classList.add('hidden');
  SFX.skill(); vibrate(25); fx.shock(x, y, P.D.col, 320); fx.glow(x, y, P.D.col, 420, .5); fx.sparkle(x, y, 26, [P.D.col, '#ffffff', '#fde047']);
  fx.pop(x, y + 110, 0, `${P.D.icon} ${P.D.skillName}`, 'big', 1.6); say(P.D.skillName, true); G.cam.shake = 5;
  G.slow = .35; G.cam.focus = { x, y };
  hideHand();
  const sk = P.D.skill;
  if (sk === 'heart') { const l = Math.hypot(v.x, v.y) || 1; Body.setVelocity(b, { x:v.x / l * 30, y:v.y / l * 30 }); P.noGrav = .7; P.heart = true; fx.hearts(x, y, 14); }
  else if (sk === 'dive') { Body.setVelocity(b, { x:Math.max(v.x * .5, 5), y:-26 }); P.slowT = 0; }
  else if (sk === 'tornado') { G.tornados.push(makeTornado(x, y)); }
  else if (sk === 'heavy') { Body.setDensity(b, .03); Body.setVelocity(b, { x:v.x * 1.25, y:v.y * 1.1 }); P.heavy = true; P.spr.scale.multiplyScalar(1.25); }
  else if (sk === 'split') {
    for (const a of [-.22, .22]) {
      const c = Math.cos(a), s = Math.sin(a), sb = Bodies.circle(x, y, 16, { density:.006, restitution:.3, frictionAir:.0025, label:'proj' });
      Body.setVelocity(sb, { x:v.x * c - v.y * s, y:v.x * s + v.y * c });
      const mesh = new THREE.Mesh(new THREE.SphereGeometry(16, 16, 12), new THREE.MeshStandardMaterial({ color:'#ec4899', roughness:.6 }));
      mesh.castShadow = true; scene.add(mesh); Composite.add(engine.world, sb);
      const e = addEnt({ id:'sub' + Math.random(), kind:'sub', body:sb, mesh, alive:true, angle0:0, dealt:0, miceHit:0, owner:P, D:{ col:'#ec4899' } }); sb.ent = e; G.subs.push(e);
    }
  }
  else if (sk === 'bounce') { Body.setVelocity(b, { x:v.x * 1.05 + 3, y:Math.abs(v.y) + 15 }); }
  else if (sk === 'confetti') { explode(x, y, 240, 15, 'confetti', P); endProj(P, true); }
  else if (sk === 'stars') {
    for (let i = 0; i < 5; i++) { const sb = Bodies.circle(x, y, 13, { density:.004, restitution:.4, label:'proj' }); Body.setVelocity(sb, { x:v.x * .7 + (i - 2) * 2.5, y:-3 - i });
      const mesh = new THREE.Mesh(new THREE.SphereGeometry(13, 12, 10), new THREE.MeshStandardMaterial({ color:'#facc15', emissive:'#a16207', emissiveIntensity:.4 }));
      scene.add(mesh); Composite.add(engine.world, sb);
      const e = addEnt({ id:'sub' + Math.random(), kind:'sub', star:true, body:sb, mesh, alive:true, angle0:0, dealt:0, miceHit:0, owner:P, D:{ col:'#facc15' } }); sb.ent = e; G.subs.push(e); }
  }
  if (FRIENDS.some(f => f.id === P.hero)) useFriend(P.hero);
}
function makeTornado(x, y) {
  const grp = new THREE.Group(), mat = new THREE.MeshStandardMaterial({ color:'#ccfbf1', transparent:true, opacity:.55, emissive:'#5eead4', emissiveIntensity:.3 });
  for (let i = 0; i < 7; i++) { const r = new THREE.Mesh(new THREE.TorusGeometry(26 + i * 11, 6, 8, 24), mat); r.rotation.x = Math.PI / 2; r.position.y = i * 34; grp.add(r); }
  grp.position.set(x, Math.max(0, y - 100), 0); scene.add(grp); return { grp, x, t:0, hit:new Map() };
}

// ================== kerusakan ==================
const isDmg = e => e && e.alive && (e.kind === 'block' || e.kind === 'special' || e.kind === 'mouse' || e.kind === 'balloon');
const isProj = e => e && (e.kind === 'proj' || e.kind === 'sub');
function onCollide(ev) {
  if (settling || !G) return;
  for (const pair of ev.pairs) {
    const A = pair.bodyA.parent, B = pair.bodyB.parent, n = pair.collision.normal;
    const rel = Math.abs((A.velocity.x - B.velocity.x) * n.x + (A.velocity.y - B.velocity.y) * n.y);
    const ea = A.ent, eb = B.ent;
    for (const [X, O, ex, eo] of [[A, B, ea, eb], [B, A, eb, ea]]) {
      if (eo && eo.kind === 'pad' && rel > 2) { eo.bounce = 1; SFX.boing(); fx.pop(eo.body.position.x, 60, 0, 'BOING!', 'teal', .8); }
      if (isProj(ex)) projHit(ex, O, eo, rel);
      if (!isDmg(ex)) continue;
      const mO = O.isStatic ? X.mass * 3 : O.mass, factor = mO / (mO + X.mass) * 2;
      let dmg = Math.max(0, rel - (ex.kind === 'mouse' ? 1.6 : 2.2)) * factor * 6;
      if (ex.kind === 'mouse') dmg *= 1.4;
      if (isProj(eo)) { dmg *= 1.3; const src = eo.kind === 'sub' ? eo.owner : eo; src.dealt += Math.min(dmg, ex.hp); }
      if (dmg > 0.5) damage(ex, dmg, isProj(eo) ? (eo.kind === 'sub' ? eo.owner : eo) : null, rel);
    }
  }
}
function projHit(P, O, eo, rel) {
  const x = P.body.position.x, y = P.body.position.y;
  if (P.kind === 'sub' && P.star && !P.gave) { P.gave = true; addStars(1, x, y); }
  if (P.kind !== 'proj') return;
  if (P.heart) { P.heart = false; explode(x, y, 170, 12, 'heart', P); }
  if (P.heavy && rel > 6) { fx.shock(x, y, '#fb923c', 220); G.cam.shake = 6; SFX.boom(); }
  if (P.hero === 'hamster' && !P.skill && rel > 4) { P.skill = true; explode(x, y, 240, 15, 'confetti', P); endProj(P, true); return; }
  if (!P.landed && (O.label === 'ground' || O.label === 'plat' || (eo && eo.kind === 'block'))) {
    P.landed = true; $('skillBtn').classList.add('hidden'); fx.dust(x, y - P.D.r, 12); SFX.thud(); P.dizzy = 1.4; setSpriteTex(P.spr, heroTex(P.hero, 'dizzy')); if (Math.random() < .35) setTimeout(() => say('Aduh, pusing!'), 600);
    if (rel > 9 && G.slowCool <= 0 && eo) slowMo(x, y);
  }
}
function damage(e, d, src, rel = 0) {
  if (!e.alive) return;
  e.hp -= d;
  if (e.kind === 'block') { if (rel > 3) SFX.hit(e.mat, rel / 12); setCrack(e); if (e.hp <= 0) destroyBlock(e); }
  else if (e.kind === 'special') { if (e.hp <= 0) destroySpecial(e, src); }
  else if (e.kind === 'balloon') popBalloon(e);
  else if (e.kind === 'mouse') {
    e.hurt = .35;
    if (e.boss) { updateBossBar(); if (d > 8) { SFX.uhoh(); fx.pop(e.body.position.x, e.body.position.y + e.D.r + 60, 0, 'Aduh!', 'small', .8); } }
    if (e.hp <= 0) { if (src) src.miceHit++; killMouse(e); }
  }
}
function destroyBlock(e) {
  e.alive = false; Composite.remove(engine.world, e.body); e.mesh.visible = false; G.blocksDown++;
  if (G.mode === 'play' && G.state === 'fly' && (G.hitSayT || 0) <= 0) { G.hitSayT = 2.2; say(pick(['Kena!', 'Wah, roboh!', 'Hebat!', 'Wah, baloknya jatuh!', 'Keren sekali!'])); }
  const p = e.body.position; fx.shatter({ x:p.x, y:p.y, w:e.w, h:e.h, vx:e.body.velocity.x }, e.shape === 'star' ? '#facc15' : COLORS[e.color], e.mat); SFX.breakIt(e.mat);
  if (G.mode === 'free' && G.eduSayT <= 0 && settings.level !== 'mati') { G.eduSayT = 2.6; const t = `${SHAPE_NAME[e.shape]} ${e.color}`; say(`${t}!`, true); fx.pop(p.x, p.y + 50, 0, t.toUpperCase() + '!', 'small', 1); }
  checkChallenge(e);
}
function destroySpecial(e, src) {
  e.alive = false; Composite.remove(engine.world, e.body); e.mesh.visible = false;
  const p = e.body.position;
  if (e.sk === 'gift') { explode(p.x, p.y, 230, 13, 'confetti', src); fx.pop(p.x, p.y + 80, 0, 'KADO!', 'pink'); }
  else { addStars(5, p.x, p.y); fx.sparkle(p.x, p.y, 24, ['#facc15', '#fff7ae', '#ffffff']); fx.pop(p.x, p.y + 70, 0, '+5 ⭐', '', 1); SFX.chest(); }
}
function popBalloon(e) {
  if (!e.alive) return; e.alive = false; Composite.remove(engine.world, [e.body, e.c]); e.mesh.visible = false; e.string.visible = false;
  SFX.balloon(); fx.confetti(e.body.position.x, e.body.position.y, 20, .6); fx.pop(e.body.position.x, e.body.position.y + 40, 0, 'POP!', 'pink', .8);
  if (e.mouse) e.mouse.balloon = null;
}
function explode(x, y, R, power, kind, src) {
  for (const e of ents.values()) {
    if (!e.body || !e.alive || e.body.isStatic || e === src) continue;
    const dx = e.body.position.x - x, dy = e.body.position.y - y, d = Math.hypot(dx, dy); if (d > R) continue;
    const k = 1 - d / R, s = power * k / Math.sqrt(Math.max(1, e.body.mass) * .5);
    Matter.Sleeping.set(e.body, false); Body.setVelocity(e.body, { x:e.body.velocity.x + dx / (d || 1) * s, y:e.body.velocity.y + dy / (d || 1) * s + 3 * k });
    if (isDmg(e)) { const dm = 50 * k * (e.kind === 'mouse' ? 1.2 : 1); if (src) src.dealt += Math.min(dm, e.hp); damage(e, dm, src); }
  }
  fx.shock(x, y, kind === 'heart' ? '#f472b6' : '#facc15', R * 1.4); G.cam.shake = 7; vibrate(25);
  if (kind === 'heart') { fx.hearts(x, y, 26); SFX.boom(); } else { fx.confetti(x, y, 90, 1.2); SFX.confetti(); SFX.boom(); }
}

// ================== tikus ==================
function killMouse(e, silent = false) {
  if (!e.alive) return; e.alive = false; if (e.marker) e.marker.visible = false;
  if (e.balloon) popBalloon(e.balloon);
  Composite.remove(engine.world, e.body);
  setSpriteTex(e.spr, getTex(e.F.kalah[0]));
  const bub = new THREE.Mesh(new THREE.SphereGeometry(e.D.h * .62, 24, 18), new THREE.MeshStandardMaterial({ color:'#bae6fd', transparent:true, opacity:.35, roughness:0, metalness:.2, emissive:'#7dd3fc', emissiveIntensity:.2 }));
  bub.position.y = e.D.h * .1; e.mesh.add(bub); e.bubble = { t:0, mesh:bub, x:e.body.position.x, y:e.body.position.y };
  if (e.mesh.children[1]) e.mesh.children[1].visible = false;
  if (silent) return;
  G.miceDown++; recordStat('mice');
  const n = G.miceDown, p = e.body.position;
  fx.sparkle(p.x, p.y, 14); SFX.pop(); SFX.count(n);
  fx.pop(p.x, p.y + e.D.h + 20, 0, `${n}!`, 'big', 1.3);
  say(`${numWord(n)} tikus!`, true);
  if (Math.random() < .3) setTimeout(() => { fx.pop(p.x, p.y + e.D.h + 110, 0, 'Maaf, kami tidak nakal lagi!', 'small teal', 1.6); say('Maaf, kami tidak nakal lagi!'); }, 1300);
  const al = store.get('enci-album', { items:[], enemies:[] }); if (!al.enemies.includes(e.type)) { al.enemies.push(e.type); store.set('enci-album', al); setTimeout(() => { toast('📒 Stiker baru: ' + e.D.name + '!'); say('Stiker baru!'); }, 2200); }
  if (e.boss) { $('hBoss').classList.add('hidden'); fx.confetti(p.x, p.y + 100, 150, 1.4); SFX.fanfare(); say('Hore! Bos Gugu Gaga Raksasa kalah!', true); slowMo(p.x, p.y); }
  G.misses = 0; G.assist = false;
  if (G.mode === 'play' && G.mice.filter(m => m.alive).length === 1) setTimeout(() => say('Tinggal satu tikus lagi!', true), 1500);
  checkChallenge(e); renderMiceHud();
}
function mouseReact(dt) {
  const P = G.proj, flying = P && P.state === 'fly' && P.body;
  for (const e of G.mice) {
    e.t += dt;
    if (e.bubble) {
      const b = e.bubble; b.t += dt; e.mesh.position.set(b.x + Math.sin(b.t * 3) * 14, b.y + b.t * 90, 0);
      b.mesh.scale.setScalar(1 + Math.sin(b.t * 6) * .04);
      if (b.t > 2.4 && !b.done) { b.done = true; e.mesh.visible = false; fx.sparkle(e.mesh.position.x, e.mesh.position.y + 40, 10, ['#bae6fd', '#fff']); SFX.pop(); }
      continue;
    }
    if (!e.alive) continue;
    let tex = e.F.idle[Math.floor(e.t * 4) % e.F.idle.length];
    if (e.hurt > 0) { e.hurt -= dt; tex = e.F.hit[0]; }
    else if (e.taunt > 0) { e.taunt -= dt; tex = e.F.taunt[Math.floor(e.t * 8) % e.F.taunt.length]; }
    setSpriteTex(e.spr, getTex(tex));
    if (flying && !P.reacted.has(e.id)) { const d = Math.hypot(P.body.position.x - e.body.position.x, P.body.position.y - e.body.position.y);
      if (d < 330 && P.body.velocity.x > 0) { P.reacted.add(e.id); e.react = .6; fx.pop(e.body.position.x, e.body.position.y + e.D.h + 10, 0, '!', 'small', .7); } }
    e.react = Math.max(0, e.react - dt);
    const jump = e.react > 0 ? Math.sin((1 - e.react / .6) * Math.PI) * 26 : 0, peek = Math.sin(e.t * 1.3 + e.id) * 4;
    e.spr.position.set(peek, -e.D.r - 2 + jump, 0);
    const bob = 1 + Math.sin(e.t * 4 + e.id) * .03 + (e.taunt > 0 ? Math.sin(e.t * 20) * .05 : 0);
    e.spr.scale.y = Math.abs(e.spr.scale.y) * 0 + e.D.h * bob;
    // panah penanda kalau tinggal sedikit (terlihat walau tertutup benda)
    const left = G.mice.filter(m => m.alive).length;
    if ((left <= 1 || G.throws >= 4) && G.mode === 'play') {
      if (!e.marker) { e.marker = new THREE.Sprite(new THREE.SpriteMaterial({ map:arrowTex(), depthTest:false, transparent:true })); e.marker.renderOrder = 20; e.marker.scale.set(70, 70, 1); scene.add(e.marker); e.mesh.userData.marker = e.marker; }
      e.marker.visible = true; e.marker.position.set(e.body.position.x, e.body.position.y + e.D.h + 40 + Math.abs(Math.sin(e.t * 5)) * 30, 60);
    }
  }
}

let ARROW = null;
function arrowTex() {
  if (ARROW) return ARROW; const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d');
  g.beginPath(); g.moveTo(14, 26); g.lineTo(114, 26); g.lineTo(64, 112); g.closePath(); g.lineJoin = 'round';
  g.lineWidth = 16; g.strokeStyle = '#be185d'; g.stroke(); g.fillStyle = '#facc15'; g.fill();
  ARROW = new THREE.CanvasTexture(c); ARROW.colorSpace = THREE.SRGBColorSpace; return ARROW;
}
// ================== hadiah & bintang ==================
function addStars(n, x, y) {
  S.stars += n; saveS(); SFX.star(); fx.sparkle(x, y, 6 + n, ['#facc15', '#fff7ae']);
  $('hStars').textContent = `⭐ ${S.stars}`; $('hStars').classList.remove('pop-in'); void $('hStars').offsetWidth; $('hStars').classList.add('pop-in');
}

// ================== tantangan di dunia (edukasi) ==================
function startChallenge() {
  const alive = [...ents.values()].filter(e => e.kind === 'block' && e.alive);
  const types = [];
  if (settings.cats.includes('warna') && alive.length) types.push('warna');
  if (settings.cats.includes('bentuk') && alive.some(e => e.shape === 'tri' || e.shape === 'circle' || e.shape === 'star')) types.push('bentuk');
  if (settings.cats.includes('posisi') && G.mice.filter(m => m.alive).length >= 2) types.push('posisi');
  if (!types.length) return;
  const t = pick(types);
  if (t === 'warna') { const c = pick([...new Set(alive.map(e => e.color))]); G.challenge = { t, key:c, text:`Robohkan balok ${c.toUpperCase()}!`, voice:`Ayo robohkan balok warna ${c}!`, sw:COLORS[c] }; }
  else if (t === 'bentuk') { const sh = pick([...new Set(alive.filter(e => e.shape !== 'box' && e.shape !== 'plank').map(e => e.shape))]); G.challenge = { t, key:sh, text:`Kenai bentuk ${SHAPE_NAME[sh].toUpperCase()}!`, voice:`Ayo kenai bentuk ${SHAPE_NAME[sh]}!` }; }
  else { const top = G.mice.filter(m => m.alive && !m.boss).sort((a, b) => b.body.position.y - a.body.position.y)[0]; if (!top) return;
    G.challenge = { t, key:top.id, text:'Kalahkan tikus paling ATAS!', voice:'Ayo kalahkan tikus yang paling atas!' }; }
  $('hChallenge').innerHTML = (G.challenge.sw ? `<i class="sw" style="background:${G.challenge.sw}"></i>` : '🎯') + G.challenge.text;
  $('hChallenge').classList.remove('hidden'); $('hChallenge').classList.add('pop-in');
  setTimeout(() => say(G.challenge ? G.challenge.voice : '', true), 300);
}
function chalMatch(e) {
  const C = G.challenge; if (!C) return false;
  if (C.t === 'warna') return e.kind === 'block' && e.color === C.key;
  if (C.t === 'bentuk') return e.kind === 'block' && e.shape === C.key;
  return e.id === C.key;
}
function checkChallenge(e) {
  if (!G.challenge || !chalMatch(e)) return;
  const C = G.challenge; G.challenge = null; $('hChallenge').classList.add('hidden');
  const p = e.body.position; fx.confetti(p.x, p.y, 50); SFX.right(); addStars(10, p.x, p.y);
  fx.pop(p.x, p.y + 120, 0, 'PINTAR! +10⭐', 'pink', 1.5);
  say(C.t === 'warna' ? `Pintar! Itu balok ${C.key}!` : C.t === 'bentuk' ? `Pintar! Itu ${SHAPE_NAME[C.key]}!` : 'Pintar! Itu yang paling atas!', true);
  const R = store.get('ketapel-report', {}); const d = new Date(); const k = `${d.getFullYear()}-${d.getMonth() + 1}-${d.getDate()}`; R[k] = R[k] || {};
  const cat = C.t === 'warna' ? 'warna' : C.t === 'bentuk' ? 'bentuk' : 'posisi'; R[k][cat] = R[k][cat] || { ok:0, bad:0 }; R[k][cat].ok++; store.set('ketapel-report', R);
}
function challengeTick(dt) {
  const C = G.challenge; if (!C) return;
  G.chalT += dt; const k = (Math.sin(G.chalT * 6) + 1) * .5 * .45;
  for (const e of ents.values()) {
    if (e.kind === 'block' && e.alive) { const on = chalMatch(e); e.mesh.material.emissive.setRGB(on ? k : 0, on ? k : 0, on ? k * .6 : 0);
      if (on) { const p = e.body.position; if (Math.hypot(p.x - e.home.x, p.y - e.home.y) > 45 || Math.abs(e.body.angle - e.home.a) > .7) checkChallenge(e); } }
  }
  if (C && C.t === 'posisi') { const m = ents.get(C.key); if (m && m.alive && Math.random() < dt * 3) fx.trail(m.body.position.x, m.body.position.y + m.D.h + 30, '#facc15', 'star', 30); }
}

// ================== efek lambat & kamera ==================
function slowMo(x, y) { if (G.slowCool > 0) return; G.slow = .7; G.slowCool = 2.5; G.cam.focus = { x, y }; $('slowTag').style.opacity = 1; }
function camFit() {
  const L = G.L, x0 = SLING.x - 170, x1 = Math.max(L ? L.width - 120 : 1500, 1350);
  const aspect = camera.aspect, tanV = Math.tan(THREE.MathUtils.degToRad(camera.fov / 2));
  const dW = (x1 - x0) * .5 / (tanV * aspect), dH = 300 / tanV;
  return { x:(x0 + x1) / 2, y:240, d:Math.max(dW, dH, 760) };
}
function updateCamera(dt) {
  const C = G.cam, fit = camFit(); let tx = fit.x, ty = fit.y, td = fit.d;
  const P = G.proj;
  if (G.slow > 0 && C.focus) { tx = C.focus.x; ty = C.focus.y + 120; td = Math.min(fit.d * .55, 1300); }
  else if (C.mode === 'follow' && P && P.body) {
    const px = P.body.position.x, py = P.body.position.y, k = clamp((px - SLING.x) / Math.max(400, (G.L.width - 300 - SLING.x)), 0, 1);
    tx = clamp(px + 180, fit.x - 300, fit.x + 900); ty = Math.max(320, py * .7 + 140); td = fit.d * (.72 + k * .2);
  } else if (C.mode === 'replay' && C.target) { tx = C.target.x + 150; ty = Math.max(320, C.target.y * .7 + 140); td = fit.d * .8; }
  else if (C.mode === 'menu') { tx = fit.x + Math.sin(performance.now() / 6000) * 300; td = fit.d * .9; ty = 380; }
  C.x = damp(C.x, tx, 3, dt); C.y = damp(C.y, ty, 3, dt); C.d = damp(C.d, td, 2.5, dt);
  C.shake = Math.max(0, C.shake - dt * 18);
  const sx = (Math.random() - .5) * C.shake, sy = (Math.random() - .5) * C.shake;
  camera.position.set(C.x + sx, C.y + C.d * .12 + sy, C.d); camera.lookAt(C.x + sx, C.y - 20, 0);
}

// ================== putar ulang lemparan terbaik ==================
function recordFrame() {
  const R = G.rec; if (!R || R.frames.length > 480) return;
  const f = new Map();
  for (const e of ents.values()) if (e.alive && e.body && !e.body.isStatic && (e.kind !== 'mouse' || !e.bubble)) { f.set(e.id, [e.body.position.x, e.body.position.y, e.body.angle - (e.angle0 || 0)]); R.ents.set(e.id, e); }
  R.frames.push(f);
}
let replay = null;
function startReplay(done) {
  const B = G.best; if (!B || B.frames.length < 20) { done(); return; }
  replay = { t:0, done, prev:new Set() }; G.cam.mode = 'replay'; $('replayTag').classList.remove('hidden');
  for (const e of ents.values()) if (e.mesh && e.kind !== 'plat' && e.kind !== 'pad') e.mesh.visible = false;
  for (const e of B.ents.values()) if (e.kind === 'mouse') { setSpriteTex(e.spr, getTex(e.F.idle[0])); if (e.bubble) e.bubble.mesh.visible = false; if (e.mesh.children[1]) e.mesh.children[1].visible = true; }
  say('Lihat! Hebat sekali!', true);
}
function replayTick(dt) {
  const R = replay, B = G.best, N = B.frames.length;
  R.t += dt * 60 * .85;                                   // diputar sedikit lebih lambat, tetap halus
  const fi = Math.min(N - 1, Math.floor(R.t)), k = R.t - fi, A = B.frames[fi], C = B.frames[Math.min(N - 1, fi + 1)], now = new Set();
  for (const [id, a] of A) {
    const e = B.ents.get(id); if (!e || !e.mesh) continue; now.add(id);
    const c = C.get(id) || a, x = a[0] + (c[0] - a[0]) * k, y = a[1] + (c[1] - a[1]) * k, r = a[2] + (c[2] - a[2]) * k;
    e.mesh.visible = true; e.mesh.position.set(x, y, 0); if (e.kind !== 'mouse') e.mesh.rotation.z = r;
    if (id === B.projId) G.cam.target = { x, y };
  }
  for (const id of R.prev) if (!now.has(id)) { const e = B.ents.get(id); if (!e) continue; e.mesh.visible = false;
    if (e.kind === 'block') { fx.shatter({ x:e.mesh.position.x, y:e.mesh.position.y, w:e.w, h:e.h }, COLORS[e.color] || '#facc15', e.mat); SFX.breakIt(e.mat); }
    if (e.kind === 'mouse') { fx.sparkle(e.mesh.position.x, e.mesh.position.y, 14); SFX.pop(); } }
  R.prev = now;
  if (R.t >= N - 1) endReplay();
}
function endReplay() { if (!replay) return; const d = replay.done; replay = null; $('replayTag').classList.add('hidden'); G.cam.mode = 'overview'; d(); }

// ================== alur lemparan ==================
function endProj(P, instant = false) {
  if (P.state === 'done') return; P.state = 'done'; P.alive = false; $('skillBtn').classList.add('hidden');
  if (P.body) Composite.remove(engine.world, P.body);
  fx.dust(P.mesh.position.x, P.mesh.position.y, 8, '#ffffff'); P.mesh.visible = false; P.mesh.userData.shadow.visible = false;
  for (const s of G.subs) { if (s.alive) { s.alive = false; Composite.remove(engine.world, s.body); s.mesh.visible = false; } } G.subs = [];
  // nilai lemparan untuk putar ulang
  if (G.rec) { const score = P.dealt + P.miceHit * 80; if (!G.best || score > G.best.score) G.best = { ...G.rec, score }; G.rec = null; }
  // kerja sama (2 teman berbeda berturut-turut mengalahkan tikus)
  const L = G.lastThrow;
  if (P.miceHit > 0 && L && L.miceHit > 0 && L.hero !== P.hero) showCombo(L.hero, P.hero);
  G.lastThrow = { hero:P.hero, miceHit:P.miceHit };
  // meleset?
  if (P.miceHit === 0 && P.dealt < 25) {
    G.misses++;
    const m = pick(G.mice.filter(e => e.alive)); if (m && G.mode !== 'free') { m.taunt = 1.4; SFX.giggle(); const line = pick(['Hihi, tidak kena!', 'Mihuuu!', 'Mihuuu!']); fx.pop(m.body.position.x, m.body.position.y + m.D.h + 30, 0, line, 'small pink', 1.4); say(line, true); }
    if (G.misses >= 3 && !G.assist) { G.assist = true; setTimeout(() => { say('Ayo, pasti bisa! Ikuti titik-titiknya ya!', true); toast('✨ Bantuan bidik aktif'); }, 900); }
  }
  // tikus menyerah setelah banyak lemparan
  if (G.throws >= 14 && G.mode !== 'free') for (const m of G.mice) if (m.alive) { fx.pop(m.body.position.x, m.body.position.y + 120, 0, 'Kami menyerah!', 'small teal', 1.5); say('Kami menyerah!', true); killMouse(m); }
  if (FRIENDS.some(f => f.id === P.hero)) { S.friends[P.hero] = Math.max(0, (S.friends[P.hero] || 0) - 1); saveS(); if (!S.friends[P.hero]) P.hero = 'gadis'; }
  setTimeout(() => {
    if (!G || G.ending || scene_ !== 'play') return;
    G.cam.mode = 'overview'; loadSling(P.hero);
    if (S.tut === 1) { S.tut = 2; saveS(); tutorialSelHint(); }
  }, instant ? 900 : 500);
}
function projTick(dt) {
  const P = G.proj; if (!P || P.state !== 'fly') return;
  const b = P.body, sp = Math.hypot(b.velocity.x, b.velocity.y);
  P.t += dt;
  // jejak terbang
  if ((P.trailT -= dt) <= 0 && sp > 3) { P.trailT = .025;
    const tr = TR.cur, col = tr === 'pelangi' ? ['#f87171', '#fb923c', '#facc15', '#4ade80', '#60a5fa', '#a78bfa'][Math.floor(P.t * 20) % 6] : P.D.col;
    fx.trail(b.position.x, b.position.y, col, tr === 'bintang' ? 'star' : tr === 'hati' ? 'heart' : tr === 'gelembung' ? 'bubble' : 'soft', tr === 'gelembung' ? 18 : 28); }
  if (P.heavy) fx.glow(b.position.x, b.position.y, '#fb923c', 140, .08);
  if (P.dizzy > 0) { P.dizzy -= dt; if (Math.random() < dt * 12) fx.trail(b.position.x + Math.cos(P.t * 8) * 30, b.position.y + P.h * .5, '#fde047', 'star', 16); }
  // bantuan bidik: sedikit tertarik ke tikus terdekat
  if (G.assist && !P.landed) { const m = G.mice.filter(e => e.alive).sort((a, c) => Math.abs(a.body.position.x - b.position.x) - Math.abs(c.body.position.x - b.position.x))[0];
    if (m) { const dx = m.body.position.x - b.position.x, dy = m.body.position.y - b.position.y, d = Math.hypot(dx, dy); if (d < 700 && d > 30) Body.setVelocity(b, { x:b.velocity.x + dx / d * .14, y:b.velocity.y + dy / d * .14 }); } }
  // berhenti?
  const out = b.position.y < -300 || b.position.x > G.L.width + 900 || b.position.x < -800;
  if (sp < .35) P.slowT += dt; else P.slowT = 0;
  if (out || P.slowT > .9 || P.t > 9) endProj(P);
}
function tornadoTick(dt) {
  for (const T of G.tornados) {
    T.t += dt; T.x += 330 * dt; T.grp.position.x = T.x; T.grp.rotation.y += dt * 9;
    T.grp.children.forEach((r, i) => { r.position.x = Math.sin(T.t * 8 + i) * 8; r.scale.setScalar(1 + Math.sin(T.t * 6 + i) * .05); });
    for (const e of ents.values()) {
      if (!e.body || !e.alive || e.body.isStatic || isProj(e)) continue;
      const dx = e.body.position.x - T.x; if (Math.abs(dx) > 130 || e.body.position.y > 320) continue;
      Matter.Sleeping.set(e.body, false); Body.setVelocity(e.body, { x:e.body.velocity.x + .5, y:e.body.velocity.y + .75 }); Body.setAngularVelocity(e.body, e.body.angularVelocity + .01);
      const last = T.hit.get(e.id) || 0; if (T.t - last > .35 && isDmg(e)) { T.hit.set(e.id, T.t); const dm = e.kind === 'mouse' ? 6 : 10; G.proj && (G.proj.dealt += dm); damage(e, dm, G.proj); }
    }
    if (T.t > 1.5) { T.dead = true; disposeObj(T.grp); }
  }
  G.tornados = G.tornados.filter(T => !T.dead);
}

// ================== tiap langkah fisika ==================
function beforeStep() {
  for (const e of ents.values()) {
    if (e.kind === 'balloon' && e.alive) { const m = e.mouse; e.body.force.y += (e.body.mass + (m ? m.body.mass : 0)) * .001 * 1.03; e.body.force.x += Math.sin(performance.now() / 900 + e.id) * e.body.mass * .00005; }
  }
  const P = G && G.proj; if (P && P.noGrav > 0 && P.body) { P.body.force.y += P.body.mass * .001; P.noGrav -= 1 / 60; }
}
Events.on(engine, 'beforeUpdate', () => { if (!settling) beforeStep(); });
Events.on(engine, 'collisionStart', onCollide);

function syncMeshes(dt) {
  for (const e of ents.values()) {
    if (!e.body || !e.alive || !e.mesh) continue;
    if (e.kind === 'mouse' && e.bubble) continue;
    const p = e.body.position; e.mesh.position.set(p.x, p.y, 0);
    if (e.kind !== 'mouse') e.mesh.rotation.z = e.body.angle - (e.angle0 || 0);
    if (e.kind === 'balloon' && e.mouse) { const a = e.mouse.body.position, pos = e.string.geometry.attributes.position; pos.setXYZ(0, a.x, a.y + 10, 0); pos.setXYZ(1, p.x, p.y - 36, 0); pos.needsUpdate = true; }
    if (e.kind === 'pad') { e.bounce = Math.max(0, e.bounce - dt * 3); e.top.scale.y = 1 + Math.sin(e.bounce * 20) * e.bounce * .8; }
    // keluar arena
    if ((p.y < -250 || p.x > G.L.width + 1000 || p.x < -900) && !isProj(e)) {
      if (e.kind === 'mouse') killMouse(e); else if (e.kind === 'block') { e.alive = false; Composite.remove(engine.world, e.body); e.mesh.visible = false; }
    }
  }
  const P = G && G.proj;
  if (P && P.mesh) {
    if (P.state === 'fly' && P.body) { P.mesh.position.set(P.body.position.x, P.body.position.y, 0); P.mesh.rotation.z = P.body.angle * .6; }
    const sh = P.mesh.userData.shadow; sh.position.set(P.mesh.position.x, 1, 0); sh.scale.setScalar(clamp(1 - P.mesh.position.y / 900, .3, 1));
    if (P.pop > 0) { P.pop = Math.max(0, P.pop - dt * 3); const s = 1 + Math.sin(P.pop * Math.PI) * .25; P.mesh.scale.set(s, s, 1); }
  }
}

// ================== ronde ==================
function chooseTheme() { let t; do t = pick(THEME_KEYS); while (t === lastTheme && THEME_KEYS.length > 1); lastTheme = t; return t; }
function buildRound(mode) {
  const theme = chooseTheme();
  world.setTheme(theme); setTranspose({ taman:0, pantai:2, salju:-3, malam:-5, permen:4 }[theme]);
  const boss = mode === 'play' && S.sinceBoss >= 4 && (S.sinceBoss >= 5 || Math.random() < .5);
  G.L = genLevel(Math.max(0, S.round - 1), { boss, sandbox:mode === 'free', theme });
  buildLevel(G.L);
  G.mice = [...ents.values()].filter(e => e.kind === 'mouse');
  G.bossEnt = G.mice.find(m => m.boss) || null;
  G.throws = 0; G.miceDown = 0; G.blocksDown = 0; G.best = null; G.lastThrow = null; G.challenge = null; G.ending = false; G.tornados = [];
  $('hChallenge').classList.add('hidden'); $('hBoss').classList.toggle('hidden', !G.bossEnt); updateBossBar();
  $('hRound').textContent = mode === 'free' ? `${THEMES[theme].emoji} Main Bebas` : `${THEMES[theme].emoji} Ronde ${S.round}`;
  $('hMice').classList.toggle('hidden', mode === 'free'); renderMiceHud();
  const c = camFit(); Object.assign(G.cam, { x:c.x, y:c.y, d:c.d, mode:'overview' });
  loadSling(G.hero || 'gadis');
  return { theme, boss };
}
async function nextRound(first = false) {
  if (G.mode === 'play') { S.round++; S.sinceBoss++; saveS(); }
  let info;
  scene_ = 'trans';
  await curtain(first ? 'Ayo mulai!' : 'Dunia baru! 🎲', () => { info = buildRound(G.mode); });
  if (info.boss) { S.sinceBoss = 0; saveS(); }
  scene_ = 'play';
  const T = THEMES[info.theme];
  fx.pop(SLING.x + 700, 700, 0, `${T.emoji} ${T.name}`, 'teal', 2);
  setTimeout(() => {
    if (info.boss) { SFX.uhoh(); say('Awas! Bos Gugu Gaga Raksasa! Dia BESAR sekali!', true); setTimeout(() => say('Ayo Enci, kalahkan Gugu Gaga!', true), 3200); }
    else if (G.mode === 'play') say(pick(['Ayo Enci, kalahkan tikus-tikus!', 'Ayo semua, robohkan bentengnya!', 'Siap? Ayo kita mulai!']), true);
    if (!info.boss && settings.level !== 'mati' && (first || Math.random() < .4)) setTimeout(() => say(T.say, true), 2600);
  }, 500);
  if (G.mode === 'play') {
    recordStat('rounds');
    const lv = settings.level, qChance = lv === 'banyak' ? .55 : lv === 'sedikit' ? .2 : 0, cChance = lv === 'banyak' ? .55 : lv === 'sedikit' ? .25 : 0;
    setTimeout(() => {
      if (scene_ !== 'play') return;
      const doQ = S.round > 1 && Math.random() < qChance;
      const afterQ = res => { if (res && res.ok) { addStars(5, SLING.x + 300, 400); if (res.q.hero && G.state === 'ready') { loadSling(res.q.hero); } } if (Math.random() < cChance) setTimeout(startChallenge, 600); };
      if (doQ) ask(null, afterQ); else afterQ(null);
    }, 5600);
  }
  if (S.tut === 0) setTimeout(tutorialDragHint, 1200);
}
function roundCheck(dt) {
  if (G.mode !== 'play' || G.ending) return;
  if (G.mice.some(m => m.alive) || G.mice.some(m => m.bubble && !m.bubble.done)) return;
  G.ending = true;
  setTimeout(() => {
    SFX.fanfare(); fx.confetti(G.L.width - 500, 400, 120, 1.3); say('Hore! Semua tikus kalah!', true);
    if (G.proj && G.proj.state === 'sling') setSpriteTex(G.proj.spr, heroTex(G.proj.hero, 'win'));
    setTimeout(() => startReplay(showEnd), 1600);
  }, 900);
}
function showEnd() {
  scene_ = 'end'; $('end').classList.remove('hidden');
  const mice = G.mice.length, t = G.throws, stars = t <= Math.ceil(mice / 2) + 1 ? 3 : t <= mice + 2 ? 2 : 1;
  $('endTitle').textContent = G.bossEnt ? 'HORE! BOS KALAH!' : ['', 'HEBAT!', 'KEREN!', 'LUAR BIASA!'][stars];
  [...$('endStars').children].forEach((s, i) => { s.className = ''; if (i < stars) setTimeout(() => { s.className = 'on'; SFX.star(); }, 400 + i * 450); });
  $('endMice').innerHTML = G.mice.map(m => `<div><img src="${imgSrc(mouseIcon(m.type))}" alt=""></div>`).join('');
  [...$('endMice').children].forEach((el, i) => setTimeout(() => { el.insertAdjacentHTML('beforeend', `<b>${i + 1}</b>`); SFX.count(i + 1); say(numWord(i + 1), true); }, 1800 + i * 650));
  const after = 1800 + mice * 650 + 300;
  $('endText').textContent = '';
  setTimeout(() => { $('endText').textContent = `Kita mengalahkan ${mice} tikus! ${G.blocksDown} balok jatuh!`; say(`Kita mengalahkan ${numWord(mice)} tikus!`, true); setTimeout(() => say('Terima kasih, kucing-kucing!', true), 2600); }, after);
  $('endTeam').innerHTML = HEROES.map(h => `<img class="${h.id === 'gadis' ? 'main' : ''}" src="${imgSrc(`img/${h.id}_win.png`)}" alt="">`).join('');
  addStars(stars * 5, SLING.x, 300);
  if (G.bossEnt) { S.trophy++; saveS(); }
  const chest = S.round % 3 === 0 || G.bossEnt;
  $('chest').classList.toggle('hidden', !chest); $('reward').classList.add('hidden');
  $('nextBtn').classList.toggle('hidden', !!chest);
  if (chest) setTimeout(() => say('Ada peti harta! Ketuk petinya!', true), after + 1500);
}
$('chest').onclick = () => {
  $('chest').classList.add('hidden'); SFX.chest(); vibrate(25);
  const r = Math.random(); let txt;
  const c = r < .4 ? unlockCostume() : null;
  if (c) txt = `${c.e} Kostum baru: ${c.name}!`;
  else if (r < .7) { const f = pick(FRIENDS); S.friends[f.id] = (S.friends[f.id] || 0) + 2; saveS(); txt = `🎉 Teman bonus: ${f.name} ×2!`; }
  else { const t = unlockTrail(); if (t) txt = `${t.e} Jejak terbang baru: ${t.name}!`; else { addStars(20, SLING.x, 300); txt = '⭐ +20 bintang!'; } }
  $('reward').textContent = txt; $('reward').classList.remove('hidden');
  say(c ? 'Hore! Dapat kostum baru!' : txt.includes('Teman') ? 'Hore! Dapat teman bonus!' : txt.includes('Jejak') ? 'Hore! Dapat jejak terbang baru!' : 'Hore! Dapat dua puluh bintang!', true);
  $('nextBtn').classList.remove('hidden');
};
$('nextBtn').onclick = () => { SFX.click(); $('end').classList.add('hidden'); nextRound(); };

// ================== HUD ==================
function renderMiceHud() { if (!G) return; $('hMice').innerHTML = G.mice.map(m => `<img class="${m.alive ? '' : 'off'}" src="${imgSrc(mouseIcon(m.type))}" alt="">`).join(''); }
function updateBossBar() { const b = G && G.bossEnt; if (b) $('hBoss').querySelector('i').style.width = Math.max(0, b.hp / b.max * 100) + '%'; }
function renderSel() {
  const box = $('sel'); if (!G) return;
  const list = [...HEROES.map(h => ({ id:h.id, img:`img/${h.id}_idle.png` })), ...FRIENDS.filter(f => (S.friends[f.id] || 0) > 0).map(f => ({ id:f.id, img:`img/item/item${f.item}.png`, n:S.friends[f.id] }))];
  box.innerHTML = list.map(o => `<button class="sb${o.id === G.hero ? ' on' : ''}" data-id="${o.id}"><img src="${imgSrc(o.img)}" alt=""><span class="ic">${heroDef(o.id).icon}</span>${o.n ? `<span class="n">${o.n}</span>` : ''}</button>`).join('');
  box.classList.toggle('lock', G.state !== 'ready');
}
$('sel').addEventListener('pointerdown', e => {
  e.stopPropagation(); const b = e.target.closest('[data-id]'); if (!b || !G || G.state !== 'ready' || quizOpen()) return;
  const id = b.dataset.id; if (id === G.hero) return; loadSling(id); hideHand();
  const D = heroDef(id); id === 'gadis' ? SFX.giggle() : SFX.meow(); say(D.name, true); fx.sparkle(SLING.x, SLING.y + 40, 10);
});

// ================== kerja sama ==================
function showCombo(a, b) {
  const box = $('combo'); box.innerHTML = `<img src="${imgSrc(heroImg(a))}" alt=""><img src="${imgSrc(heroImg(b))}" alt=""><b>KERJA SAMA! 🙌</b>`;
  box.classList.remove('hidden'); SFX.fanfare(); say('Kerja sama! Hebat sekali!', true); addStars(5, SLING.x + 400, 400);
  setTimeout(() => box.classList.add('hidden'), 1700);
}
const heroImgIdle = id => { const f = FRIENDS.find(x => x.id === id); return f ? `img/item/item${f.item}.png` : `img/${id}_jump.png`; };
const heroImg = id => { const f = FRIENDS.find(x => x.id === id); return f ? `img/item/item${f.item}.png` : `img/${id}_win.png`; };

// ================== tutorial tangan ==================
let handAnim = null;
function screenOf(x, y) { const v = new THREE.Vector3(x, y, 0).project(camera); return { x:(v.x + 1) / 2 * innerWidth, y:(1 - v.y) / 2 * innerHeight }; }
function tutorialDragHint() {
  if (S.tut !== 0) return; $('hand').classList.remove('hidden'); say('Tarik ke belakang, lalu lepaskan!', true);
  handAnim = t => { const p = screenOf(SLING.x, SLING.y), k = (t / 1600) % 1, e = Math.min(1, k / .6);
    $('hand').style.left = (p.x - e * innerWidth * .1) + 'px'; $('hand').style.top = (p.y + e * innerHeight * .08) + 'px'; $('hand').style.opacity = k > .8 ? 0 : 1; };
}
function tutorialTapHint() { $('hand').classList.remove('hidden'); say('Ketuk layar untuk jurus!', true); handAnim = t => { const s = 1 + Math.sin(t / 120) * .15; $('hand').style.left = innerWidth * .5 + 'px'; $('hand').style.top = innerHeight * .45 + 'px'; $('hand').style.transform = `scale(${s})`; $('hand').style.opacity = 1; }; setTimeout(hideHand, 2200); }
function tutorialSelHint() { const r = $('sel').getBoundingClientRect(); $('hand').classList.remove('hidden'); say('Ketuk gambar untuk ganti teman!', true);
  handAnim = t => { $('hand').style.left = (r.left + r.width * .5 + Math.sin(t / 300) * r.width * .4) + 'px'; $('hand').style.top = (r.top - innerHeight * .08) + 'px'; $('hand').style.transform = ''; $('hand').style.opacity = 1; };
  setTimeout(() => { hideHand(); S.tut = 3; saveS(); }, 4500); }
function hideHand() { handAnim = null; $('hand').classList.add('hidden'); $('hand').style.transform = ''; }

// ================== masukan sentuh ==================
const cv = $('c');
function wpp() { return 2 * G.cam.d * Math.tan(THREE.MathUtils.degToRad(camera.fov / 2)) / innerHeight; }
cv.addEventListener('pointerdown', ev => {
  initAudio(); startMusic();
  if (fs.want && FS_OK && !isFS() && scene_ === 'play') enterFS();
  if (scene_ !== 'play' || !G || quizOpen()) return;
  if (replay) { endReplay(); return; }
  if (G.state === 'fly') { useSkill(); return; }
  if (G.state === 'ready') {
    try { cv.setPointerCapture(ev.pointerId); } catch (e) {}
    G.aim = { sx:ev.clientX, sy:ev.clientY, k:wpp(), pull:{ x:0, y:0 } }; G.pullCount = 0; G.state = 'aim';
    setSpriteTex(G.proj.spr, heroTex(G.proj.hero, 'happy')); hideHand();
  }
});
cv.addEventListener('pointermove', ev => {
  if (!G || G.state !== 'aim') return;
  const A = G.aim, pull = aimPull({ x:(ev.clientX - A.sx) * A.k * 1.25, y:-(ev.clientY - A.sy) * A.k * 1.25 });
  A.pull = pull; const len = Math.hypot(pull.x, pull.y), lvl = len > MAX_PULL * .93 ? 3 : len > MAX_PULL * .6 ? 2 : len > MAX_PULL * .28 ? 1 : 0;
  if (lvl > G.pullCount) { G.pullCount = lvl; SFX.count(lvl); SFX.stretch(lvl / 3); if (settings.level !== 'mati') { say(numWord(lvl), true); fx.pop(SLING.x + pull.x, SLING.y + pull.y + 90, 0, String(lvl), 'big', .8); } vibrate(8); }
  else if (lvl < G.pullCount - 1) G.pullCount = lvl;
});
function release() {
  if (!G || G.state !== 'aim') return;
  const p = G.aim.pull; G.aim = null; fx.setDots([]);
  if (Math.hypot(p.x, p.y) < 35) { G.state = 'ready'; G.proj.mesh.position.set(SLING.x, SLING.y, 0); sling.set(SLING); setSpriteTex(G.proj.spr, heroTex(G.proj.hero, 'idle')); return; }
  launch(p);
}
cv.addEventListener('pointerup', release); cv.addEventListener('pointercancel', release);
function aimTick() {
  if (!G || G.state !== 'aim') return;
  const p = G.aim.pull, pos = { x:SLING.x + p.x, y:SLING.y + p.y };
  G.proj.mesh.position.set(pos.x, pos.y, 0); sling.set(pos);
  const len = Math.hypot(p.x, p.y) / MAX_PULL, sq = 1 + len * .18; G.proj.spr.scale.x = Math.sign(G.proj.spr.scale.x) * Math.abs(G.proj.spr.scale.x); G.proj.mesh.scale.set(sq, 1 / sq, 1);
  G.proj.mesh.rotation.z = Math.atan2(-p.y, -p.x) * .25;
  if (len > .12) fx.setDots(predict(pos, { x:-p.x * LAUNCH_K, y:-p.y * LAUNCH_K }, G.assist ? 40 : 18, 4, true), G.assist ? 1.15 : 1); else fx.setDots([]);
}

// ================== menu, jeda, orang tua ==================
function startGame(mode) {
  initAudio(); startMusic(); SFX.click(); if (fs.want && FS_OK) enterFS();
  G = newG(mode); G.hero = 'gadis'; showOnly(''); $('hud').classList.remove('hidden');
  $('hStars').textContent = `⭐ ${S.stars}`;
  nextRound(true);
  say(mode === 'free' ? 'Main bebas! Robohkan semua balok!' : 'Ayo Super Enci, robohkan benteng tikus!', true);
}
function showMenu() {
  scene_ = 'menu'; showOnly('menu'); $('hud').classList.add('hidden'); $('skillBtn').classList.add('hidden'); hideHand(); closeQuiz(); stopSay();
  $('mInfo').textContent = `🏆 ${S.trophy} · Ronde ${S.round} · ⭐ ${S.stars}`;
  $('mTeam').innerHTML = HEROES.map(h => `<img class="${h.id === 'gadis' ? 'main' : ''}" src="${imgSrc(`img/${h.id}_${h.id === 'gadis' ? 'happy' : 'idle'}.png`)}" alt="">`).join('');
  // dunia hidup di belakang menu
  G = newG('menu'); const theme = chooseTheme(); world.setTheme(theme); G.L = genLevel(2, { sandbox:true, theme }); buildLevel(G.L); G.mice = [];
  G.cam.mode = 'menu'; const c = camFit(); Object.assign(G.cam, { x:c.x, y:c.y, d:c.d });
}
$('playBtn').onclick = () => startGame('play');
$('freeBtn').onclick = () => startGame('free');
$('wardBtn').onclick = () => { SFX.click(); openWardrobe(); };
$('wardBtn2').onclick = () => { SFX.click(); openWardrobe(() => { if (G && G.state === 'ready') loadSling(G.hero); }); };
$('trailBtn').onclick = () => { SFX.click(); openTrail(); };
holdBtn($('parentBtn'), () => openParent());
holdBtn($('parentBtn2'), () => openParent());
holdBtn($('fsBtn'), () => { if (isFS()) { fs.want = false; exitFSsafe(); } else { fs.want = true; enterFS(); } store.set('ketapel-fs', fs.want); });
function exitFSsafe() { try { (document.exitFullscreen || document.webkitExitFullscreen).call(document); } catch (e) {} }
$('pauseBtn').onclick = e => { e.stopPropagation(); if (scene_ !== 'play' || quizOpen()) return; SFX.click(); scene_ = 'pause'; showOnly('pause'); stopSay(); };
$('pauseBtn').addEventListener('pointerdown', e => e.stopPropagation());
$('skillBtn').addEventListener('pointerdown', e => { e.stopPropagation(); e.preventDefault(); if (scene_ === 'play' && G && G.state === 'fly') useSkill(); });
$('resumeBtn').onclick = () => { SFX.click(); scene_ = 'play'; showOnly(''); };
holdBtn($('homeBtn'), () => showMenu());
holdBtn($('newRoundBtn'), () => { showOnly(''); scene_ = 'play'; nextRound(); });
holdBtn($('breakGo'), () => { G.playSecs = 0; showOnly(''); scene_ = 'play'; say('Ayo main lagi!', true); });
$('breakMenu').onclick = () => { G.playSecs = 0; showMenu(); };
document.addEventListener('visibilitychange', () => { if (document.hidden && scene_ === 'play') { scene_ = 'pause'; showOnly('pause'); stopSay(); } });
setMusicSource(() => scene_ === 'loading' ? null : (scene_ === 'menu' ? 'menu' : (G && G.bossEnt && G.bossEnt.alive ? 'boss' : 'main')));

// ================== ukuran layar & kualitas ==================
function resize() { renderer.setSize(innerWidth, innerHeight, false); camera.aspect = innerWidth / innerHeight; camera.updateProjectionMatrix(); }
addEventListener('resize', resize); resize();
let perf = { n:0, sum:0, done:false };
function autoQuality(dt) {
  if (perf.done || scene_ !== 'play') return; perf.n++; perf.sum += dt;
  if (perf.n >= 150) { perf.done = true; const avg = perf.sum / perf.n;
    if (avg > .026) { renderer.setPixelRatio(1); world.sun.castShadow = false; fx.setQuality(.5); resize(); }
    else if (avg > .019) { renderer.setPixelRatio(Math.min(1.5, devicePixelRatio || 1)); fx.setQuality(.75); resize(); } }
}

// ================== putaran utama ==================
let last = performance.now(), acc = 0;
function frame(t) {
  requestAnimationFrame(frame);
  const dt = Math.min(.05, (t - last) / 1000); last = t;
  if (G && G.L) {
    const live = scene_ === 'play' && !quizOpen() && !replay;
    if (live) {
      G.slowCool -= dt; if (G.slow > 0) { G.slow -= dt; if (G.slow <= 0) $('slowTag').style.opacity = 0; }
      engine.timing.timeScale = G.slow > 0 ? .3 : 1;
      acc += dt; let n = 0;
      while (acc >= 1 / 60 && n < 4) { Engine.update(engine, STEP); acc -= 1 / 60; n++; if (G.rec) recordFrame(); }
      projTick(dt); tornadoTick(dt); challengeTick(dt); roundCheck(dt);
      G.eduSayT -= dt; G.hitSayT = (G.hitSayT || 0) - dt;
      if (G.state === 'ready' && G.mode !== 'menu') { G.idleT = (G.idleT || 0) + dt; if (G.idleT > 9) { G.idleT = 0; say(pick(['Ayo tarik ketapelnya!', 'Ayo Enci, lempar lagi!', 'Tikusnya masih ada, ayo!'])); } } else G.idleT = 0;
      // pengingat istirahat
      G.playSecs += dt; G.statT += dt; if (G.statT > 10) { recordStat('secs', 10); G.statT = 0; }
      if (settings.breakMin > 0 && G.playSecs > settings.breakMin * 60 && G.state === 'ready') { scene_ = 'break'; showOnly('breakScr'); say('Waktunya istirahat! Matanya capek.', true); }
    } else acc = 0;
    if (replay) replayTick(dt);
    if (G.mice) mouseReact(dt);
    if (!replay) syncMeshes(dt);
    aimTick();
    sling.update(dt, G.state === 'aim');
    if (G.proj && G.proj.state === 'sling' && G.state === 'ready') { const P = G.proj; P.mesh.position.set(SLING.x, SLING.y + Math.sin(t / 400) * 3, 0); P.mesh.rotation.z = Math.sin(t / 700) * .06; if (P.pop <= 0) P.mesh.scale.set(1, 1 + Math.sin(t / 300) * .025, 1); }
    updateCamera(dt);
    world.update(dt, G.cam.x);
    fx.update(G.slow > 0 ? dt * .4 : dt);
    autoQuality(dt);
  }
  if (handAnim) handAnim(t);
  renderer.render(scene, camera);
}

// ================== mulai ==================
preloadAll(k => { $('bar').firstElementChild.style.width = (k * 100) + '%'; }).then(() => setTimeout(showMenu, 300));
requestAnimationFrame(frame);
document.addEventListener('pointerdown', () => { initAudio(); startMusic(); preloadVoice(); }, { once:false });
window.__game = { ask, get G() { return G; }, S, ents, engine, startGame, showMenu, nextRound, killMouse, useSkill, launch, get scene() { return scene_; } };
