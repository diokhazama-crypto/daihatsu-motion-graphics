// Lembar gabungan: node overlay_granmax.js <folder> [hitam|putih]   -> lembar_granmax.png
const {chromium} = require('playwright'), fs = require('fs'), path = require('path');
const dir = path.resolve(process.argv[2]), b = f => 'data:image/png;base64,' + fs.readFileSync(path.join(dir, `${f}.png`)).toString('base64');
const warna = process.argv[3] || 'hitam', akhir = warna === 'hitam' ? '' : '_' + warna;
const font = w => `@font-face{font-family:Inter;font-weight:${w};src:url(data:font/ttf;base64,${fs.readFileSync(path.join(__dirname, `fonts/Inter-${w}.ttf`)).toString('base64')})}`;
const k = (f, t, c = '') => `<figure class="${c}"><div><img src="${b(f)}"></div><figcaption>${t}</figcaption></figure>`;
const html = `<style>${font(800)}${font(900)}*{margin:0;box-sizing:border-box}body{width:1600px;background:#fff;font-family:Inter;color:#14285A;padding:60px 50px;font-weight:800}
h1{font-size:80px;font-weight:900;letter-spacing:-.035em;line-height:1}h2{font-size:27px;color:#4A5B86;margin:12px 0 34px}
.g{display:grid;grid-template-columns:repeat(6,1fr);gap:26px 18px}figure div{border-radius:16px;overflow:hidden;background:#C4DDEB}img{width:100%;display:block}figcaption{text-align:center;font-size:24px;margin-top:10px}
.a{grid-column:span 6}.b{grid-column:span 3}.c{grid-column:span 2}</style>
<h1>Gran Max Pick Up ${warna}</h1><h2>Seri Sales Dio Daihatsu, versi kartun 3D</h2><div class=g>
${k('depan_serong', 'Depan serong', 'a')}${k('samping', 'Samping', 'a')}${k('belakang_serong', 'Belakang serong', 'a')}${k('depan', 'Depan', 'b')}${k('belakang', 'Belakang', 'b')}
${k('detail_lampu', 'Lampu depan menyala', 'b')}${k('detail_kabin', 'Kabin', 'b')}${k('detail_bak', 'Pintu bak belakang dibuka', 'b')}${k('tiga_pintu', 'Tiga pintu bak dibuka', 'b')}</div>`;
(async () => { const br = await chromium.launch(), p = await br.newPage({viewport: {width: 1600, height: 2000}}); await p.setContent(html); await p.evaluate(() => document.fonts.ready); await p.screenshot({path: path.join(dir, `lembar_granmax${akhir}.png`), fullPage: true}); await br.close(); })();
