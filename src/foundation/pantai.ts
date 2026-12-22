import * as THREE from "three";
import { random } from "remotion";
import { mesh, putar, ss, std, trek, halus } from "./alat";

/** Pantai dari atas: pasir kering/basah, buih, air. Di akhir ombak menyapu layar (alpha) untuk membuka adegan berikutnya. */
export const buatPantai = (cv: HTMLCanvasElement) => {
  const W = 810, H = 1440; const r = new THREE.WebGLRenderer({ canvas: cv, alpha: true, antialias: false, preserveDrawingBuffer: true, premultipliedAlpha: false }); r.setSize(W, H, false);
  // benda di pasir dirender sekali
  const so = new THREE.Scene(); so.add(new THREE.HemisphereLight("#FFF8EC", "#D9A36A", 1.9)); const d = new THREE.DirectionalLight("#FFF1D6", 2.6); d.position.set(-3, 5, 6); d.castShadow = true; d.shadow.mapSize.set(2048, 2048); Object.assign(d.shadow.camera, { left: -6, right: 6, top: 9, bottom: -9 }); d.shadow.radius = 5; d.shadow.bias = -0.001; so.add(d); mesh(new THREE.PlaneGeometry(20, 30), new THREE.ShadowMaterial({ opacity: 0.34, color: "#7A4316" }), [0, 0, 0], so);
  const bintang = (x: number, y: number, k: number, c: string, rot: number) => { const g = new THREE.Group(); g.position.set(x, y, 0.1 * k); g.rotation.z = rot; g.scale.setScalar(k); so.add(g); const q = new THREE.Shape(); const P = Array.from({ length: 10 }, (_, i) => { const a = (i / 10) * 6.283 + Math.PI / 2, R = i % 2 ? 0.36 : 1.0; return new THREE.Vector2(Math.cos(a) * R, Math.sin(a) * R); }); const cr = new THREE.CatmullRomCurve3(P.map((p) => new THREE.Vector3(p.x, p.y, 0)), true, "catmullrom", 0.35).getPoints(160); q.setFromPoints(cr.map((p) => new THREE.Vector2(p.x, p.y))); mesh(new THREE.ExtrudeGeometry(q, { depth: 0.04, bevelEnabled: true, bevelSize: 0.05, bevelThickness: 0.14, bevelSegments: 8 }), std(c, 0.7), [0, 0, 0], g); for (let i = 0; i < 5; i++) for (let j = 0; j < 6; j++) { const a = (i / 5) * 6.283 + Math.PI / 2, R = 0.08 + j * 0.135; mesh(new THREE.SphereGeometry(0.036 - j * 0.0035, 14, 10), std("#FFD9BC", 0.6), [Math.cos(a) * R, Math.sin(a) * R, 0.2 - j * 0.006], g); } };
  bintang(1.75, -3.55, 1.05, "#EE6E4A", 0.35); bintang(-2.9, -6.4, 0.55, "#F3A25C", -0.5);
  const kerang = (x: number, y: number, k: number, c: string, rot: number) => { const g = new THREE.Group(); g.position.set(x, y, 0.05); g.rotation.set(0.35, 0, rot); g.scale.setScalar(k); so.add(g); for (let i = 0; i < 11; i++) { const a = (i / 10 - 0.5) * 2.1; const m = mesh(new THREE.SphereGeometry(1, 18, 12).translate(0, 1, 0), std(i % 2 ? c : "#FFF4E8", 0.45), [0, 0, 0], g, [0, 0, -a]); m.scale.set(0.085, 0.42 * (1 - 0.12 * Math.abs(a)), 0.13); } }; kerang(-2.5, -3.0, 0.95, "#F5B5A8", 0.4); kerang(3.2, -5.9, 0.7, "#E9C7F0", -0.6); mesh(putar([[0, 0], [0.1, 0.02], [0.22, 0.18], [0.17, 0.4], [0.09, 0.62], [0, 0.85]]), std("#F2D3AE", 0.5), [0.2, -6.7, 0.14], so, [0.2, 0, 1.1]); for (let i = 0; i < 26; i++) mesh(new THREE.SphereGeometry(0.05 + random(`b${i}`) * 0.07, 14, 10), std(["#C98F5F", "#FFF1DD", "#A8764F"][i % 3], 0.6), [(random(`x${i}`) - 0.5) * 8.4, (random(`y${i}`) - 0.5) * 14, 0.03], so).scale.z = 0.6;
  const oc = new THREE.OrthographicCamera(-4.5, 4.5, 8, -8, 0.1, 40); oc.position.z = 20; const RT = new THREE.WebGLRenderTarget(1080, 1920, { samples: 4 }); r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap; r.setRenderTarget(RT); r.setClearColor("#D69A5E", 0); r.clear(); r.render(so, oc); r.setRenderTarget(null);
  const U = { t: { value: 0 }, pantai: { value: 0 }, basah: { value: 0 }, sapu: { value: -1 }, zoom: { value: 1 }, benda: { value: RT.texture } };
  const m = new THREE.ShaderMaterial({ uniforms: U, transparent: true, vertexShader: "varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}", fragmentShader: `
  precision highp float;varying vec2 v;uniform float t,pantai,basah,sapu,zoom;uniform sampler2D benda;
  float h(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
  float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
  float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*n(p);p=p*2.03+17.1;a*=.5;}return s;}
  float sel(vec2 p){vec2 i=floor(p),f=fract(p);float a=9.,b=9.;for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 g=vec2(x,y),o=vec2(h(i+g),h(i+g+7.7));o=.5+.4*sin(t*.9+6.28*o);float d=length(g+o-f);if(d<a){b=a;a=d;}else if(d<b)b=d;}return b-a;}
  float bukit(vec2 p){return sin(p.y*20.+fb(p*3.)*5.+p.x*3.)*.5+.5;}
  vec3 lin(vec3 c){return pow(c,vec3(2.2));}
  void main(){vec2 u=(v-.5)/zoom+.5;vec2 p=vec2(u.x,(1.-u.y)*1.7778);float y=p.y/1.7778;
   float g=.09*(p.x-.5)+(fb(vec2(p.x*2.6+t*.07,t*.13))-.5)*.13+(fb(vec2(p.x*9.-t*.1,t*.2+3.))-.5)*.035;
   float tepi=pantai+g; float wet=basah+.09*(p.x-.5)+(fb(vec2(p.x*3.1,2.))-.5)*.09;
   float bk=bukit(p),bx=bukit(p+vec2(.004,.003)); float but=h(floor(p*720.)),bt2=n(p*230.);
   vec3 kering=mix(vec3(.985,.885,.70),vec3(.945,.755,.53),smoothstep(.2,1.,y)); kering*=.965+.05*bk+(bk-bx)*1.6; kering+=(bt2-.5)*.07; kering=mix(kering,vec3(.62,.40,.24),step(.985,but)*.55); kering=mix(kering,vec3(1.,.97,.9),step(.0,-but+.012)*.7);
   vec3 bsh=vec3(.70,.455,.28)*(.95+.1*bt2)+(bk-bx)*.5; bsh=mix(bsh,vec3(.42,.25,.15),step(.985,but)*.5); float kil=smoothstep(.52,.9,fb(p*vec2(5.,11.)+vec2(0.,t*.05))); bsh+=kil*vec3(.16,.17,.17); 
   float lb=smoothstep(.012,-.02,y-wet); vec3 pas=mix(kering,bsh,lb); 
   float dlm=tepi-y; float air=smoothstep(-.002,.004,dlm); vec2 ref=air*vec2(sin(p.y*42.+t*2.),cos(p.x*38.+t*1.7))*.0035; vec4 b=texture2D(benda,vec2(u.x,u.y)+ref); vec3 bc=b.a>.001?pow(b.rgb/max(b.a,.001),vec3(1./2.2)):vec3(0.); pas=mix(pas,bc*mix(1.,.86,lb),b.a);
   float dl=clamp(dlm*1.25,0.,1.); vec3 warna=mix(vec3(.70,.96,.88),vec3(.30,.80,.77),smoothstep(0.,.35,dl)); warna=mix(warna,vec3(.05,.50,.58),smoothstep(.28,.85,dl)); warna=mix(warna,vec3(.02,.40,.50),smoothstep(.3,0.,y)*smoothstep(.02,.2,dl));
   float ka=1.-smoothstep(.0,.13,sel(p*7.+fb(p*4.+t*.1)*1.2)); float kc=ka*(1.-smoothstep(.0,.65,dl)); vec3 laut=mix(pas*vec3(.80,1.02,1.),warna,smoothstep(-.02,.22,dl)*.92+.05)+kc*.17; laut+=smoothstep(.5,.85,fb(p*vec2(9.,30.)+vec2(t*.5,-t*.9)))*.16*smoothstep(.1,.5,dl);
   vec3 c=mix(pas,laut,air);
   float rd=1.-smoothstep(.0,.16,sel(p*vec2(19.,24.)+vec2(0.,t*.25)+fb(p*8.)*1.5)); float f1=smoothstep(.0,.004,dlm)*smoothstep(.030+.02*fb(p*vec2(30.,30.)+t*.5),.010,dlm); float f2=rd*smoothstep(.0,.01,dlm)*smoothstep(.15,.02,dlm); float f3=rd*smoothstep(.012,.0,abs(dlm-.2-.03*sin(p.x*6.+t)))*.6; float bu=clamp(f1+f2*.9+f3,0.,1.); 
   float bay=smoothstep(-.018,0.,dlm)*(1.-air); c*=1.-.22*bay; c=mix(c,vec3(1.,.995,.965),bu);
   c*=1.-.16*pow(length(v-.5)*1.25,3.);
   float al=1.; if(sapu>-.5){float s2=sapu+.05*(p.x-.5)+(fb(vec2(p.x*3.,t*.6))-.5)*.16; al=smoothstep(-.004,.004,y-s2); float ff=smoothstep(.07+.03*fb(p*22.),.0,y-s2)*al; c=mix(c,vec3(1.,.995,.97),max(ff,rd*smoothstep(.24,.05,y-s2)*.9));}
   gl_FragColor=vec4(c,al);}` });
  const layar = new THREE.Scene(); layar.add(new THREE.Mesh(new THREE.PlaneGeometry(2, 2), m)); const kam = new THREE.Camera(); void ss;
  const K = [[35.5, 0.17], [37.2, 0.21], [38.8, 0.17], [40.2, 0.2], [42.0, 0.8], [42.5, 0.82], [43.9, 0.6], [44.1, 0.6], [44.75, 1.25]];
  return { draw: (t: number) => { U.t.value = t; U.pantai.value = trek(K, t, (x, a, b) => { const k = Math.max(0, Math.min(1, (x - a) / (b - a))); return k * k * (3 - 2 * k); })[0]; let w = 0.225; if (t > 40) for (let q = 40; q <= Math.min(t, 42.6); q += 0.05) w = Math.max(w, trek(K, q)[0]); U.basah.value = w - 0.01 - 0.02 * halus(t, 42.6, 45); U.sapu.value = t > 44.15 ? -0.25 + 1.45 * halus(t, 44.15, 45.1) : -1; U.zoom.value = 1 + 4 * (1 - halus(t, 35.5, 36.7)) + 0.04 * Math.sin(t * 0.3); r.render(layar, kam); } };
};
