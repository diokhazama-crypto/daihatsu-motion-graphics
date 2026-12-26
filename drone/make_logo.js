// logo resmi (SVG) -> PNG putih transparan untuk papan nama
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1588,height:320}});
let s=fs.readFileSync(__dirname+'/daihatsu-logo.svg','utf8').replace(/<\?xml.*?\?>/,'').replace(/<!--.*?-->/gs,'')
 .replace('.st0{fill:#E92327;}','.st0{fill:#fff;}').replace('.st1{fill:#FFFFFF;}','.st1{fill:#E1193B;}').replace('.st2{fill:#3975BB;}','.st2{display:none;}');
await p.setContent('<style>body{margin:0;background:transparent}svg{width:1588px;height:540px;display:block}</style>'+s);
await p.screenshot({path:__dirname+'/tex/logo.png',omitBackground:true});await b.close()})()
