// Teks animasi + transisi 60 fps: node compose_sales.js <folder render> <folder jpg> [langkah] [sinematik]
// <folder render>/s1..s5/0000.png (132 gambar per adegan) -> 600 jpg 1080x1920
const {chromium} = require('playwright'), fs = require('fs'), path = require('path');
const [src, dst, step = 1, gaya = ''] = process.argv.slice(2), b64 = f => fs.readFileSync(f).toString('base64'); fs.mkdirSync(dst, {recursive: true});
const font = w => `@font-face{font-family:Inter;font-weight:${w};src:url(data:font/ttf;base64,${b64(path.join(__dirname, `fonts/Inter-${w}.ttf`))})}`;
const I = '#14213D', W = '#fff', Y = '#FFD23F', D = '#C4120B';
// [warna, baris1, ukuran, warna2, baris2, ukuran2, mulai1, mulai2, warna cincin transisi]
const F = [[I, 'Kata orang,', 104, D, 'sales itu enak!', 124, -.2, .30, W], [Y, 'Aslinya…', 132, W, 'chat masuk 24 jam', 88, .08, .42, Y], [I, 'Belum closing,', 100, W, 'ditagih target!', 116, .08, .32, W], [W, 'Sampai ada', 100, Y, 'yang bilang…', 116, .04, .16, Y], [I, 'Capeknya', 116, D, 'langsung hilang!', 112, .08, .32, W]];
const SIN = gaya === 'sinematik'; if (SIN) F.forEach(f => { f[0] = W; f[3] = f[8] = '#FFD98A'; });
const kata = (t, k) => t.split(' ').map(w => `<span class="k ${k}">${w}</span>`).join(' ');
const html = `<style>${font(800)}${font(900)}*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:Inter;font-weight:900;background:#000}
.s{position:absolute;inset:0;overflow:hidden}.s img{position:absolute;width:1080px;height:1920px}.h{position:absolute;left:76px;top:222px;letter-spacing:-.035em;line-height:1.02;white-space:nowrap${SIN ? ';text-shadow:0 4px 26px #1a0d0399,0 2px 5px #1a0d0366' : ''}}.h div+div{margin-top:10px}.k{display:inline-block;transform-origin:0 100%}
.chip{position:absolute;left:76px;top:1650px;background:#fff;color:${I};font-weight:800;font-size:46px;padding:20px 34px;border-radius:22px;box-shadow:0 10px 0 #14213D26;transform-origin:0 50%}
.id{position:absolute;left:76px;top:138px;display:flex;font-size:32px;font-weight:800;background:${I};color:#fff;border-radius:16px;padding:7px 7px 7px 20px;align-items:center;gap:12px;z-index:9}.id b{background:#E3170F;border-radius:11px;padding:6px 14px;font-weight:800}
.r{position:absolute;inset:0}</style>${F.map((f, i) => `<div class=r id=r${i} style="background:${f[8]}"></div><div class=s id=s${i}><img id=i${i}><div class=h><div style="color:${f[0]};font-size:${f[2]}px">${kata(f[1], 'a')}</div><div style="color:${f[3]};font-size:${f[5]}px">${kata(f[4], 'b')}</div></div>${i == 4 ? '<div class=chip>Tag temanmu yang sales</div>' : ''}</div>`).join('')}<div class=id>Seri Sales<b>Dio Daihatsu</b></div>`;
(async () => {
  const b = await chromium.launch(), p = await b.newPage({viewport: {width: 1080, height: 1920}}); await p.setContent(html); await p.evaluate(() => document.fonts.ready);
  for (let f = 0; f < 600; f += +step) {
    const im = {};
    for (let i = 0; i < 5; i++) { const l = f-120*i; if (l >= 0 && l < 132) im[i] = 'data:image/png;base64,' + b64(path.join(src, `s${i+1}`, String(l).padStart(4, '0') + '.png')); }
    await p.evaluate(async ([f, im, F]) => {
      const cl = x => Math.max(0, Math.min(1, x)), back = x => x <= 0 ? 0 : 1+2.2*(x-1)**3+1.2*(x-1)**2, io = x => x*x*(3-2*x), $ = q => document.querySelector(q);
      for (let i = 0; i < 5; i++) {
        const t = f/60-2*i, s = $('#s'+i), r = $('#r'+i), on = i in im; s.style.display = on ? '' : 'none'; r.style.display = on && i && t < .2 ? '' : 'none'; if (!on) continue;
        const g = $('#i'+i); g.src = im[i]; await g.decode();
        const c = u => `circle(${1250*u}px at 540px 1100px)`;
        s.style.clipPath = i && t < .2 ? c(io(cl(t/.2))**1.1) : 'none'; r.style.clipPath = c(io(cl((t+.045)/.2)));
        const put = (e, a) => { const u = back(cl((t-a)/.26)), v = cl((t-a)/.10); e.style.opacity = v; e.style.transform = `translateY(${(1-u)*46}px) scale(${.7+.3*u})`; };
        s.querySelectorAll('.a').forEach((e, k) => put(e, F[i][6]+k*.07)); s.querySelectorAll('.b').forEach((e, k) => put(e, F[i][7]+k*.08));
        const h = s.querySelector('.chip'); if (h) { put(h, 1.0); if (t > 1.4) h.style.transform = `scale(${1+.045*Math.sin(Math.PI*cl((t-1.5)/.25))})`; }
      }
    }, [f, im, F]);
    await p.screenshot({path: path.join(dst, String(f).padStart(4, '0') + '.jpg'), type: 'jpeg', quality: 95});
  }
  await b.close();
})();
