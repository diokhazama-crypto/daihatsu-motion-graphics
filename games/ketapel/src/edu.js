// Edukasi: soal acak dengan pilihan besar untuk diketuk + laporan belajar
import { $, pick, shuffle, randi, store, today } from './util.js';
import { say, SFX, numWord } from './audio.js';
import { HEROES, mouseIcon } from './assets.js';
import { COLORS } from './level.js';

export const CATS = {
  warna:  'Warna',  angka:'Angka', hitung:'Berhitung', bentuk:'Bentuk', huruf:'Huruf',
  ukuran: 'Besar-kecil', posisi:'Atas-bawah', nama:'Nama teman', emosi:'Emosi',
};
export const settings = Object.assign({
  level:'banyak',               // banyak | sedikit | mati
  cats:Object.keys(CATS),       // jenis soal yang aktif
  choices:3,                    // 2 | 3 | 4
  countMax:10,                  // 5 | 10 | 20
  breakMin:20,                  // 0 = mati
}, store.get('ketapel-edu', {}));
export const saveSettings = () => store.set('ketapel-edu', settings);

let streak = 0;
const LETTERS = [['E','Enci'], ['K','Kucing'], ['T','Tikus'], ['B','Bintang'], ['P','Pink'], ['U','Ungu'], ['O','Oranye'], ['S','Salju'], ['A','Awan'], ['M','Merah'], ['H','Hijau'], ['L','Lingkaran']];
const SHAPES = {
  lingkaran:'<circle cx="50" cy="50" r="40"/>',
  segitiga: '<polygon points="50,10 92,88 8,88"/>',
  kotak:    '<rect x="12" y="12" width="76" height="76" rx="6"/>',
  bintang:  '<polygon points="50,6 61,38 95,38 67,58 78,92 50,71 22,92 33,58 5,38 39,38"/>',
  hati:     '<path d="M50 88 C10 60 5 35 25 22 C38 14 48 22 50 30 C52 22 62 14 75 22 C95 35 90 60 50 88Z"/>',
};
const SHAPE_COL = ['#f472b6', '#60a5fa', '#facc15', '#4ade80', '#a78bfa'];
const EMO = { senang:'😊', sedih:'😢', marah:'😠', kaget:'😮' };
const img = p => `<img src="${(window.SPR && window.SPR[p]) || '../pahlawan-bertahan/' + p}" alt="">`;
const n = () => Math.max(2, settings.choices);

// ---------- pembuat soal ----------
function makeQ(cat) {
  const k = n();
  if (cat === 'warna') {
    const keys = shuffle(Object.keys(COLORS)).slice(0, k), ans = pick(keys);
    return { cat, text:`Pilih warna ${ans.toUpperCase()}!`, voice:`Pilih warna ${ans}!`, ok:`Pintar! Itu warna ${ans}!`,
      choices:keys.map(c => ({ id:c, html:`<span class="dot" style="background:${COLORS[c]}"></span>`, name:`warna ${c}` })), ans };
  }
  if (cat === 'angka' || cat === 'hitung') {
    const max = Math.min(settings.countMax, 4 + streak * 2), ans = randi(1, Math.max(3, max));
    const set = new Set([ans]); while (set.size < k) set.add(randi(1, Math.max(k + 1, max)));
    const choices = shuffle([...set]).map(v => ({ id:v, html:`<b class="num">${v}</b>`, name:`angka ${numWord(v)}` }));
    if (cat === 'angka') return { cat, text:`Mana angka ${ans}?`, voice:`Mana angka ${numWord(ans)}?`, ok:`Pintar! Itu angka ${numWord(ans)}!`, choices, ans };
    const icon = pick(['⭐', '🐭', '🍓', '🎈', '🐟', '🌸']);
    return { cat, text:'Ada berapa? Ayo hitung!', voice:'Ada berapa? Ayo kita hitung!', ok:`Betul! Ada ${numWord(ans)}!`, show:`<div class="cnt">${icon.repeat(ans)}</div>`, choices, ans, countIt:ans };
  }
  if (cat === 'bentuk') {
    const keys = shuffle(Object.keys(SHAPES)).slice(0, k), ans = pick(keys);
    return { cat, text:`Pilih bentuk ${ans.toUpperCase()}!`, voice:`Pilih bentuk ${ans}!`, ok:`Pintar! Itu ${ans}!`,
      choices:keys.map((s, i) => ({ id:s, html:`<svg viewBox="0 0 100 100" class="shp" fill="${SHAPE_COL[i]}">${SHAPES[s]}</svg>`, name:s })), ans };
  }
  if (cat === 'huruf') {
    const set = shuffle(LETTERS).slice(0, k), [ans, word] = pick(set);
    return { cat, text:`Mana huruf ${ans}?`, voice:`Mana huruf ${ans}? ${ans} untuk ${word}!`, ok:`Pintar! ${ans} untuk ${word}!`,
      choices:set.map(([l]) => ({ id:l, html:`<b class="num">${l}</b>`, name:`huruf ${l}` })), ans };
  }
  if (cat === 'ukuran') {
    const big = Math.random() < .5, sizes = shuffle([1, .72, .48, .6].slice(0, k)), type = pick(['prof', 'roket', 'ninja', 'robo']);
    const ans = big ? Math.max(...sizes) : Math.min(...sizes), w = big ? 'BESAR' : 'KECIL';
    return { cat, text:`Pilih tikus paling ${w}!`, voice:`Pilih tikus yang paling ${w.toLowerCase()}!`, ok:`Pintar! Itu yang paling ${w.toLowerCase()}!`,
      choices:sizes.map(s => ({ id:s, html:`<span class="szb" style="--s:${s}">${img(mouseIcon(type))}</span>`, name:'' })), ans };
  }
  if (cat === 'posisi') {
    const opts = shuffle(['atas', 'bawah', 'samping'].slice(0, Math.min(3, k))), ans = pick(opts.filter(o => o !== 'samping'));
    const hero = pick(HEROES);
    const scene = p => `<span class="pos pos-${p}"><i class="box"></i><span class="who">${img(`img/${hero.id}_idle.png`)}</span></span>`;
    return { cat, text:`Mana yang di ${ans.toUpperCase()} kotak?`, voice:`Mana ${hero.name} yang di ${ans} kotak?`, ok:`Pintar! Itu di ${ans}!`,
      choices:opts.map(p => ({ id:p, html:scene(p), name:'' })), ans };
  }
  if (cat === 'nama') {
    const set = shuffle(HEROES).slice(0, k), ans = pick(set);
    return { cat, text:`Pilih ${ans.name}!`, voice:`Pilih ${ans.name}!`, ok:`Pintar! Itu ${ans.name}!`, hero:ans.id,
      choices:set.map(h => ({ id:h.id, html:img(`img/${h.id}_idle.png`), name:h.name })), ans:ans.id };
  }
  // emosi
  const keys = shuffle(Object.keys(EMO)).slice(0, k), ans = pick(keys);
  return { cat:'emosi', text:`Mana yang ${ans.toUpperCase()}?`, voice:`Mana wajah yang ${ans}?`, ok:`Pintar! Itu wajah ${ans}!`,
    choices:keys.map(e => ({ id:e, html:`<b class="emo">${EMO[e]}</b>`, name:e })), ans };
}

// ---------- tampilkan soal ----------
let busy = false;
export const quizOpen = () => busy;
export function ask(cat, onDone) {
  if (busy || settings.level === 'mati') { onDone && onDone(null); return; }
  const cats = settings.cats.length ? settings.cats : Object.keys(CATS);
  const q = makeQ(cat && cats.includes(cat) ? cat : pick(cats));
  busy = true;
  const box = $('quiz'); box.classList.remove('hidden');
  $('qFace').src = (window.SPR && window.SPR['img/gadis_happy.png']) || '../pahlawan-bertahan/img/gadis_happy.png';
  $('qText').textContent = q.text; $('qShow').innerHTML = q.show || ''; $('qShow').classList.toggle('hidden', !q.show);
  const wrap = $('qChoices'); wrap.innerHTML = '';
  let tries = 0;
  q.choices.forEach((c, i) => {
    const b = document.createElement('button'); b.className = 'qc'; b.innerHTML = c.html; b.style.animationDelay = (i * .08) + 's';
    b.onclick = () => {
      if (!busy) return;
      if (String(c.id) === String(q.ans)) {
        busy = false; streak++; record(q.cat, true, tries);
        b.classList.add('right'); SFX.right(); say(q.ok, true);
        setTimeout(() => { box.classList.add('hidden'); onDone && onDone({ ok:true, q, tries }); }, 1300);
      } else {
        tries++; streak = Math.max(0, streak - 1); record(q.cat, false);
        b.classList.remove('wrong'); void b.offsetWidth; b.classList.add('wrong'); SFX.wrong();
        say(c.name ? `Itu ${c.name}. Coba lagi ya!` : 'Hmm, coba lagi ya!', true);
        if (tries >= 2) [...wrap.children][q.choices.findIndex(x => String(x.id) === String(q.ans))].classList.add('hint');
      }
    };
    wrap.appendChild(b);
  });
  setTimeout(() => say(q.voice, true), 250);
  if (q.countIt) {   // hitung bersama
    const cnt = $('qShow').querySelector('.cnt'), chars = [...cnt.textContent];
    cnt.innerHTML = chars.map((ch, i) => `<span style="animation-delay:${1.4 + i * .7}s">${ch}</span>`).join('');
    chars.forEach((_, i) => setTimeout(() => { if (busy) { say(numWord(i + 1), true); SFX.count(i + 1); } }, 1600 + i * 700));
  }
}
export function closeQuiz() { busy = false; $('quiz').classList.add('hidden'); }

// ---------- laporan belajar ----------
function record(cat, ok, tries = 0) {
  const R = store.get('ketapel-report', {}), d = today();
  R[d] = R[d] || {}; R[d][cat] = R[d][cat] || { ok:0, bad:0 };
  if (ok) R[d][cat].ok++; else R[d][cat].bad++;
  const days = Object.keys(R).sort(); while (days.length > 14) delete R[days.shift()];
  store.set('ketapel-report', R);
}
export function recordStat(key, v = 1) {
  const R = store.get('ketapel-report', {}), d = today(); R[d] = R[d] || {}; R[d]._ = R[d]._ || {}; R[d]._[key] = (R[d]._[key] || 0) + v; store.set('ketapel-report', R);
}
export function reportHTML() {
  const R = store.get('ketapel-report', {}), d = today(), T = R[d] || {}, week = {};
  const days = Object.keys(R).sort().slice(-7);
  for (const day of days) for (const c in R[day]) if (c !== '_') { week[c] = week[c] || { ok:0, bad:0 }; week[c].ok += R[day][c].ok; week[c].bad += R[day][c].bad; }
  const row = c => { const t = T[c] || { ok:0, bad:0 }, w = week[c] || { ok:0, bad:0 };
    return `<tr><td>${CATS[c]}</td><td>${t.ok} ✅ ${t.bad ? t.bad + ' 🔁' : ''}</td><td>${w.ok} ✅ ${w.bad ? w.bad + ' 🔁' : ''}</td></tr>`; };
  const s = T._ || {};
  return `<p>Hari ini: <b>${s.rounds || 0}</b> ronde · <b>${s.mice || 0}</b> tikus · <b>${Math.round((s.secs || 0) / 60)}</b> menit main</p>
    <table class="rep"><tr><th>Belajar</th><th>Hari ini</th><th>7 hari</th></tr>${Object.keys(CATS).map(row).join('')}</table>
    <p class="note">✅ = benar · 🔁 = perlu coba lagi</p>`;
}
