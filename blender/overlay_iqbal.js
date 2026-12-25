// Lembar karakter Iqbal: node overlay_iqbal.js <folder>   (hasil iqbal.py -> lembar_iqbal.png)
const {chromium} = require('playwright'), fs = require('fs'), path = require('path');
const dir = path.resolve(process.argv[2]), b = f => 'data:image/png;base64,' + fs.readFileSync(path.join(dir, f + '.png')).toString('base64');
const font = w => `@font-face{font-family:Inter;font-weight:${w};src:url(data:font/ttf;base64,${fs.readFileSync(path.join(__dirname, `fonts/Inter-${w}.ttf`)).toString('base64')})}`;
const k = (f, t) => `<figure><img src="${b(f)}"><figcaption>${t}</figcaption></figure>`;
const html = `<style>${font(800)}${font(900)}*{margin:0;box-sizing:border-box}body{width:1600px;background:#fff;font-family:Inter;color:#22262D;padding:60px 50px;font-weight:800}
h1{font-size:84px;font-weight:900;letter-spacing:-.035em;line-height:1;color:#173A85}h2{font-size:28px;color:#5B616C;margin-top:12px}.r{display:grid;gap:18px;margin-top:34px}figure img{width:100%;display:block;border-radius:14px}figcaption{text-align:center;font-size:24px;margin-top:12px}</style>
<h1>Iqbal</h1><h2>Teman sales Dio · Seri Sales Dio Daihatsu</h2><div class=r style="grid-template-columns:repeat(3,1fr)">${k('badan', 'Depan')}${k('samping', 'Samping')}${k('belakang', 'Belakang')}</div>
<div class=r style="grid-template-columns:repeat(4,1fr)">${k('datar', 'Datar serius')}${k('senyum', 'Senyum tipis')}${k('kaget', 'Kaget')}${k('tawa', 'Tertawa')}</div><div class=r>${k('banding', 'Dio dan Iqbal')}</div>`;
(async () => { const br = await chromium.launch(), p = await br.newPage({viewport: {width: 1600, height: 2000}}); await p.setContent(html); await p.evaluate(() => document.fonts.ready); await p.screenshot({path: path.join(dir, 'lembar_iqbal.png'), fullPage: true}); await br.close(); })();
