// Antarmuka: layar, tombol orang tua, panel pengaturan, kostum, jejak
import { $, store } from './util.js';
import { audio, applyVol, SFX, say, hasVoice } from './audio.js';
import { HEROES, COSTUMES, COSTUME, START_COSTUMES, TRAILS } from './assets.js';
import { settings, saveSettings, CATS, reportHTML } from './edu.js';

export const SCREENS = ['loading', 'menu', 'pause', 'parent', 'ward', 'trail', 'end', 'breakScr'];
export function showOnly(id) { for (const s of SCREENS) $(s).classList.toggle('hidden', s !== id); }
export const imgSrc = p => (window.SPR && window.SPR[p]) || '../pahlawan-bertahan/' + p;

let toastT = 0;
export function toast(msg) { const t = $('toast'); t.textContent = msg; t.style.opacity = 1; clearTimeout(toastT); toastT = setTimeout(() => t.style.opacity = 0, 1800); }

// tombol orang tua: tahan 3 detik
export function holdBtn(el, fn) {
  let t0 = 0, raf = 0;
  const stop = () => { cancelAnimationFrame(raf); el.style.setProperty('--p', 0); };
  el.addEventListener('pointerdown', e => {
    e.preventDefault(); t0 = performance.now();
    const tick = () => { const k = (performance.now() - t0) / 3000; el.style.setProperty('--p', Math.min(1, k));
      if (k >= 1) { stop(); t0 = 0; SFX.click(); fn(); } else raf = requestAnimationFrame(tick); };
    raf = requestAnimationFrame(tick);
  });
  const cancel = () => { if (t0) toast('🔒 Tahan 3 detik ya (untuk orang tua)'); t0 = 0; stop(); };
  el.addEventListener('pointerup', cancel); el.addEventListener('pointerleave', cancel); el.addEventListener('pointercancel', cancel);
}

// tirai awan saat ganti dunia
export function curtain(text, mid) {
  return new Promise(res => {
    $('curtainText').textContent = text; $('curtain').classList.add('on');
    setTimeout(() => { mid && mid(); setTimeout(() => { $('curtain').classList.remove('on'); setTimeout(res, 500); }, 450); }, 650);
  });
}

// ---------- layar penuh ----------
const ROOT = document.documentElement;
export const FS_OK = !!(ROOT.requestFullscreen || ROOT.webkitRequestFullscreen);
export const fs = { want:store.get('ketapel-fs', true) };
export const isFS = () => !!(document.fullscreenElement || document.webkitFullscreenElement);
export async function enterFS() {
  try { if (ROOT.requestFullscreen) await ROOT.requestFullscreen({ navigationUI:'hide' }); else if (ROOT.webkitRequestFullscreen) ROOT.webkitRequestFullscreen(); } catch (e) {}
  try { await screen.orientation.lock('landscape'); } catch (e) {}
}
export function exitFS() { try { (document.exitFullscreen || document.webkitExitFullscreen).call(document); } catch (e) {} }

// ---------- kostum (dibagi dengan Super Enci) ----------
export const COST = store.get('enci-costume', null) || { have:START_COSTUMES.slice(), wear:{} };
export const saveCost = () => store.set('enci-costume', COST);
export function unlockCostume() {
  const locked = COSTUMES.filter(c => c.kind === 'hat' && !COST.have.includes(c.id));
  if (!locked.length) return null;
  const c = locked[Math.random() * locked.length | 0]; COST.have.push(c.id); saveCost(); return c;
}
let wHero = 'gadis', onWardChange = () => {};
export function openWardrobe(cb) { onWardChange = cb || (() => {}); renderWard(); $('ward').classList.remove('hidden'); }
function renderWard() {
  const wear = COST.wear[wHero] || {};
  $('wHeroes').innerHTML = HEROES.map(h => `<button class="whero${h.id === wHero ? ' on' : ''}" data-h="${h.id}"><img src="${imgSrc(`img/${h.id}_idle.png`)}" alt=""></button>`).join('');
  $('wPrev').querySelector('img').src = imgSrc(`img/${wHero}_happy.png`);
  $('wPrev').querySelector('span').textContent = wear.hat && COSTUME[wear.hat] ? COSTUME[wear.hat].e : '';
  $('wHats').innerHTML = `<button class="cbtn${!wear.hat ? ' on' : ''}" data-c="">❌</button>` + COSTUMES.filter(c => c.kind === 'hat').map(c => {
    const on = COST.have.includes(c.id); return `<button class="cbtn${wear.hat === c.id ? ' on' : ''}${on ? '' : ' off'}" data-c="${c.id}">${on ? c.e : '🔒'}</button>`; }).join('');
}
$('wHeroes').addEventListener('click', e => { const b = e.target.closest('[data-h]'); if (!b) return; wHero = b.dataset.h; SFX.tap(); renderWard(); say(HEROES.find(h => h.id === wHero).name); });
$('wHats').addEventListener('click', e => {
  const b = e.target.closest('[data-c]'); if (!b) return; const c = b.dataset.c;
  if (c && !COST.have.includes(c)) { SFX.wrong(); say('Yang ini belum terbuka. Main terus ya!'); return; }
  COST.wear[wHero] = { ...(COST.wear[wHero] || {}), hat:c || null }; saveCost(); SFX.star(); if (c) say(COSTUME[c].name); renderWard(); onWardChange();
});
$('wClose').onclick = () => { SFX.click(); $('ward').classList.add('hidden'); };

// ---------- jejak terbang ----------
export const TR = { have:store.get('ketapel-trails', ['warna']), cur:store.get('ketapel-trail', 'warna') };
export function unlockTrail() {
  const locked = TRAILS.filter(t => !TR.have.includes(t.id)); if (!locked.length) return null;
  const t = locked[Math.random() * locked.length | 0]; TR.have.push(t.id); TR.cur = t.id; store.set('ketapel-trails', TR.have); store.set('ketapel-trail', TR.cur); return t;
}
export function openTrail() {
  $('tList').innerHTML = TRAILS.map(t => { const on = TR.have.includes(t.id);
    return `<button class="cbtn${TR.cur === t.id ? ' on' : ''}${on ? '' : ' off'}" data-t="${t.id}" title="${t.name}">${on ? t.e : '🔒'}</button>`; }).join('');
  $('trail').classList.remove('hidden');
}
$('tList').addEventListener('click', e => { const b = e.target.closest('[data-t]'); if (!b) return; const id = b.dataset.t;
  if (!TR.have.includes(id)) { SFX.wrong(); say('Yang ini belum terbuka!'); return; }
  TR.cur = id; store.set('ketapel-trail', id); SFX.star(); say(TRAILS.find(t => t.id === id).name); openTrail(); });
$('tClose').onclick = () => { SFX.click(); $('trail').classList.add('hidden'); };

// ---------- panel orang tua ----------
export function openParent(onClose) {
  const radio = (box, list, cur, set) => {
    $(box).innerHTML = list.map(([v, label]) => `<button class="btn teal small${String(cur) === String(v) ? ' on' : ''}" data-v="${v}">${label}</button>`).join('');
    $(box).onclick = e => { const b = e.target.closest('[data-v]'); if (!b) return; set(b.dataset.v); saveSettings(); SFX.click(); render(); };
  };
  const render = () => {
    const tog = (id, on, label) => { $(id).textContent = `${label}: ${on ? 'ON' : 'OFF'}`; $(id).classList.toggle('on', on); };
    tog('pMusic', audio.musicOn, '🎵 Musik'); tog('pSfx', audio.sfxOn, '🔊 Suara'); tog('pVoice', audio.voiceOn, '🗣️ Suara Enci'); tog('pFs', fs.want, '⛶ Layar Penuh');
    $('pFs').classList.toggle('hidden', !FS_OK); $('pVoice').classList.toggle('hidden', !hasVoice());
    radio('pLevel', [['banyak', '📚 Banyak'], ['sedikit', '📖 Sedikit'], ['mati', '🚫 Mati']], settings.level, v => settings.level = v);
    $('pCats').innerHTML = Object.entries(CATS).map(([k, l]) => `<button class="btn teal small${settings.cats.includes(k) ? ' on' : ''}" data-k="${k}">${l}</button>`).join('');
    radio('pNums', [[2, '2 pilihan'], [3, '3 pilihan'], [4, '4 pilihan'], ['c5', 'Hitung 5'], ['c10', 'Hitung 10'], ['c20', 'Hitung 20']],
      null, v => { if (v[0] === 'c') settings.countMax = +v.slice(1); else settings.choices = +v; });
    [...$('pNums').children].forEach(b => b.classList.toggle('on', b.dataset.v === String(settings.choices) || b.dataset.v === 'c' + settings.countMax));
    radio('pBreak', [[15, '15 menit'], [20, '20 menit'], [30, '30 menit'], [0, 'Mati']], settings.breakMin, v => settings.breakMin = +v);
    $('pReport').innerHTML = reportHTML();
  };
  $('pCats').onclick = e => { const b = e.target.closest('[data-k]'); if (!b) return; const k = b.dataset.k;
    settings.cats = settings.cats.includes(k) ? settings.cats.filter(x => x !== k) : [...settings.cats, k]; saveSettings(); SFX.click(); render(); };
  $('pMusic').onclick = () => { audio.musicOn = !audio.musicOn; store.set('ketapel-music', audio.musicOn); applyVol(); render(); };
  $('pSfx').onclick = () => { audio.sfxOn = !audio.sfxOn; store.set('ketapel-sfx', audio.sfxOn); applyVol(); SFX.click(); render(); };
  $('pVoice').onclick = () => { audio.voiceOn = !audio.voiceOn; store.set('ketapel-voice', audio.voiceOn); if (audio.voiceOn) say('Halo!', true); render(); };
  $('pFs').onclick = () => { fs.want = !fs.want; store.set('ketapel-fs', fs.want); fs.want ? enterFS() : exitFS(); render(); };
  $('pClose').onclick = () => { SFX.click(); $('parent').classList.add('hidden'); onClose && onClose(); };
  render(); $('parent').classList.remove('hidden');
}
