// Teks untuk 5 gaya: node overlay_gaya.js <folder>   (raw1..5.png -> gaya1..5.png + semua_gaya.png)
const {chromium} = require('playwright'), fs = require('fs'), path = require('path');
const dir = path.resolve(process.argv[2]), b64 = f => fs.readFileSync(f).toString('base64');
const font = w => `@font-face{font-family:Inter;font-weight:${w};src:url(data:font/ttf;base64,${b64(path.join(__dirname, `fonts/Inter-${w}.ttf`))})}`;
// [nama, warna1, warna2, tambahan css judul, lapisan di atas gambar]
const F = [
 ['Sinematik', '#fff', '#FFD98A', 'text-shadow:0 4px 30px #3a1c0880', 'linear-gradient(#5a2c1066,transparent 34%,transparent 70%,#2a120866)'],
 ['Tanah liat', '#FFF6E4', '#FFD23F', 'text-shadow:0 7px 0 #2F5F55', ''],
 ['Komik', '#fff', '#FF2A1F', '-webkit-text-stroke:22px #0B0D1A;paint-order:stroke fill;transform:rotate(-3deg);transform-origin:0 50%', 'KOMIK'],
 ['Neon malam', '#fff', '#FF6FCB', 'text-shadow:0 0 14px #FF3DB8,0 0 50px #FF3DB8', 'NEON'],
 ['Miniatur', '#14213D', '#E3170F', '', '']];
const css = `${font(800)}${font(900)}*{box-sizing:border-box;margin:0}body{font-family:Inter;font-weight:900}`;
(async () => {
  const b = await chromium.launch(), p = await b.newPage({viewport: {width: 1080, height: 1920}});
  for (let i = 0; i < 5; i++) {
    const [, c1, c2, x, lap] = F[i], raw = 'data:image/png;base64,' + b64(path.join(dir, `raw${i + 1}.png`));
    const l = lap === 'KOMIK' ? `<div class=f style="background:radial-gradient(circle,#D9480F 30%,transparent 33%) 0 0/20px 20px;opacity:.55;mask-image:linear-gradient(200deg,#000,transparent 34%,transparent 78%,#000)"></div><div class=f style="border:18px solid #0B0D1A"></div>`
      : lap === 'NEON' ? `<img src="${raw}" style="filter:brightness(1.1) contrast(1.9) saturate(1.5) blur(26px);mix-blend-mode:screen;opacity:.3">` : lap ? `<div class=f style="background:${lap}"></div>` : '';
    await p.setContent(`<style>${css}body{width:1080px;height:1920px;position:relative;overflow:hidden}img,.f{position:absolute;left:0;top:0;width:1080px;height:1920px}
    .h{position:absolute;left:76px;top:222px;letter-spacing:-.035em;line-height:1.05;white-space:nowrap;${x}}
    .id{position:absolute;left:76px;top:138px;display:flex;font-size:32px;font-weight:800;background:#14213D;color:#fff;border-radius:16px;padding:7px 7px 7px 20px;align-items:center;gap:12px}.id b{background:#E3170F;border-radius:11px;padding:6px 14px;font-weight:800}</style>
    <img src="${raw}">${l}<div class=h><div style="color:${c1};font-size:104px">Kata orang,</div><div style="color:${c2};font-size:124px">sales itu enak!</div></div><div class=id>Seri Sales<b>Dio Daihatsu</b></div>`);
    await p.evaluate(() => document.fonts.ready); await p.screenshot({path: path.join(dir, `gaya${i + 1}.png`)});
  }
  await p.setViewportSize({width: 2000, height: 600});
  await p.setContent(`<style>${css}body{background:#F3F1EC;color:#14213D;padding:50px;width:2000px}.g{display:grid;grid-template-columns:repeat(5,1fr);gap:28px}img{width:100%;border-radius:18px;display:block}p{font-size:34px;margin-top:14px}span{font-weight:800;opacity:.6;font-size:23px}</style><div class=g>${F.map((f, i) => `<div><img src="data:image/png;base64,${b64(path.join(dir, `gaya${i + 1}.png`))}"><p>${i + 1}. ${f[0]}</p></div>`).join('')}</div>`);
  await p.screenshot({path: path.join(dir, 'semua_gaya.png'), fullPage: true}); await b.close();
})();
