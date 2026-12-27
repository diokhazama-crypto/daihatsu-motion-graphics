// node render.js <folder> <adegan:t|teks|warna;...> | video: node render.js <folder> v <adegan> <mulai> <jumlah> <teks>
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');const [,,d,a,...r]=process.argv;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});const f=fs.readFileSync(path.join(__dirname,'..',process.env.FONT)).toString('base64');
await p.setContent(`<style>@font-face{font-family:I;src:url(data:font/ttf;base64,${f})}body{margin:0;overflow:hidden}svg{display:block}</style><body><span style="font-family:I">.</span></body>`);await p.addScriptTag({path:path.join(__dirname,'gambar.js')});await p.evaluate(()=>document.fonts.ready);p.on('pageerror',e=>console.log('galat',e.message));
if(a=='v'){const[n,m,j,t]=r;for(let i=+m;i<+m+ +j;i++){await p.evaluate(([n,t,s])=>lukis(n,t,s),[n,i/30,(t||'').replace('/','\n')]);await p.screenshot({path:`${d}/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:95})}}
else for(const s of a.split(';')){const[k,te,w]=s.split('|'),[n,t]=k.split(':');await p.evaluate(([n,t,s,w])=>lukis(n,+t,s,w),[n,t,(te||'').replace('/','\n'),w]);await p.screenshot({path:`${d}/${n}.png`})}
await b.close()})()
