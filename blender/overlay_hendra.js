// Lembar karakter Pak Hendra: node overlay_hendra.js <folder>   (hasil hendra.py -> lembar_hendra.png)
const {chromium} = require('playwright'), fs = require('fs'), path = require('path');
const dir = path.resolve(process.argv[2]), b = f => 'data:image/png;base64,' + fs.readFileSync(path.join(dir, f + '.png')).toString('base64');
const font = w => `@font-face{font-family:Inter;font-weight:${w};src:url(data:font/ttf;base64,${fs.readFileSync(path.join(__dirname, `fonts/Inter-${w}.ttf`)).toString('base64')})}`;
const k = (f, t) => `<figure><img src="${b(f)}"><figcaption>${t}</figcaption></figure>`;
const html = `<style>${font(800)}${font(900)}*{margin:0;box-sizing:border-box}body{width:1600px;background:#fff;font-family:Inter;color:#22262D;padding:60px 50px;font-weight:800}
h1{font-size:84px;font-weight:900;letter-spacing:-.035em;line-height:1;color:#C8102E}h2{font-size:28px;color:#5B616C;margin-top:12px}.r{display:grid;gap:18px;margin-top:34px}figure img{width:100%;display:block;border-radius:14px}figcaption{text-align:center;font-size:24px;margin-top:12px}</style>
<h1>Pak Hendra, SPV galak</h1><h2>Seri Sales Dio Daihatsu</h2><div class=r style="grid-template-columns:repeat(3,1fr)">${k('badan', 'Depan')}${k('samping', 'Samping')}${k('belakang', 'Belakang')}</div>
<div class=r style="grid-template-columns:repeat(4,1fr)">${k('santai', 'Santai')}${k('wajah', 'Biasa saja')}${k('geram', 'Geram')}${k('bentak', 'Membentak')}</div><div class=r>${k('tinggi', 'Dibanding Dio')}</div>`;
(async () => { const br = await chromium.launch(), p = await br.newPage({viewport: {width: 1600, height: 2000}}); await p.setContent(html); await p.evaluate(() => document.fonts.ready); await p.screenshot({path: path.join(dir, 'lembar_hendra.png'), fullPage: true}); await br.close(); })();
