// Stickman HD "Cerita Sales di Jalan": semua gambar vektor, fungsi dari waktu t (detik). Kanvas 1080x1920.
const {sin,cos,PI,abs,max,min}=Math, INK='#12151C';
const garis=(p,w,c=INK,x='')=>`<path d="${p}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
const isi=(p,f,w=9,c=INK,x='')=>`<path d="${p}" fill="${f}" stroke="${c}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round" ${x}/>`;
const el=(x,y,a,b,f,x_='')=>`<ellipse cx="${x}" cy="${y}" rx="${a}" ry="${b}" fill="${f}" ${x_}/>`;
const G=(x,y,s,r,i)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})">${i}</g>`;
const kedip=t=>((t+.4)%3.3)<.13?.08:1;
const DEFS=`<defs>
<radialGradient id="kepala" cx=".38" cy=".32" r=".8"><stop offset="0" stop-color="#fff"/><stop offset=".62" stop-color="#F3F5FA"/><stop offset="1" stop-color="#B9C3D8"/></radialGradient>
<linearGradient id="baju" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3E78DE"/><stop offset=".55" stop-color="#2456B4"/><stop offset="1" stop-color="#143473"/></linearGradient>
<linearGradient id="rambut" x1="0" y1="0" x2=".6" y2="1"><stop offset="0" stop-color="#3B414F"/><stop offset=".5" stop-color="#171A22"/><stop offset="1" stop-color="#0B0D12"/></linearGradient>
<linearGradient id="kafan" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".5" stop-color="#E9EDF5"/><stop offset="1" stop-color="#9FABC4"/></linearGradient>
<radialGradient id="muka" cx=".45" cy=".35" r=".75"><stop offset="0" stop-color="#C9D4E6"/><stop offset="1" stop-color="#7988A8"/></radialGradient>
<linearGradient id="langit" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070B22"/><stop offset=".45" stop-color="#17265C"/><stop offset=".8" stop-color="#3C5590"/><stop offset="1" stop-color="#6D86B4"/></linearGradient>
<linearGradient id="kursi" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3B414E"/><stop offset="1" stop-color="#14171E"/></linearGradient>
<linearGradient id="plafon" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1B1A20"/><stop offset="1" stop-color="#4A4650"/></linearGradient>
<linearGradient id="merah" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F0524A"/><stop offset=".35" stop-color="#C92B27"/><stop offset="1" stop-color="#7E1214"/></linearGradient>
<linearGradient id="dasbor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#474D5A"/><stop offset=".3" stop-color="#262A33"/><stop offset="1" stop-color="#0D0F14"/></linearGradient>
<radialGradient id="hangat"><stop offset="0" stop-color="#FFE0A3" stop-opacity=".62"/><stop offset=".5" stop-color="#FFC46B" stop-opacity=".2"/><stop offset="1" stop-color="#FFB24A" stop-opacity="0"/></radialGradient>
<radialGradient id="bulan"><stop offset="0" stop-color="#FFF8DE"/><stop offset=".36" stop-color="#FFEFB9"/><stop offset=".38" stop-color="#FFE9A8" stop-opacity=".38"/><stop offset="1" stop-color="#9FB8FF" stop-opacity="0"/></radialGradient>
<radialGradient id="vinyet" cx=".5" cy=".46" r=".78"><stop offset=".55" stop-color="#05060F" stop-opacity="0"/><stop offset="1" stop-color="#05060F" stop-opacity=".78"/></radialGradient>
<linearGradient id="sorot" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#FFF3C4" stop-opacity=".85"/><stop offset="1" stop-color="#FFF3C4" stop-opacity="0"/></linearGradient>
<linearGradient id="cat" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset=".5" stop-color="#E4EAF4"/><stop offset="1" stop-color="#94A2BF"/></linearGradient>
<linearGradient id="kacam" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5E7DB8"/><stop offset=".45" stop-color="#1B2A50"/><stop offset="1" stop-color="#0D1430"/></linearGradient>
<linearGradient id="batu" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#B9C4DA"/><stop offset="1" stop-color="#4A587A"/></linearGradient>
<linearGradient id="ktp" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#CFF0FA"/><stop offset="1" stop-color="#7DC4DE"/></linearGradient>
<filter id="b8"><feGaussianBlur stdDeviation="8"/></filter><filter id="b22"><feGaussianBlur stdDeviation="22"/></filter><filter id="b40" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="40"/></filter></defs>`;
// ---------- wajah
function mulut(k,b){ // b = bukaan 0..1
  const m={senyum:`${isi(`M-34 34 Q0 ${46+b*12} 36 32 Q30 ${52+b*46} 0 ${54+b*50} Q-28 ${52+b*46} -34 34Z`,'#6B1420',7)}<path d="M-25 39 Q0 48 27 37 L24 47 Q0 56 -22 48Z" fill="#fff"/>`,
    cerita:`${el(2,50,20+b*8,8+b*24,'#6B1420',`stroke="${INK}" stroke-width="7"`)}${el(3,54+b*15,12+b*5,3+b*8,'#F0676F')}`,
    kaget:`${el(4,58,25,32+b*7,'#5A0F1B',`stroke="${INK}" stroke-width="7"`)}${el(5,76,15,10,'#F0676F')}`,
    meringis:`${isi('M-42 40 Q0 30 44 38 Q46 68 38 70 Q0 62 -36 70 Q-46 62 -42 40Z','#fff',7)}${garis('M-22 38V66 M-2 36V64 M19 36V65 M-42 53H44',4)}`};
  return m[k]}
function mata(k,x,t){const e=kedip(t),L=x*9; const b=(X,a,c)=>`${el(X,-8,a,c*e,'#fff',`stroke="${INK}" stroke-width="7"`)}${e>.5?`${el(X+L,-6,a*.52,c*.52,INK)}${el(X+L-5,-14,a*.18,a*.18,'#fff')}`:''}`;
  if(k=='tawa')return garis('M-58 -2 Q-38 -34 -18 -2 M20 -2 Q40 -34 60 -2',10); return k=='kaget'?b(-38,28,35)+b(42,28,35):b(-37,22,29)+b(41,22,29)}
const ALIS={senyum:'M-62 -52 Q-40 -70 -16 -56 M20 -56 Q44 -70 66 -52',cerita:'M-62 -62 Q-40 -78 -16 -60 M20 -52 Q44 -62 66 -44',kaget:'M-64 -58 Q-42 -84 -18 -70 M24 -70 Q48 -84 70 -58',meringis:'M-62 -44 Q-40 -62 -18 -66 M24 -66 Q46 -62 68 -44'};
function kepalaDio(o,t){const {e='cerita',lirik=0,b=0}=o;
  return `${el(0,0,106,110,'url(#kepala)',`stroke="${INK}" stroke-width="11"`)}
  ${el(-64,34,20,11,'#FF8C8C','opacity=".42"')}${el(70,34,20,11,'#FF8C8C','opacity=".42"')}
  ${mata(e=='meringis'||e=='kaget'?'kaget':o.tawa?'tawa':'biasa',lirik,t)}${garis(ALIS[e],13)}${mulut(e,b)}
  ${isi('M-108 -14 C-124 -70 -104 -126 -42 -142 C-6 -168 78 -158 104 -112 C126 -84 118 -40 108 -10 C100 -40 92 -58 78 -72 C40 -62 -14 -70 -46 -98 C-54 -72 -82 -60 -92 -40 C-98 -32 -104 -24 -108 -14Z','url(#rambut)',9)}
  ${garis('M-36 -126 C2 -146 62 -140 88 -108','7','#7C89A6','opacity=".75"')}${garis('M-24 -108 C14 -120 58 -114 82 -92 M-72 -108 C-88 -94 -94 -78 -96 -62','5','#5A6580','opacity=".7"')}
  ${e=='meringis'||e=='kaget'?[[-128,-40,0],[134,-56,.5],[126,20,.9]].map(([x,y,p])=>{const q=((t*.9+p)%1);return `<path transform="translate(${x} ${y+q*46})" d="M0 -20 C10 -4 13 4 13 11 A13 13 0 0 1 -13 11 C-13 4 -10 -4 0 -20Z" fill="#7FD3FF" stroke="${INK}" stroke-width="5" opacity="${1-q*.7}"/>`}).join(''):''}`}
const tangan=(x,y,r=0)=>G(x,y,1,r,`${el(0,0,25,23,'url(#kepala)',`stroke="${INK}" stroke-width="9"`)}${garis('M-6 -20 Q-4 -36 10 -34',11)}`);
function badanDio(){return `${isi('M-66 6 C-48 -16 48 -16 66 6 C84 60 80 150 72 214 L-72 214 C-80 150 -84 60 -66 6Z','url(#baju)',10)}
  ${isi('M-34 -12 L0 34 L34 -12 L52 4 L22 58 L0 34 L-22 58 L-52 4Z','#4C86EA',7)}${garis('M0 36V208',5,'#143473')}${[70,112,154].map(y=>el(0,y,5,5,'#DCE8FF')).join('')}
  ${garis('M-30 2 L4 116 L34 2',9,'#19B8B4')}${isi('M-22 114 H32 V184 H-22Z','#fff',6)}<rect x="-22" y="114" width="54" height="17" fill="#D8322C"/>${el(5,149,11,11,'#C7D2E8')}${garis('M-10 172H20',5,'#8E9AB5')}
  <text x="50" y="58" font-size="13" font-family="I" fill="#fff" text-anchor="middle">DIO</text>`}
const lengan=(p,q,r,c=1)=>`${garis(`M${p[0]} ${p[1]} Q${q[0]} ${q[1]} ${r[0]} ${r[1]}`,21)}${garis(`M${p[0]} ${p[1]} L${p[0]+(q[0]-p[0])*.62} ${p[1]+(q[1]-p[1])*.62}`,46)}${garis(`M${p[0]} ${p[1]} L${p[0]+(q[0]-p[0])*.62} ${p[1]+(q[1]-p[1])*.62}`,30,'#2F66C8')}`;
// ---------- pocong
function pocong(o,t){const {b=0,lirik=0,senyum=1}=o,g=sin(t*1.6)*2.5;
  return G(0,0,1,g,`${isi('M-96 -30 C-128 120 -120 330 -92 470 L92 470 C120 330 128 120 96 -30Z','url(#kafan)',10)}
  ${garis('M-60 120 C-70 220 -66 320 -54 430 M-8 130 C-14 240 -6 330 -10 440 M52 110 C70 210 62 330 50 430',6,'#A9B5CC')}${garis('M-112 98 Q0 136 114 96',20,'#8A5B33')}${garis('M-112 94 Q0 130 114 92',7,'#C08A55')}${garis('M20 116 L52 172 M20 116 L4 176',11,'#8A5B33')}
  ${isi('M-44 -152 C-84 -218 -58 -252 -30 -234 C-18 -264 14 -262 24 -236 C54 -254 82 -220 44 -152Z','url(#kafan)',9)}${garis('M-14 -166 L-22 -222 M10 -166 L16 -224',5,'#A9B5CC')}
  ${isi('M0 -166 C96 -166 134 -92 126 -18 C118 62 66 104 0 104 C-66 104 -118 62 -126 -18 C-134 -92 -96 -166 0 -166Z','url(#kafan)',10)}${garis('M-46 -150 Q0 -136 46 -150',17,'#8A5B33')}
  ${el(0,-20,86,88,'url(#muka)',`stroke="${INK}" stroke-width="7"`)}${el(-34,-24,34,38,'#46527A','opacity=".6"')}${el(36,-24,34,38,'#46527A','opacity=".6"')}
  ${[-34,36].map(x=>`${el(x,-24,24,29*kedip(t+1.4),'#fff',`stroke="${INK}" stroke-width="6"`)}${kedip(t+1.4)>.5?el(x+lirik*9,-22,11,14,INK)+el(x+lirik*9-4,-29,4,4,'#fff'):''}`).join('')}
  ${garis(senyum?'M-60 -68 Q-36 -84 -14 -68 M16 -68 Q40 -84 62 -68':'M-60 -62 Q-36 -76 -14 -74 M16 -74 Q40 -76 62 -62',9)}
  ${b>.02||senyum>1?isi(`M-32 26 Q0 42 34 26 Q28 ${46+b*34} 0 ${48+b*36} Q-26 ${46+b*34} -32 26Z`,'#2A1430',6)+'<path d="M-14 33 h11 v11 h-11z M4 33 h11 v10 h-11z" fill="#fff"/>':garis('M-26 28 Q2 48 30 26',8)}`)}
// ---------- latar
function kota(t){let s='';const R=i=>{const v=sin(i*127.1+3)*43758.5;return v-Math.floor(v)};
  for(let i=0;i<9;i++){const w=70+R(i)*70,h=120+R(i+9)*210,x=((i*170-t*16)%1530+1530)%1530-190;s+=`<rect x="${x}" y="${700-h}" width="${w}" height="${h+60}" fill="#18265A"/>`;for(let a=0;a<3;a++)for(let c=0;c<5;c++)if(R(i*31+a*7+c)>.45)s+=`<rect x="${x+12+a*w*.29}" y="${716-h+c*36}" width="13" height="17" fill="#FFD98A" opacity=".85"/>`}
  const W=['#FFB648','#FF6A5E','#59C8FF','#FFE28A','#A8FF9E'];for(let i=0;i<11;i++){const x=((i*149-t*(60+R(i+40)*50))%1500+1500)%1500-200;s+=el(x,560+R(i+60)*140,24+R(i+20)*32,24+R(i+20)*32,W[i%5],'opacity=".5"')}return s}
function mobil(o,t){const g=sin(t*7)*1.6; // dalam kabin, kamera di dasbor
  const roda=`<g transform="translate(330 1500) rotate(${sin(t*1.3)*4}) scale(1 .8)">${el(0,0,238,238,'none',`stroke="${INK}" stroke-width="58"`)}${el(0,0,238,238,'none','stroke="#343A47" stroke-width="40"')}<path d="M-190 -140 A238 238 0 0 1 120 -206" fill="none" stroke="#8D99B3" stroke-width="7" stroke-linecap="round"/>${isi('M-222 -14 L-84 -34 L-84 40 L-216 40Z','#9AA4B8',8)}${isi('M222 -14 L84 -34 L84 40 L216 40Z','#9AA4B8',8)}${isi('M-92 -62 H92 Q112 40 58 96 H-58 Q-112 40 -92 -62Z','#232730',9)}</g>`;
  return `<rect width="1080" height="1920" fill="#0C0E16"/><g transform="translate(-86 -300) scale(1.16)"><g filter="url(#b8)"><rect x="0" y="380" width="1080" height="400" fill="url(#langit)"/>${kota(t)}</g>
  <path d="M0 0 H1080 V1500 H0Z M196 420 Q120 420 112 500 L70 730 Q64 772 110 772 H970 Q1016 772 1010 730 L968 500 Q960 420 884 420Z" fill="url(#plafon)" fill-rule="evenodd" stroke="${INK}" stroke-width="10"/>
  <path d="M190 446 L330 446 L250 760 L104 760Z" fill="#fff" opacity=".07"/><path d="M0 780 H1080 V1500 H0Z" fill="#191C25"/>
  ${isi('M430 1400 L450 900 Q460 826 540 822 H960 Q1040 826 1050 900 L1090 1400Z','url(#kursi)',10)}${garis('M620 850 L600 1380 M880 850 L900 1380',6,'#565E70','opacity=".7"')}
  ${isi('M470 330 H610 Q622 330 620 344 L612 384 H468 L460 344 Q458 330 470 330Z','#2A2E39',8)}<rect x="482" y="348" width="116" height="22" rx="11" fill="#FFF6D8"/>
  ${G(760,o.py??1060,o.ps??1.12,0,pocong(o.p,t))}
  ${isi('M60 1420 L90 800 Q96 700 190 690 H452 Q546 700 552 800 L590 1420Z','url(#kursi)',10)}${isi('M200 700 Q206 590 270 582 H372 Q436 590 442 700Z','url(#kursi)',10)}
  <g transform="translate(320 ${1110+g})">${badanDio()}${garis('M-62 12 L74 196',30,INK)}${garis('M-62 12 L74 196',18,'#717B90')}</g><g transform="translate(${324+sin(t*1.9)*4} ${948+g+sin(t*2.3)*3}) rotate(${(o.miring??3)+sin(t*1.7)*2.2}) scale(1.38)">${kepalaDio(o.d,t)}</g>
  ${roda}
  ${lengan([244,1146+g],[96,1270],[140,1392])}${tangan(134,1398,-20)}${o.kanan||(lengan([396,1146+g],[570,1290],[520,1392])+tangan(524,1398,20))}
  <path d="M0 1560 Q540 1440 1080 1560 V1920 H0Z" fill="url(#dasbor)" stroke="${INK}" stroke-width="10"/><path d="M40 1580 Q540 1466 1040 1580" stroke="#8792AB" stroke-width="7" fill="none" opacity=".55" stroke-linecap="round"/>
  <path d="M0 1690 Q540 1580 1080 1690 V1800 Q540 1700 0 1800Z" fill="url(#merah)" stroke="${INK}" stroke-width="9"/><path d="M20 1702 Q540 1597 1060 1702" stroke="#FFB3A8" stroke-width="6" fill="none" opacity=".75"/>
  ${el(540,430,620,560,'url(#hangat)','style="mix-blend-mode:screen"')}</g><rect width="1080" height="1920" fill="url(#vinyet)"/><g transform="translate(-86 -300) scale(1.16)">${o.atas||''}</g>`}
const nisan=(x,y,s,n)=>G(x,y,s,0,`${el(0,8,120,20,'#070B1C','opacity=".55" filter="url(#b8)"')}${isi('M-74 0 V-150 Q-74 -226 0 -226 Q74 -226 74 -150 V0Z','url(#batu)',9)}<path d="M-54 -20 V-146 Q-54 -204 0 -206" fill="none" stroke="#E6EDFB" stroke-width="7" opacity=".7" stroke-linecap="round"/><text y="-128" font-size="35" font-family="I" text-anchor="middle" fill="#202A46">${n}</text>${garis('M-40 -100H40 M-28 -78H28',7,'#33405F')}${isi('M-96 0 H96 V22 H-96Z','#56658A',8)}`);
function pohon(x,y,s){return G(x,y,s,0,garis('M0 0 C-10 -160 20 -260 -10 -420 M2 -220 C60 -280 90 -300 120 -390 M-4 -300 C-60 -340 -90 -380 -110 -470 M60 -290 C100 -300 130 -290 160 -320 M-60 -350 C-100 -350 -120 -340 -150 -370 M-10 -420 C0 -470 30 -500 40 -560',26,'#0B1233'))}
function sigra(x,y,s){return G(x,y,s,0,`${el(0,8,440,34,'#050818','opacity=".7" filter="url(#b8)"')}
  ${isi('M-428 -70 C-436 -130 -420 -164 -350 -178 L-262 -196 C-214 -262 -150 -306 -76 -312 L250 -312 C334 -308 372 -262 392 -176 C416 -150 418 -110 412 -60 L400 -44 H-410Z','url(#cat)',11)}
  ${isi('M-222 -196 C-184 -248 -140 -280 -84 -284 L-40 -284 V-190Z','url(#kacam)',7)}${isi('M-22 -284 H122 V-188 H-22Z','url(#kacam)',7)}${isi('M140 -284 H246 C302 -280 328 -240 342 -186 L140 -188Z','url(#kacam)',7)}
  <path d="M-170 -206 L-110 -274 M10 -194 L60 -278 M180 -194 L226 -278" stroke="#fff" stroke-width="13" opacity=".28"/>
  ${garis('M-30 -182 V-60 M132 -180 V-62 M-236 -176 C-250 -140 -244 -90 -234 -62',5,'#5B6989')}${garis('M-400 -134 C-200 -160 200 -160 404 -136',5,'#8D9BB8')}${garis('M12 -150H52 M176 -150H216',10,'#4A5878')}
  ${isi('M-420 -150 L-352 -162 C-342 -144 -356 -124 -418 -116Z','#FFF3BE',7)}${isi('M392 -170 L372 -170 L376 -112 L412 -108Z','#E3322C',7)}${isi('M-232 -206 C-252 -230 -214 -240 -204 -212Z','#D8DFEC',7)}<path d="M-428 -70 L-410 -44 H400 L412 -66Z" fill="#2B3448"/>
  ${[-250,262].map(X=>`${el(X,-34,78,78,'#1B2030')}${el(X,-30,66,66,'#15181F',`stroke="${INK}" stroke-width="8"`)}${el(X,-30,42,42,'#C3CCDD',`stroke="${INK}" stroke-width="6"`)}${[0,1,2,3,4].map(i=>`<path d="M${X} -30 L${X+38*cos(i*1.257)} ${-30+38*sin(i*1.257)}" stroke="#2A3040" stroke-width="10"/>`).join('')}${el(X,-30,9,9,'#fff')}`).join('')}`)}
function kabut(t,y,o){return `<g filter="url(#b40)" opacity="${o}">${[0,1,2,3].map(i=>el(((i*430+t*(22+i*5))%1700)-300,y+(i%2)*46,330,62,'#C9D8F5')).join('')}</g>`}
function kuburan(o,t){let b='';for(let i=0;i<46;i++){const v=sin(i*91.7)*9999,u=sin(i*47.3)*9999;b+=el((v-Math.floor(v))*1080,(u-Math.floor(u))*760,2+(i%3),2+(i%3),'#fff',`opacity="${.45+.4*sin(t*2+i)}"`)}
  const J=1470,by=sin(t*2.2)*3;
  return `<rect width="1080" height="1920" fill="url(#langit)"/>${b}${el(760,440,330,330,'url(#bulan)')}${el(716,400,17,17,'#EBD693')}${el(800,470,24,24,'#EBD693')}${el(770,392,10,10,'#EBD693')}
  <path d="M0 1010 C160 930 320 980 470 940 C660 890 860 960 1080 900 V1400 H0Z" fill="#1A2A5E"/><path d="M0 1120 C220 1050 400 1100 620 1060 C820 1030 960 1070 1080 1040 V1500 H0Z" fill="#111D48"/>
  ${pohon(96,1190,1.45)}${pohon(1010,1130,1.1)}${kabut(t,1130,.5)}<path d="M0 1210 C300 1160 760 1180 1080 1200 V1920 H0Z" fill="#1C2C52"/><path d="M0 1210 C300 1160 760 1180 1080 1200" stroke="#7E9AD0" stroke-width="6" fill="none" opacity=".7"/>
  ${nisan(400,1268,.62,'SITI')}${nisan(560,1262,.55,'BUDI')}${nisan(250,1300,.75,'TONO')}${kabut(t+9,1290,.55)}
  <path d="M0 1400 C300 1350 780 1360 1080 1390 V1920 H0Z" fill="#2B3550"/><path d="M0 1400 C300 1350 780 1360 1080 1390" stroke="#92A7D4" stroke-width="7" fill="none" opacity=".6"/>
  ${sigra(800,1400,.86)}<path d="M446 1276 L-60 1190 L-60 1470 L446 1306Z" fill="url(#sorot)" opacity=".75" style="mix-blend-mode:screen"/>
  ${nisan(150,1500,1.12,'UDIN')}${G(150,1500,1.12,0,isi('M-62 -306 H62 V-250 H-62Z','#2E7D4F',7)+`<text y="-269" font-size="23" font-family="I" text-anchor="middle" fill="#fff">BLOK C/7</text>`+garis('M0 -248V-230',8))}
  ${el(530,J+132,130,24,'#050818','opacity=".6" filter="url(#b8)"')}
  <g transform="translate(530 ${J-330+by}) scale(1.02)">${garis('M-34 210 Q-46 320 -40 430 M34 210 Q50 320 42 430',30)}${isi('M-62 452 Q-64 420 -34 420 H-22 V452Z','#20242E',7)}${isi('M64 452 Q66 420 36 420 H24 V452Z','#20242E',7)}${garis('M-30 214 L-38 330 M30 214 L40 330',50)}${garis('M-30 214 L-38 330 M30 214 L40 330',34,'#C9A97A')}${badanDio()}${lengan([-62,30],[-142,120],[-104,206])}${tangan(-100,212,150)}${lengan([62,30],[168,70],[118,-46])}${isi('M96 -128 h44 a8 8 0 0 1 8 8 v74 a8 8 0 0 1 -8 8 h-44 a8 8 0 0 1 -8 -8 v-74 a8 8 0 0 1 8 -8Z','#20242E',7)}${tangan(120,-50,-30)}
  <g transform="translate(2 ${-128+sin(t*1.8)*3}) rotate(${-4+sin(t*1.5)*2}) scale(1.12)">${kepalaDio(o.d,t)}</g></g>
  ${kabut(t+4,1640,.6)}<rect width="1080" height="1920" fill="url(#vinyet)"/>`}
function kartu(t){return G(742,1330+sin(t*2)*5,1.16,-5+sin(t*3)*1.2,`${el(0,150,190,24,'#000','opacity=".4" filter="url(#b8)"')}${isi('M-206 -130 H206 Q226 -130 226 -110 V118 Q226 138 206 138 H-206 Q-226 138 -226 118 V-110 Q-226 -130 -206 -130Z','url(#ktp)',10)}<g font-family="I" fill="#14213D"><text y="-88" font-size="30" text-anchor="middle">KARTU PENDUDUK</text><g font-size="25"><text x="-168" y="-40">NAMA : UDIN</text><text x="-168" y="-2">LAHIR : 1901</text><text x="-168" y="50">BERLAKU HINGGA</text></g><text x="-168" y="100" font-size="40" fill="#D3211B">SEUMUR HIDUP</text></g>${isi('M118 -62 H200 V34 H118Z','#D8322C',6)}${el(159,-26,21,23,'#fff')}${isi('M128 34 Q130 2 159 2 Q188 2 190 34Z','#fff',0)}`)+lengan([396,1146],[512,1300],[506,1344])+tangan(510,1352,60)}
const bic=(t,a=1)=>a*abs(sin(t*9.3)*sin(t*3.7+.6));
const ADEGAN={
 1:t=>mobil({d:{e:'cerita',lirik:0,b:bic(t)},p:{lirik:-1,senyum:0},py:1200-90*min(1,max(0,(t-.3)/1.6))},t),
 2:t=>kuburan({d:{e:'cerita',lirik:-1,b:bic(t)}},t),
 3:t=>mobil({d:{e:'senyum',tawa:1,b:.4+bic(t,.6)},p:{lirik:-1,senyum:1},py:1040},t),
 4:t=>mobil({d:{e:'meringis',lirik:1},miring:-3,p:{lirik:-1,senyum:2,b:.3},py:1040,kanan:' ',atas:kartu(t)},t)};
window.lukis=(n,t,teks,warna='#fff')=>{document.body.innerHTML=`<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">${DEFS}${ADEGAN[n](t)}${teks?teks.split('\n').map((s,i)=>`<text x="540" y="${(n==2?1700:1640)+i*88}" text-anchor="middle" font-family="I" font-size="74" fill="${warna}" stroke="${INK}" stroke-width="20" paint-order="stroke" stroke-linejoin="round">${s}</text>`).join(''):''}</svg>`};
