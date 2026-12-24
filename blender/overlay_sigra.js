// Menyusun lembar gabungan: node overlay_sigra.js <folder>  -> lembar_sigra.png
const {chromium} = require('playwright'), fs = require('fs'), path = require('path');
const dir = path.resolve(process.argv[2]), b = f => 'data:image/png;base64,' + fs.readFileSync(path.join(dir, `${f}.png`)).toString('base64');
const font = w => `@font-face{font-family:Inter;font-weight:${w};src:url(data:font/ttf;base64,${fs.readFileSync(path.join(__dirname, `fonts/Inter-${w}.ttf`)).toString('base64')})}`;
const k = (f, t) => `<figure><img src="${b(f)}"><figcaption>${t}</figcaption></figure>`;
const html = `<style>${font(800)}${font(900)}*{margin:0;box-sizing:border-box}body{width:1600px;background:#fff;font-family:Inter;color:#14213D;padding:56px 50px;font-weight:800}
h1{font-size:84px;font-weight:900;letter-spacing:-.035em;line-height:1}h2{font-size:28px;color:#4A5B86;margin:12px 0 34px}
.g{display:grid;gap:20px;margin-top:20px}.a{grid-template-columns:1fr 1fr}.c{grid-template-columns:repeat(4,1fr)}figure img{width:100%;display:block;border-radius:16px}.c img{aspect-ratio:4/3;object-fit:cover}figcaption{font-size:24px;margin:10px 0 6px;text-align:center}</style>
<h1>Sigra putih, versi kartun 3D</h1><h2>Seri Sales Dio Daihatsu, model penyegaran 2026 tipe 1.2 R</h2>
<div class="g a">${k('depan_serong', 'Depan serong')}${k('belakang_serong', 'Belakang serong')}</div>
<div class="g" style="grid-template-columns:1.7778fr 1.2fr">${k('samping', 'Samping')}${k('depan', 'Depan')}</div>
<div class="g c">${k('lampu', 'Lampu dan grille')}${k('lampu_belakang', 'Lampu belakang')}${k('velg', 'Velg 14 inci')}${k('kabin', 'Kabin')}</div>`;
(async () => { const br = await chromium.launch(), p = await br.newPage({viewport: {width: 1600, height: 400}}); await p.setContent(html); await p.evaluate(() => document.fonts.ready); await p.screenshot({path: path.join(dir, 'lembar_sigra.png'), fullPage: true}); await br.close(); })();
