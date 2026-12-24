// Teks di atas frame 3D: node overlay_sales.js <folder> [sinematik]   (raw1..5.png -> frame1..5.png + storyboard.png)
const {chromium} = require('playwright'), fs = require('fs'), path = require('path');
const dir = path.resolve(process.argv[2]), b64 = f => fs.readFileSync(f).toString('base64');
const font = w => `@font-face{font-family:Inter;font-weight:${w};src:url(data:font/ttf;base64,${b64(path.join(__dirname, `fonts/Inter-${w}.ttf`))})}`;
const I = '#14213D', W = '#fff', Y = '#FFD23F', D = '#C4120B';
// [warna, baris1, ukuran, warna2, baris2, ukuran2, chip, waktu, judul]
const F = [
 [I, 'Kata orang,', 104, D, 'sales itu enak!', 124, '', '0–2 dtk', 'Hook'],
 [Y, 'Aslinya…', 132, W, 'chat masuk 24 jam', 88, '', '2–4 dtk', 'Diserbu chat'],
 [I, 'Belum closing,', 100, W, 'ditagih target!', 116, '', '4–6 dtk', 'Ditagih SPV'],
 [W, 'Sampai ada', 100, Y, 'yang bilang…', 116, '', '6–8 dtk', 'Closing'],
 [I, 'Capeknya', 116, D, 'langsung hilang!', 112, 'Tag temanmu yang sales', '8–10 dtk', 'Serah terima']];
const SIN = process.argv[3] === 'sinematik'; if (SIN) F.forEach(f => { f[0] = W; f[3] = '#FFD98A'; });
const css = `${font(800)}${font(900)}*{box-sizing:border-box;margin:0}body{font-family:Inter;font-weight:900}`;
(async () => {
  const b = await chromium.launch(), p = await b.newPage({viewport: {width: 1080, height: 1920}});
  for (let i = 0; i < 5; i++) {
    const [c1, a, s1, c2, t, s2, chip] = F[i];
    await p.setContent(`<style>${css}body{width:1080px;height:1920px;position:relative;overflow:hidden}img{position:absolute;width:1080px;height:1920px}
    .h{position:absolute;left:76px;top:222px;right:40px;letter-spacing:-.035em;line-height:1.02;white-space:nowrap${SIN ? ';text-shadow:0 4px 26px #1a0d0399,0 2px 5px #1a0d0366' : ''}}.h div+div{margin-top:10px}
    .chip{position:absolute;left:76px;top:1650px;background:#fff;color:${I};font-weight:800;font-size:46px;padding:20px 34px;border-radius:22px;box-shadow:0 10px 0 #14213D26}
    .id{position:absolute;left:76px;top:138px;display:flex;font-size:32px;font-weight:800;background:${I};color:#fff;border-radius:16px;padding:7px 7px 7px 20px;align-items:center;gap:12px}.id b{background:#E3170F;border-radius:11px;padding:6px 14px;font-weight:800}</style>
    <img src="data:image/png;base64,${b64(path.join(dir, `raw${i + 1}.png`))}"><div class=h><div style="color:${c1};font-size:${s1}px">${a}</div><div style="color:${c2};font-size:${s2}px">${t}</div></div>
    ${chip ? `<div class=chip>${chip}</div>` : ''}<div class=id>Seri Sales<b>Dio Daihatsu</b></div>`);
    await p.evaluate(() => document.fonts.ready); await p.screenshot({path: path.join(dir, `frame${i + 1}.png`)});
  }
  await p.setViewportSize({width: 2000, height: 600});
  await p.setContent(`<style>${css}body{background:#F3F1EC;color:${I};padding:50px;width:2000px}.g{display:grid;grid-template-columns:repeat(5,1fr);gap:28px}img{width:100%;border-radius:18px;display:block}p{font-size:27px;margin-top:14px}span{font-weight:800;opacity:.6;font-size:23px}</style><div class=g>${F.map((f, i) => `<div><img src="data:image/png;base64,${b64(path.join(dir, `frame${i + 1}.png`))}"><p>${i + 1}. ${f[8]}</p><span>${f[7]}</span></div>`).join('')}</div>`);
  await p.screenshot({path: path.join(dir, 'storyboard.png'), fullPage: true}); await b.close();
})();
