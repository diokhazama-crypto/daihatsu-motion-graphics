// Data karakter, musuh, teman, kostum + pemuat gambar
import * as THREE from 'three';
import { srcOf } from './util.js';

// Tim yang bisa dilempar. skill = jurus saat diketuk di udara
export const HEROES = [
  { id:'gadis',  name:'Super Enci',    r:40, density:.004,  col:'#ec4899', skill:'heart',   icon:'💗', skillName:'Sinar Hati!',    letter:'E' },
  { id:'ungu',   name:'Kucing Ungu',   r:35, density:.0035, col:'#a855f7', skill:'dive',    icon:'💜', skillName:'Hover Menukik!', letter:'U' },
  { id:'putih',  name:'Kucing Putih',  r:35, density:.003,  col:'#14b8a6', skill:'tornado', icon:'🌪️', skillName:'Angin Puyuh!',   letter:'P' },
  { id:'oranye', name:'Kucing Oranye', r:37, density:.0045, col:'#f97316', skill:'heavy',   icon:'👊', skillName:'Pukulan Super!', letter:'O' },
  { id:'pink',   name:'Kucing Pink',   r:35, density:.0035, col:'#db2777', skill:'split',   icon:'🧶', skillName:'Laso Benang!',   letter:'K' },
];
// Teman bonus dari game Super Enci (didapat dari peti harta)
export const FRIENDS = [
  { id:'kura',    item:19, name:'Kura-kura',     r:34, density:.006, col:'#16a34a', skill:'bounce',  icon:'🐢', skillName:'Cangkang Memantul!' },
  { id:'hamster', item:3,  name:'Hamster Petir', r:30, density:.004, col:'#f97316', skill:'confetti',icon:'🎉', skillName:'Bom Confetti!' },
  { id:'laut',    item:11, name:'Bintang Laut',  r:30, density:.0035,col:'#facc15', skill:'stars',   icon:'⭐', skillName:'Hujan Bintang!' },
];
export const HERO_POSES = ['idle','happy','jump','dizzy','win'];

// Musuh (tikus) — hp dalam satuan "kekuatan pukulan"
export const MICE = {
  prof:    { name:'Profesor Tikus', hp:14, r:33, h:100 },
  roket:   { name:'Kapten Roket',   hp:12, r:33, h:102 },
  ninja:   { name:'Ninja Bayang',   hp:11, r:32, h:98 },
  robo:    { name:'Robo Tikus',     hp:34, r:36, h:106 },
  listrik: { name:'Bos Listrik',    hp:40, r:38, h:120 },
  gugu:    { name:'Bos Gugu Gaga Raksasa', hp:220, r:88, h:250, boss:true },
};
export function mouseFrames(type) {
  if (type === 'prof') return { idle:[1,2,3,4].map(i => `img/musuh/idle${i}.png`), hit:['img/musuh/kalah1.png'], taunt:['img/musuh2/prof_serang.png'], kalah:['img/musuh/kalah6.png'] };
  if (type === 'gugu') return { idle:[1,2,3,4].map(i => `img/gugu/idle${i}.png`), hit:['img/gugu/hit1.png','img/gugu/hit2.png'], taunt:[1,2,3,4,5,6].map(i => `img/gugu/serang${i}.png`), kalah:['img/gugu/kalah1.png'] };
  return { idle:[`img/musuh2/${type}_idle.png`], hit:[`img/musuh2/${type}_kalah.png`], taunt:[`img/musuh2/${type}_serang.png`], kalah:[`img/musuh2/${type}_kalah.png`] };
}
export const mouseIcon = type => type === 'prof' ? 'img/musuh/idle1.png' : type === 'gugu' ? 'img/gugu/idle1.png' : `img/musuh2/${type}_idle.png`;

// Kostum (sama dengan game Super Enci, disimpan di 'enci-costume')
export const COSTUMES = [
  ...[['mahkota','👑','Mahkota'],['pita','🎀','Pita'],['sakura','🌸','Bunga Sakura'],['matahari','🌻','Bunga Matahari'],['bintang','⭐','Bintang'],
      ['topi','🧢','Topi'],['kupu','🦋','Kupu-kupu'],['stroberi','🍓','Stroberi'],['tinggi','🎩','Topi Tinggi'],['pantai','👒','Topi Pantai'],
      ['wisuda','🎓','Topi Wisuda'],['semanggi','🍀','Semanggi'],['permata','💎','Permata'],['pelangi','🌈','Pelangi'],['donat','🍩','Donat'],
      ['ayam','🐣','Anak Ayam'],['unicorn','🦄','Unicorn'],['permen','🍭','Permen'],['bulan','🌙','Bulan'],['kepingan','❄️','Kepingan Salju']]
      .map(([id, e, name]) => ({ id, e, name, kind:'hat' })),
  ...[['kilau','✨','Kilau'],['hati','💗','Hati'],['hujan','🌟','Hujan Bintang'],['gelembung','🔵','Gelembung'],['cincin','🌈','Cincin Pelangi'],
      ['salju','☃️','Salju'],['bunga','🌼','Bunga']].map(([id, e, name]) => ({ id, e, name, kind:'aura' })),
];
export const COSTUME = Object.fromEntries(COSTUMES.map(c => [c.id, c]));
export const START_COSTUMES = ['mahkota', 'pita', 'sakura', 'matahari', 'bintang', 'topi', 'kupu', 'stroberi', 'kilau', 'hati'];
// Jejak terbang (didapat dari peti harta)
export const TRAILS = [
  { id:'warna',     name:'Warna Tim',  e:'🎨' },
  { id:'pelangi',   name:'Pelangi',    e:'🌈' },
  { id:'bintang',   name:'Bintang',    e:'⭐' },
  { id:'hati',      name:'Hati',       e:'💗' },
  { id:'gelembung', name:'Gelembung',  e:'🫧' },
];

// ---------- pemuat tekstur ----------
const loader = new THREE.TextureLoader();
const TEX = {};
let total = 0, done = 0, onProg = () => {};
export function getTex(path) {
  if (TEX[path]) return TEX[path];
  total++;
  const t = loader.load(srcOf(path), () => { done++; onProg(done / total); }, undefined, () => { done++; onProg(done / total); });
  t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
  TEX[path] = t; return t;
}
export const texAspect = t => (t.image && t.image.width) ? t.image.width / t.image.height : 1;
export function preloadAll(progress) {
  onProg = progress;
  for (const h of HEROES) for (const p of HERO_POSES) getTex(`img/${h.id}_${p}.png`);
  for (const f of FRIENDS) getTex(`img/item/item${f.item}.png`);
  for (const k of Object.keys(MICE)) { const F = mouseFrames(k); for (const a in F) F[a].forEach(getTex); }
  return new Promise(res => { const chk = () => (done >= total ? res() : setTimeout(chk, 50)); chk(); });
}

// tekstur dari emoji (untuk topi kostum & ikon)
const EMO = {};
export function emojiTex(e, size = 128) {
  if (EMO[e]) return EMO[e];
  const c = document.createElement('canvas'); c.width = c.height = size;
  const g = c.getContext('2d'); g.font = `${size * .8}px sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(e, size / 2, size * .55);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; EMO[e] = t; return t;
}
