// Lembar karakter Aron: node overlay_aron.js <folder>   (hasil aron.py -> lembar_aron.png)
const {chromium} = require('playwright'), fs = require('fs'), path = require('path');
const dir = path.resolve(process.argv[2]), b = f => 'data:image/png;base64,' + fs.readFileSync(path.join(dir, f + '.png')).toString('base64');
const font = w => `@font-face{font-family:Inter;font-weight:${w};src:url(data:font/ttf;base64,${fs.readFileSync(path.join(__dirname, `fonts/Inter-${w}.ttf`)).toString('base64')})}`;
const k = (f, t) => `<figure><img src="${b(f)}"><figcaption>${t}</figcaption></figure>`;
const html = `<style>${font(800)}${font(900)}*{margin:0;box-sizing:border-box}body{width:1600px;background:#fff;font-family:Inter;color:#22262D;padding:60px 50px;font-weight:800}
h1{font-size:84px;font-weight:900;letter-spacing:-.035em;line-height:1;color:#173A85}h2{font-size:28px;color:#5B616C;margin-top:12px}.r{display:grid;gap:18px;margin-top:34px}figure img{width:100%;display:block;border-radius:14px}figcaption{text-align:center;font-size:24px;margin-top:12px}</style>
<h1>Aron, teman sales Dio</h1><h2>Kidal, hobi bola, selalu ceria</h2><div class=r style="grid-template-columns:repeat(3,1fr)">${k('badan', 'Depan')}${k('samping', 'Samping')}${k('belakang', 'Belakang')}</div>
<div class=r style="grid-template-columns:repeat(4,1fr)">${k('senyum', 'Senyum lebar')}${k('kaget', 'Kaget')}${k('gol', 'Teriak gol')}${k('kecewa', 'Kecewa')}</div><div class=r style="grid-template-columns:repeat(2,1fr)">${k('tinggi', 'Sedikit lebih tinggi dari Dio')}${k('tendang', 'Tendang pakai kaki kiri')}</div>`;
(async () => { const br = await chromium.launch(), p = await br.newPage({viewport: {width: 1600, height: 2000}}); await p.setContent(html); await p.evaluate(() => document.fonts.ready); await p.screenshot({path: path.join(dir, 'lembar_aron.png'), fullPage: true}); await br.close(); })();
