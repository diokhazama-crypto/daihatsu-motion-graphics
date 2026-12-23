// Gabung render 3D + teks bergerak: node compose.js <folder_render> <folder_out> [mulai] [akhir] [langkah]
const {chromium} = require('playwright'), fs = require('fs'), path = require('path');
const src = path.resolve(process.argv[2]), out = path.resolve(process.argv[3]), A = +(process.argv[4] || 0), Z = +(process.argv[5] || 900), ST = +(process.argv[6] || 1);
const font = w => `@font-face{font-family:Inter;font-weight:${w};src:url(data:font/ttf;base64,${fs.readFileSync(path.join(__dirname, `fonts/Inter-${w}.ttf`)).toString('base64')})}`;
const DUR = [90, 105, 105, 90, 105, 105, 120, 90, 90], I = '#14213D', W = '#fff', Y = '#FFD23F', D = '#C4120B';
// tiap baris: [detik muncul, warna, ukuran, teks]; {a>b@t1-t2,desimal} = angka berjalan; chip = kotak putih bawah
const S = [
 {l: [[-1, I, 118, 'BBM mahal,'], [.4, D, 98, 'nggak bisa hemat?']]},
 {l: [[.08, Y, 190, 'SALAH!']], chip: [1.9, 'BBM untuk 30 km sehari']},
 {l: [[.1, D, 160, '{0>16.7@.2-1.4,1} km/l'], [.35, I, 60, 'Ayla 1.2 CVT, dalam kota']], chip: [1.4, 'Hasil uji GridOto']},
 {l: [[.1, I, 104, 'Di jalan tol,'], [.35, W, 128, 'makin irit!']], chip: [1.9, 'Hasil uji GridOto']},
 {l: [[.1, I, 128, 'Sehari {0>30@.45-3,0} km'], [.35, W, 56, 'Rumah, sekolah, kantor, pulang']]},
 {l: [[.1, I, 88, '30 km ÷ 16,7 km/l'], [2.05, W, 156, '± 1,8 liter']], chip: [2.6, '1,8 liter × Rp10.000 = Rp18.000']},
 {l: [[.08, W, 118, 'Kalau sebulan?'], [.3, Y, 66, '30 hari, 900 km']], chip: [.6, 'Asumsi Rp10.000 dan Rp16.500 per liter']},
 {l: [[.08, I, 128, 'Masih<br>boros?'], [1.75, W, 88, 'Cek kaki<br>kananmu']], chip: [2.15, 'Cek juga tekanan ban dan beban']},
 {l: [[.08, I, 108, 'Kamu tim mana?'], [.8, D, 64, 'Tulis A atau B di komentar']]}];
const page = `<style>${font(800)}${font(900)}*{box-sizing:border-box;margin:0}body{font-family:Inter;font-weight:900;width:1080px;height:1920px;overflow:hidden;position:relative;background:#000}
.s{position:absolute;inset:0;overflow:hidden}.s img{position:absolute;inset:0;width:1080px;height:1920px}.h{position:absolute;left:76px;top:222px;right:40px;letter-spacing:-.035em;line-height:1.02;font-variant-numeric:tabular-nums}.h>div+div{margin-top:14px}
.h>div{transform-origin:0 60%;white-space:nowrap}.chip{position:absolute;left:76px;top:1490px;background:#fff;color:${I};font-weight:800;font-size:42px;padding:20px 32px;border-radius:22px;box-shadow:0 10px 0 #14213D26;transform-origin:0 50%}
.id{position:absolute;left:76px;top:138px;display:flex;font-size:32px;font-weight:800;background:${I};color:#fff;border-radius:16px;padding:7px 7px 7px 20px;align-items:center;gap:12px}.id b{background:#E3170F;border-radius:11px;padding:6px 14px;font-weight:800}</style>
<div class=s id=a></div><div class=s id=b></div><div class=id>Dio<b>Daihatsu</b></div>`;
(async () => {
  fs.mkdirSync(out, {recursive: true}); const b = await chromium.launch(), p = await b.newPage({viewport: {width: 1080, height: 1920}});
  const tmp = path.join(out, `_page${A}.html`); fs.writeFileSync(tmp, '<!doctype html><meta charset=utf-8>' + page); await p.goto('file://' + tmp);
  await p.evaluate(async () => { await document.fonts.load('900 50px Inter'); await document.fonts.load('800 50px Inter'); });
  const start = DUR.map((_, i) => DUR.slice(0, i).reduce((x, y) => x + y, 0));
  const layer = (i, f) => ({img: `file://${src}/s${i + 1}/${String(f).padStart(4, '0')}.png`, t: f / 30, s: S[i]});
  for (let f = A; f < Z; f += ST) {
    let i = start.findLastIndex(s => s <= f); const k = f - start[i], tr = 9, now = layer(i, k), old = i && k < tr ? layer(i - 1, DUR[i - 1] - 1) : null;
    await p.evaluate(async ([now, old, u]) => {
      const cl = x => Math.max(0, Math.min(1, x)), back = x => x <= 0 ? 0 : x >= 1 ? 1 : 1 + 2.4 * (x - 1) ** 3 + 1.4 * (x - 1) ** 2;
      const num = (s, t) => s.replace(/\{(.+?)>(.+?)@(.+?)-(.+?),(\d)\}/, (_, a, b, t0, t1, d) => { let v = cl((t - t0) / (t1 - t0)); v = v * v * (3 - 2 * v); return (+a + (b - a) * v).toFixed(+d).replace('.', ','); });
      const draw = async (el, L) => {
        if (!L) { el.innerHTML = ''; return; }
        const st = (a, y) => { const v = cl((L.t - a) / .3); return `opacity:${cl((L.t - a) / .1)};transform:translateY(${(1 - back(v)) * y}px) scale(${.8 + .2 * back(v)})`; };
        const im = new Image(); im.src = L.img; await im.decode();
        el.innerHTML = `<div class=h>${L.s.l.map(([a, c, s, x]) => `<div style="color:${c};font-size:${s}px;${st(a, 50)}">${num(x, L.t)}</div>`).join('')}</div>` + (L.s.chip ? `<div class=chip style="${st(L.s.chip[0], 40)}">${L.s.chip[1]}</div>` : '');
        el.prepend(im);
      };
      const A = document.getElementById('a'), B = document.getElementById('b'); await draw(A, old); await draw(B, now);
      const e = u < 1 ? 1 - (1 - u) ** 3 : 1; B.style.transform = `translateY(${(1 - e) * 1920}px)`; A.style.transform = `translateY(${-e * 500}px)`;
    }, [now, old, old ? (k + 1) / (tr + 1) : 1]);
    await p.screenshot({path: path.join(out, String(f).padStart(4, '0') + '.jpg'), type: 'jpeg', quality: 96});
  }
  await b.close(); fs.unlinkSync(tmp);
})();
