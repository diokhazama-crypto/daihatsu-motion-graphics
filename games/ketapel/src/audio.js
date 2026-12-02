// Suara: semua dibuat langsung dengan Web Audio (tanpa file, tetap offline)
import { store } from './util.js';

export const audio = {
  ctx: null, sfxOn: store.get('ketapel-sfx', true), musicOn: store.get('ketapel-music', true), voiceOn: store.get('ketapel-voice', true),
};
let busS, busM, noiseBuf;

export function initAudio() {
  if (!audio.ctx) {
    try { audio.ctx = new (window.AudioContext || window.webkitAudioContext)(); } catch (e) { return; }
    const AC = audio.ctx;
    const comp = AC.createDynamicsCompressor(); comp.threshold.value = -14; comp.ratio.value = 4; comp.connect(AC.destination);
    busS = AC.createGain(); busM = AC.createGain(); busS.connect(comp); busM.connect(comp);
    const d = AC.createDelay(1), fb = AC.createGain(), wet = AC.createGain(), lp = AC.createBiquadFilter();
    d.delayTime.value = .21; fb.gain.value = .26; wet.gain.value = .16; lp.type = 'lowpass'; lp.frequency.value = 3000;
    busS.connect(d); busM.connect(d); d.connect(lp); lp.connect(fb); fb.connect(d); lp.connect(wet); wet.connect(comp);
    noiseBuf = AC.createBuffer(1, AC.sampleRate, AC.sampleRate);
    const ch = noiseBuf.getChannelData(0); for (let i = 0; i < ch.length; i++) ch[i] = Math.random() * 2 - 1;
    applyVol();
  }
  if (audio.ctx.state === 'suspended') audio.ctx.resume();
}
export function applyVol() { if (!audio.ctx) return; busS.gain.value = audio.sfxOn ? 1 : 0; busM.gain.value = audio.musicOn ? .45 : 0; }

const mtof = m => 440 * Math.pow(2, (m - 69) / 12);
function osc(f, t, dur, { type = 'sine', vol = .2, a = .005, f2 = null, bus = busS, vib = 0, vibF = 0 } = {}) {
  const AC = audio.ctx, o = AC.createOscillator(), g = AC.createGain();
  o.type = type; o.frequency.setValueAtTime(f, t); if (f2) o.frequency.exponentialRampToValueAtTime(f2, t + dur);
  if (vib) { const l = AC.createOscillator(), lg = AC.createGain(); l.frequency.value = vibF; lg.gain.value = vib; l.connect(lg); lg.connect(o.frequency); l.start(t); l.stop(t + dur + .05); }
  g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(vol, t + a); g.gain.exponentialRampToValueAtTime(.0008, t + dur);
  o.connect(g); g.connect(bus); o.start(t); o.stop(t + dur + .05);
}
function noise(t, dur, { vol = .2, type = 'highpass', f = 6000, f2 = null, q = 1, bus = busS } = {}) {
  const AC = audio.ctx, src = AC.createBufferSource(), fl = AC.createBiquadFilter(), g = AC.createGain();
  src.buffer = noiseBuf; fl.type = type; fl.frequency.setValueAtTime(f, t); if (f2) fl.frequency.exponentialRampToValueAtTime(f2, t + dur); fl.Q.value = q;
  g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(.0008, t + dur);
  src.connect(fl); fl.connect(g); g.connect(bus); src.start(t, Math.random() * .5); src.stop(t + dur + .02);
}
const marimba = (m, t, vol = .18, bus = busS) => { const f = mtof(m); osc(f, t, .45, { vol, bus }); osc(f * 4, t, .12, { vol:vol * .25, bus }); };
const glock = (m, t, vol = .12, bus = busS) => { const f = mtof(m); osc(f, t, .9, { vol, bus, a:.002 }); osc(f * 2.76, t, .35, { vol:vol * .35, bus, a:.002 }); };
const pluck = (m, t, vol = .22, bus = busS) => osc(mtof(m), t, .3, { type:'triangle', vol, bus });
const ok = () => audio.ctx && audio.ctx.state === 'running';
const now = () => audio.ctx.currentTime + .01;

let lastHit = 0;
export const SFX = {
  click:   () => { if (!ok()) return; marimba(79, now(), .15); },
  tap:     () => { if (!ok()) return; glock(84 + [0, 2, 4, 7, 9][Math.random() * 5 | 0], now(), .08); },
  stretch: k => { if (!ok()) return; osc(140 + k * 220, now(), .09, { type:'triangle', vol:.05, f2:160 + k * 240 }); },
  launch:  () => { if (!ok()) return; const t = now(); osc(180, t, .35, { type:'triangle', vol:.12, f2:700 }); noise(t, .35, { vol:.12, type:'bandpass', f:600, f2:2400, q:.8 }); },
  whoosh:  () => { if (!ok()) return; noise(now(), .5, { vol:.06, type:'bandpass', f:400, f2:1600, q:1.5 }); },
  hit: (mat, power = 1) => {
    if (!ok()) return; const t = now(); if (t - lastHit < .04) return; lastHit = t; const v = Math.min(1, power);
    if (mat === 'glass' || mat === 'ice') { for (let i = 0; i < 4; i++) osc(2000 + Math.random() * 2400, t + i * .02, .12, { vol:.03 * v }); noise(t, .15, { vol:.07 * v, f:5000 }); }
    else if (mat === 'stone') { osc(90, t, .18, { vol:.25 * v, f2:50 }); noise(t, .1, { vol:.08 * v, type:'lowpass', f:900 }); }
    else { osc(180 + Math.random() * 60, t, .12, { type:'triangle', vol:.14 * v, f2:110 }); noise(t, .06, { vol:.06 * v, type:'bandpass', f:1200, q:2 }); }
  },
  breakIt: mat => {
    if (!ok()) return; const t = now();
    if (mat === 'glass' || mat === 'ice') { for (let i = 0; i < 9; i++) osc(1800 + Math.random() * 3000, t + i * .025, .2, { vol:.035 }); noise(t, .35, { vol:.12, f:4000 }); }
    else if (mat === 'stone') { osc(70, t, .35, { vol:.3, f2:35 }); noise(t, .4, { vol:.15, type:'lowpass', f:700 }); }
    else { noise(t, .25, { vol:.16, type:'bandpass', f:900, q:1 }); osc(140, t, .2, { type:'square', vol:.04, f2:70 }); }
  },
  pop:     () => { if (!ok()) return; const t = now(); osc(320, t, .09, { vol:.28, f2:1100 }); noise(t, .04, { vol:.06, f:3000 }); glock(86, t + .04, .07); },
  boing:   () => { if (!ok()) return; osc(150, now(), .45, { vol:.25, f2:520, vib:35, vibF:16 }); },
  star:    () => { if (!ok()) return; const t = now(); [88, 92, 95, 100].forEach((m, i) => glock(m, t + i * .05, .08)); },
  skill:   () => { if (!ok()) return; const t = now(); noise(t, .4, { vol:.15, type:'bandpass', f:500, f2:4000, q:1.2 }); [72, 76, 79, 84].forEach((m, i) => marimba(m, t + i * .06, .14)); },
  boom:    () => { if (!ok()) return; const t = now(); osc(110, t, .5, { vol:.3, f2:40 }); noise(t, .6, { vol:.22, type:'lowpass', f:1500, f2:200 }); [84, 88, 91].forEach((m, i) => glock(m, t + .1 + i * .06, .06)); },
  confetti:() => { if (!ok()) return; const t = now(); noise(t, .3, { vol:.12, f:3000 }); [79, 84, 88, 91, 96].forEach((m, i) => glock(m, t + i * .04, .07)); },
  balloon: () => { if (!ok()) return; const t = now(); noise(t, .08, { vol:.25, f:1500 }); osc(600, t, .1, { vol:.1, f2:200 }); },
  thud:    () => { if (!ok()) return; osc(120, now(), .15, { vol:.15, f2:60 }); },
  fanfare: () => { if (!ok()) return; const t = now();
    [72, 76, 79, 84, 79, 84].forEach((m, i) => { marimba(m, t + i * .12, .18); glock(m + 12, t + i * .12, .05); });
    [60, 64, 67, 72].forEach(m => osc(mtof(m), t + .72, 1.2, { type:'triangle', vol:.06 })); noise(t + .72, .5, { vol:.05, f:7000 }); },
  uhoh:    () => { if (!ok()) return; const t = now(); [67, 64, 60].forEach((m, i) => marimba(m, t + i * .17, .13)); osc(220, t + .5, .35, { type:'triangle', vol:.06, f2:160, vib:10, vibF:7 }); },
  giggle:  () => { if (!ok()) return; const t = now(); [0, .1, .2, .3].forEach((d, i) => osc(900 + i * 60, t + d, .08, { vol:.07, vib:40, vibF:30 })); },
  meow:    () => { if (!ok()) return; osc(700, now(), .32, { type:'triangle', vol:.1, f2:1000, vib:25, vibF:9 }); },
  right:   () => { if (!ok()) return; const t = now(); [76, 79, 84, 88].forEach((m, i) => glock(m, t + i * .07, .1)); },
  wrong:   () => { if (!ok()) return; const t = now(); marimba(64, t, .12); marimba(60, t + .15, .1); },
  chest:   () => { if (!ok()) return; const t = now(); osc(200, t, .3, { type:'triangle', vol:.1, f2:400 }); [0, 4, 7, 12, 16, 19, 24].forEach((n, i) => glock(76 + n, t + .25 + i * .05, .08)); },
  count:   n => { if (!ok()) return; glock(72 + [0, 2, 4, 5, 7, 9, 11, 12, 14, 16][Math.min(9, n - 1)] , now(), .12); },
};

// ---------- musik ----------
const NOTE = s => { if (!s || s === '_') return null; const m = s.match(/^([A-G])(#?)(\d)$/); return 12 * (+m[3] + 1) + { C:0, D:2, E:4, F:5, G:7, A:9, B:11 }[m[1]] + (m[2] ? 1 : 0); };
const SONGS = {
  main: { bpm:108, drums:true, chords:['C','F','G','C','Am','F','G','G'],
    mel:'C5 _ E5 G5 _ E5 C5 _  F5 _ A5 _ G5 F5 E5 _  D5 _ G5 _ B5 _ G5 _  C6 _ G5 _ E5 _ _ _  A5 _ C6 _ A5 G5 E5 _  F5 _ A5 _ C6 _ A5 _  G5 F5 E5 D5 E5 F5 G5 _  G5 _ _ _ D5 _ _ _' },
  boss: { bpm:132, drums:true, chords:['Am','Am','F','G'],
    mel:'A4 _ C5 A4 E5 _ C5 _  A4 _ C5 A4 E5 D5 C5 B4  A4 _ C5 F5 A5 _ F5 _  G5 _ D5 _ B4 _ D5 _' },
  menu: { bpm:94, drums:false, chords:['C','Am','F','G'],
    mel:'G5 _ _ E5 _ _ C5 _  A5 _ _ G5 _ _ E5 _  F5 _ _ A5 _ _ C6 _  B5 _ _ _ G5 _ _ _' },
};
const CHORD = { C:[48,52,55], G:[43,47,50], Am:[45,48,52], F:[41,45,48] };
for (const k in SONGS) SONGS[k].notes = SONGS[k].mel.trim().split(/\s+/).map(NOTE);
let song = 'menu', step = 0, nextT = 0, timer = null, getWant = () => 'menu', transpose = 0;
export function setMusicSource(fn) { getWant = fn; }
export function setTranspose(n) { transpose = n; }
export function startMusic() {
  if (timer || !audio.ctx) return;
  nextT = audio.ctx.currentTime + .1;
  timer = setInterval(() => {
    const AC = audio.ctx; if (!AC || AC.state !== 'running') return;
    const want = getWant(); if (!want) return;
    if (want !== song) { song = want; step = 0; }
    const S = SONGS[song], dt = 60 / S.bpm / 2;
    if (nextT < AC.currentTime) nextT = AC.currentTime + .05;
    while (nextT < AC.currentTime + .2) { playStep(S, step, nextT); step = (step + 1) % S.notes.length; nextT += dt; }
  }, 40);
}
function playStep(S, i, t) {
  const b = busM, tr = song === 'main' ? transpose : 0, m = S.notes[i];
  if (m) { marimba(m + tr, t, .15, b); glock(m + tr + 12, t, .022, b); }
  const ch = CHORD[S.chords[Math.floor(i / 8) % S.chords.length]], st = i % 8;
  if (st === 0 || st === 4) pluck(ch[0] + tr + (st === 4 ? 7 : 0), t, .2, b);
  if (st === 2 || st === 6) ch.forEach(n => osc(mtof(n + tr + 12), t, .18, { type:'triangle', vol:.03, bus:b }));
  if (S.drums) {
    if (st === 0 || st === 4) osc(110, t, .14, { vol:.2, f2:45, bus:b });
    if (st === 2 || st === 6) noise(t, .1, { vol:.05, type:'bandpass', f:1500, q:.8, bus:b });
    noise(t, .03, { vol:(st % 2 ? .012 : .025), f:8000, bus:b });
  }
}

// ---------- suara Enci ----------
// 1) rekaman suara di dalam game (selalu bunyi, offline)   2) cadangan: suara bawaan HP
const norm = t => t.toLowerCase().replace(/[^a-z0-9 ]/g, ' ').replace(/\s+/g, ' ').trim();
let VOX = (typeof window !== 'undefined' && window.VOX) || null;
if (!VOX) fetch('voice/index.json').then(r => r.json()).then(j => { VOX = {}; for (const k in j) VOX[k] = 'voice/' + j[k]; }).catch(() => {});
const BUF = {}; let cur = null, voiceBus = null;
function loadBuf(src) {
  if (!BUF[src]) BUF[src] = (src.startsWith('data:') ? Promise.resolve(Uint8Array.from(atob(src.split(',')[1]), c => c.charCodeAt(0)).buffer) : fetch(src).then(r => r.arrayBuffer()))
    .then(ab => audio.ctx.decodeAudioData(ab)).catch(() => null);
  return BUF[src];
}
let SYS = null, lastSay = 0;
function pickVoice() { try { const vs = speechSynthesis.getVoices(); SYS = vs.find(v => /^id([-_]|$)/i.test(v.lang)) || vs.find(v => /^ms/i.test(v.lang)) || null; } catch (e) {} }
if (typeof speechSynthesis !== 'undefined') { pickVoice(); speechSynthesis.onvoiceschanged = pickVoice; }
export const hasVoice = () => !!VOX || !!SYS;
export function say(text, important = false) {
  if (!audio.voiceOn || !text) return;
  const t = performance.now(); if (!important && t - lastSay < 1500) return; lastSay = t;
  const src = VOX && VOX[norm(text)];
  if (!src && typeof window !== 'undefined') (window.__missVoice = window.__missVoice || []).push(text);
  if (src && audio.ctx) {
    stopSay(); const my = {}; cur = my;
    if (!voiceBus) { voiceBus = audio.ctx.createGain(); voiceBus.gain.value = 1.6; voiceBus.connect(audio.ctx.destination); }
    loadBuf(src).then(buf => { if (!buf || cur !== my) return; const s = audio.ctx.createBufferSource(); s.buffer = buf; s.playbackRate.value = 1.12; s.connect(voiceBus); s.start(); my.src = s; });
    return;
  }
  if (!SYS) return;
  try { speechSynthesis.cancel(); const u = new SpeechSynthesisUtterance(text); u.voice = SYS; u.lang = SYS.lang; u.pitch = 1.7; u.rate = 1.05; speechSynthesis.speak(u); } catch (e) {}
}
export const stopSay = () => { if (cur && cur.src) { try { cur.src.stop(); } catch (e) {} } cur = null; try { speechSynthesis.cancel(); } catch (e) {} };
export function preloadVoice() { if (VOX && audio.ctx) for (const k in VOX) loadBuf(VOX[k]); }
export const NUM_WORD = ['nol','satu','dua','tiga','empat','lima','enam','tujuh','delapan','sembilan','sepuluh','sebelas','dua belas','tiga belas','empat belas','lima belas','enam belas','tujuh belas','delapan belas','sembilan belas','dua puluh'];
export const numWord = n => NUM_WORD[n] || String(n);
