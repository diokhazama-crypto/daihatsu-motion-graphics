// Menyusun character sheet: node overlay_pocong.js <folder>   (raw_*.png -> lembar_pocong.png)
// python lembar_pocong.py <folder> semua 1 48 dulu
const {chromium} = require('playwright'), fs = require('fs'), path = require('path');
const dir = path.resolve(process.argv[2]), b = f => 'data:image/png;base64,' + fs.readFileSync(path.join(dir, `raw_${f}.png`)).toString('base64');
const font = w => `@font-face{font-family:Inter;font-weight:${w};src:url(data:font/ttf;base64,${fs.readFileSync(path.join(__dirname, `fonts/Inter-${w}.ttf`)).toString('base64')})}`;
const k = (f, t) => `<figure><div><img src="${b(f)}"></div><figcaption>${t}</figcaption></figure>`;
const w = (c, t, u) => `<li><i style="background:${c}"></i><b>${t}</b><span>${u}</span></li>`;
const html = `<style>${font(800)}${font(900)}*{margin:0;box-sizing:border-box}body{width:1600px;background:#fff;font-family:Inter;color:#14285A;padding:64px 50px 60px;font-weight:800}
h1{font-size:84px;font-weight:900;letter-spacing:-.035em;line-height:1}h2{font-size:28px;color:#4A5B86;margin-top:12px}
.b{width:1500px;-webkit-mask-image:linear-gradient(90deg,transparent,#000 14%,#000 86%,transparent),linear-gradient(#000 88%,transparent);-webkit-mask-composite:source-in;display:block;margin-top:26px}.n{display:grid;grid-template-columns:repeat(4,1fr);width:1072px;margin:6px auto 0;text-align:center;font-size:24px}
.r{display:grid;gap:18px;margin-top:40px}.r5{grid-template-columns:repeat(5,1fr)}.r2{grid-template-columns:1fr 1fr}figure div{background:#EEF0F4;border-radius:14px;overflow:hidden}figure img{width:100%;display:block}figcaption{text-align:center;font-size:23px;margin-top:12px}
ul{display:flex;gap:44px;list-style:none;padding:0;margin-top:44px;justify-content:center}li{text-align:center;font-size:22px}li i{display:block;width:92px;height:92px;border-radius:50%;margin:0 auto 12px;border:2px solid #D5DAE5}li span{display:block;color:#4A5B86;font-size:20px}</style>
<h1>Pocong</h1><h2>Seri Sales Dio Daihatsu</h2><img class=b src="${b('badan')}"><div class=n style="width:1330px"><p>Depan<p>Serong<p>Samping<p>Belakang</div>
<div class="r r5">${k('netral', 'Netral melotot')}${k('baca', 'Membaca brosur')}${k('bisik', 'Berbisik malu-malu')}${k('bahagia', 'Bahagia')}${k('kaget', 'Kaget')}</div>
<div class="r r5" style="grid-template-columns:repeat(4,1fr)">${k('duduk', 'Duduk')}${k('naik', 'Lompat, saat naik')}${k('mendarat', 'Lompat, saat mendarat')}${k('tangan', 'Tangan keluar dari celah kain')}</div>
<div class=r style="width:860px;margin:40px auto 0">${k('tinggi', 'Tinggi dibanding Dio')}</div>`;
(async () => { const br = await chromium.launch(), p = await br.newPage({viewport: {width: 1600, height: 2000}}); await p.setContent(html); await p.evaluate(() => document.fonts.ready); await p.screenshot({path: path.join(dir, 'lembar_pocong.png'), fullPage: true}); await br.close(); })();
