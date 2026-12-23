// Tempel teks ke frame 3D: node overlay.js <folder>  (raw1..9.png -> frame1..9.png + storyboard.png)
const {chromium} = require('playwright'), fs = require('fs'), path = require('path');
const dir = path.resolve(process.argv[2]), b64 = f => fs.readFileSync(f).toString('base64');
const font = w => `@font-face{font-family:Inter;font-weight:${w};src:url(data:font/ttf;base64,${b64(path.join(__dirname, `fonts/Inter-${w}.ttf`))})}`;
const I = '#14213D', W = '#fff', Y = '#FFD23F', D = '#C4120B';
// [warna teks, baris1, ukuran, warna2, baris2, ukuran2, chip, waktu, judul storyboard]
const F = [
 [I, 'BBM mahal,', 118, D, 'nggak bisa hemat?', 98, '', '0–3 dtk', 'Hook'],
 [Y, 'SALAH!', 190, W, '', 0, 'BBM untuk 30 km sehari', '3–7 dtk', 'Jawaban'],
 [D, '16,7 km/l', 160, I, 'Ayla 1.2 CVT, dalam kota', 60, 'Hasil uji GridOto', '7–12 dtk', 'Dalam kota'],
 [I, 'Di jalan tol,', 104, W, 'makin irit!', 128, 'Hasil uji GridOto', '12–16 dtk', 'Jalan tol'],
 [I, 'Sehari 30 km', 128, W, 'Rumah, sekolah, kantor, pulang', 56, '', '16–22 dtk', 'Rute harian'],
 [I, '30 km ÷ 16,7 km/l', 88, W, '± 1,8 liter', 156, '1,8 liter × Rp10.000 = Rp18.000', '22–29 dtk', 'Hitungan'],
 [W, 'Kalau sebulan?', 118, Y, '30 hari, 900 km', 66, 'Asumsi Rp10.000 dan Rp16.500 per liter', '29–37 dtk', 'Biaya sebulan'],
 [I, 'Masih<br>boros?', 128, W, 'Cek kaki<br>kananmu', 88, 'Cek juga tekanan ban dan beban', '37–43 dtk', 'Punchline'],
 [I, 'Kamu tim mana?', 108, D, 'Tulis A atau B di komentar', 64, '', '43–48 dtk', 'Ajakan komentar']];
const css = `${font(800)}${font(900)}*{box-sizing:border-box;margin:0}body{font-family:Inter;font-weight:900}`;
(async () => {
  const b = await chromium.launch(), p = await b.newPage({viewport: {width: 1080, height: 1920}});
  const done = [];
  for (let i = 0; i < 9; i++) {
    const raw = path.join(dir, `raw${i + 1}.png`); if (!fs.existsSync(raw)) continue;
    const [c1, a, s1, c2, t, s2, chip] = F[i];
    await p.setContent(`<style>${css}body{width:1080px;height:1920px;position:relative;overflow:hidden}img{position:absolute;width:1080px;height:1920px}
    .h{position:absolute;left:76px;top:222px;right:50px;letter-spacing:-.035em;line-height:1.02}.h div+div{margin-top:14px}
    .chip{position:absolute;left:76px;top:1490px;background:#fff;color:${I};font-weight:800;font-size:42px;padding:20px 32px;border-radius:22px;box-shadow:0 10px 0 #14213D26}
    .id{position:absolute;left:76px;top:138px;display:flex;font-size:32px;font-weight:800;background:${I};color:#fff;border-radius:16px;padding:7px 7px 7px 20px;align-items:center;gap:12px}.id b{background:#E3170F;border-radius:11px;padding:6px 14px;font-weight:800}</style>
    <img src="data:image/png;base64,${b64(raw)}"><div class=h><div style="color:${c1};font-size:${s1}px">${a}</div>${t ? `<div style="color:${c2};font-size:${s2}px">${t}</div>` : ''}</div>
    ${chip ? `<div class=chip>${chip}</div>` : ''}<div class=id>Dio<b>Daihatsu</b></div>`);
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({path: path.join(dir, `frame${i + 1}.png`)}); done.push(i);
  }
  await p.setViewportSize({width: 2000, height: 1000});
  await p.setContent(`<style>${css}body{background:#F3F1EC;color:${I};padding:50px;width:2000px}.g{display:grid;grid-template-columns:repeat(5,1fr);gap:36px 28px}img{width:100%;border-radius:18px;display:block}p{font-size:27px;margin-top:14px}span{font-weight:800;opacity:.6;font-size:23px}</style><div class=g>${done.map(i => `<div><img src="data:image/png;base64,${b64(path.join(dir, `frame${i + 1}.png`))}"><p>${i + 1}. ${F[i][8]}</p><span>${F[i][7]}</span></div>`).join('')}</div>`);
  await p.screenshot({path: path.join(dir, 'storyboard.png'), fullPage: true}); await b.close();
})();
