// Utilitas kecil yang dipakai di semua bagian game
export const $ = id => document.getElementById(id);
export const rand = (a, b) => a + Math.random() * (b - a);
export const randi = (a, b) => Math.floor(rand(a, b + 1));
export const pick = arr => arr[Math.floor(Math.random() * arr.length)];
export const shuffle = arr => { const a = arr.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
export const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
export const lerp = (a, b, k) => a + (b - a) * k;
export const damp = (a, b, rate, dt) => lerp(a, b, 1 - Math.exp(-rate * dt));

// Penyimpanan lokal. Kunci 'enci-*' sama dengan game Super Enci (kostum & album ikut terbawa).
export const store = {
  get(k, d) { try { const v = localStorage.getItem(k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
  set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} },
};

// Gambar: di versi satu file, semua gambar ada di window.SPR (data URL)
const ASSET_BASE = '../pahlawan-bertahan/';
export const srcOf = p => (typeof window !== 'undefined' && window.SPR && window.SPR[p]) || ASSET_BASE + p;

export const vibrate = ms => { try { navigator.vibrate && navigator.vibrate(ms); } catch (e) {} };
export const today = () => { const d = new Date(); return `${d.getFullYear()}-${d.getMonth() + 1}-${d.getDate()}`; };
