// Mesin kartun 2.5D: karakter 2D (canvas) berdiri di dunia 3D (three.js).
// Semua fungsi murni terhadap waktu t (detik) supaya aman untuk render paralel Remotion.
import * as THREE from "three";

export const W = 1080;
export const H = 1920;

// ---------- util ----------
export const clamp = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lerp = (a: number, b: number, k: number) => a + (b - a) * k;
/** 0..1 halus dari t0 selama d detik */
export const ease = (t: number, t0: number, d: number) => {
  const k = clamp((t - t0) / d);
  return k * k * (3 - 2 * k);
};
/** 0 -> 1 dengan overshoot: dipakai untuk semua "pop" & pergantian pose */
export const pop = (t: number, t0: number, d = 0.28) => {
  const k = clamp((t - t0) / d);
  if (k <= 0) return 0;
  return 1 + 2.7 * Math.pow(k - 1, 3) + 1.7 * Math.pow(k - 1, 2);
};
/** acak deterministik, JANGAN pakai Math.random() */
export const rng = (seed: number) => () => {
  seed = (seed + 0x6d2b79f5) | 0;
  let r = Math.imul(seed ^ (seed >>> 15), 1 | seed);
  r = (r + Math.imul(r ^ (r >>> 7), 61 | r)) ^ r;
  return ((r ^ (r >>> 14)) >>> 0) / 4294967296;
};

export type Draw = (c: CanvasRenderingContext2D, w: number, h: number) => void;
export const canvasOf = (w: number, h: number, draw: Draw) => {
  const el = document.createElement("canvas");
  el.width = w;
  el.height = h;
  draw(el.getContext("2d")!, w, h);
  return el;
};
export const textureOf = (w: number, h: number, draw: Draw) => {
  const t = new THREE.CanvasTexture(canvasOf(w, h, draw));
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 4;
  return t;
};

// ---------- palet: ganti mood = ganti palet, bukan ganti set ----------
export type Palette = {
  skyTop: string; skyMid: string; skyLow: string; cloud: string; cloudShade: string;
  sun: string; sunPower: number; fill: string; ground: string; fillPower: number;
  tint: string; tanah: string; debu: string; bayang: string; far: string; near: string; sunPos: [number, number, number];
};
export const SIANG: Palette = {
  skyTop: "#1a5cc0", skyMid: "#4a94e4", skyLow: "#cfeaff", cloud: "#ffffff", cloudShade: "#b9d3ee",
  sun: "#fff0d0", sunPower: 3.1, fill: "#c4dcff", ground: "#a5693c", fillPower: 0.75,
  tint: "#ffffff", tanah: "#ffe9d2", debu: "#e9c79c", bayang: "#3a1c10", far: "#86aecb", near: "#5f9468", sunPos: [-5, 8, 5],
};
export const SENJA: Palette = {
  skyTop: "#6a3a93", skyMid: "#d0558c", skyLow: "#ffc36e", cloud: "#ffdcb8", cloudShade: "#cf7ba5",
  sun: "#ffc49a", sunPower: 3.4, fill: "#d8a0dc", ground: "#7a3040", fillPower: 0.8,
  tint: "#ffe9df", tanah: "#d08a98", debu: "#f0a58c", bayang: "#2c0d24", far: "#b3608f", near: "#7d4a6d", sunPos: [-6, 5, 4],
};

// ---------- papan karakter ----------
/** Bidang datar yang kakinya di y=0, selalu menoleh ke kamera, dan melempar bayangan sesuai siluet. */
export class Board {
  mesh: THREE.Mesh<THREE.PlaneGeometry, THREE.MeshBasicMaterial>;
  private ctx: CanvasRenderingContext2D;
  constructor(public w: number, public h: number, private pw: number, private ph: number, tint = "#fff") {
    const el = canvasOf(pw, ph, () => undefined);
    this.ctx = el.getContext("2d")!;
    const map = new THREE.CanvasTexture(el);
    map.colorSpace = THREE.SRGBColorSpace;
    map.anisotropy = 4;
    const geo = new THREE.PlaneGeometry(w, h);
    geo.translate(0, h / 2, 0);
    this.mesh = new THREE.Mesh(
      geo,
      // Basic = tidak kena shading 3D: karakter tetap datar & warnanya bersih
      new THREE.MeshBasicMaterial({ map, color: tint, alphaTest: 0.5, alphaToCoverage: true, side: THREE.DoubleSide }),
    );
    this.mesh.castShadow = true;
  }
  paint(draw: Draw) {
    this.ctx.setTransform(1, 0, 0, 1, 0, 0);
    this.ctx.clearRect(0, 0, this.pw, this.ph);
    this.ctx.save();
    draw(this.ctx, this.pw, this.ph);
    this.ctx.restore();
    this.mesh.material.map!.needsUpdate = true;
    return this;
  }
  at(x: number, y: number, z: number, rot = 0, sx = 1, sy = 1) {
    this.mesh.position.set(x, y, z);
    this.mesh.rotation.set(0, 0, rot);
    this.mesh.scale.set(sx, sy, 1);
    return this;
  }
}

// ---------- satu adegan ----------
export type Shot = { pos: [number, number, number]; look: [number, number, number]; focus?: number; fov?: number };
export type Stage = { scene: THREE.Scene; env?: THREE.Scene; faceCamera: THREE.Object3D[]; update: (t: number) => Shot };

const VERT = "varying vec2 v; void main(){ v=uv; gl_Position=vec4(position.xy,0.,1.); }";
// Depth of field (gather, spiral emas) + vignette + saturasi. Inilah yang memberi rasa "miniatur".
const FRAG = `
varying vec2 v; uniform sampler2D tC; uniform sampler2D tD; uniform vec2 px;
uniform float near, far, focus, blurFar, blurNear;
float dist(vec2 u){ float z=texture2D(tD,u).x; return near*far/(far-z*(far-near)); }
float coc(float d){ float k=(d-focus)/d; return k>0. ? clamp((k-.16)*1.5,0.,1.)*blurFar : clamp((-k-.10)*1.2,0.,1.)*blurNear; }
void main(){
  float d0=dist(v), c0=coc(d0); vec3 acc=texture2D(tC,v).rgb; float tot=1.;
  float R=max(blurFar,blurNear), r=1.; 
  for(int i=0;i<90;i++){
    if(r>R) break;
    float a=float(i)*2.39996323; vec2 u=v+vec2(cos(a),sin(a))*r*px;
    float d=dist(u), c=coc(d); if(d>d0) c=min(c,c0*2.);
    float m=smoothstep(r-.7,r+.7,c); acc+=mix(acc/tot,texture2D(tC,u).rgb,m); tot+=1.; r+=2.2/r;
  }
  vec3 col=acc/tot;
  float l=dot(col,vec3(.2126,.7152,.0722)); col=mix(vec3(l),col,1.08);
  vec2 q=v-.5; col*=1.-.55*dot(q,q);
  col=clamp(col,0.,1.);
  col=mix(col*12.92,1.055*pow(col,vec3(1./2.4))-.055,step(.0031308,col));
  col=mix(col,smoothstep(0.,1.,col),.28);
  gl_FragColor=vec4(col,1.);
}`;

export class Engine {
  renderer: THREE.WebGLRenderer;
  private rt: THREE.WebGLRenderTarget;
  private cam = new THREE.PerspectiveCamera(40, W / H, 0.2, 200);
  private post: THREE.ShaderMaterial;
  private quad = new THREE.Scene();
  private quadCam = new THREE.Camera();
  constructor() {
    this.renderer = new THREE.WebGLRenderer({ preserveDrawingBuffer: true });
    this.renderer.setPixelRatio(1);
    this.renderer.setSize(W, H, false);
    this.renderer.shadowMap.enabled = true;
    this.renderer.shadowMap.type = THREE.PCFShadowMap;
    this.rt = new THREE.WebGLRenderTarget(W, H, { samples: 4, type: THREE.HalfFloatType });
    this.rt.depthTexture = new THREE.DepthTexture(W, H);
    this.post = new THREE.ShaderMaterial({
      vertexShader: VERT, fragmentShader: FRAG, depthTest: false,
      uniforms: {
        tC: { value: this.rt.texture }, tD: { value: this.rt.depthTexture }, px: { value: new THREE.Vector2(1 / W, 1 / H) },
        near: { value: 0.2 }, far: { value: 200 }, focus: { value: 6 }, blurFar: { value: 14 }, blurNear: { value: 16 },
      },
    });
    const q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), this.post);
    q.frustumCulled = false;
    this.quad.add(q);
  }
  draw(stage: Stage, t: number, out: CanvasRenderingContext2D) {
    if (stage.env && !stage.scene.environment) {
      const pm = new THREE.PMREMGenerator(this.renderer);
      stage.scene.environment = pm.fromScene(stage.env, 0.02).texture; // pantulan langit di cat & kaca
      stage.scene.environmentIntensity = 0.55;
    }
    const s = stage.update(t);
    this.cam.fov = s.fov ?? 40;
    this.cam.position.set(...s.pos);
    this.cam.lookAt(...s.look);
    this.cam.updateProjectionMatrix();
    for (const o of stage.faceCamera) {
      o.rotation.y = Math.atan2(s.pos[0] - o.position.x, s.pos[2] - o.position.z) * 0.8;
    }
    const look = new THREE.Vector3(...s.look);
    this.post.uniforms.focus.value = s.focus ?? this.cam.position.distanceTo(look);
    this.renderer.setRenderTarget(this.rt);
    this.renderer.render(stage.scene, this.cam);
    this.renderer.setRenderTarget(null);
    this.renderer.render(this.quad, this.quadCam);
    out.drawImage(this.renderer.domElement, 0, 0);
  }
  dispose() {
    this.rt.dispose();
    this.renderer.dispose();
    this.renderer.forceContextLoss();
  }
}

// ---------- transisi "benda lewat" ----------
/** Benda besar buram menyapu layar; pergantian adegan tersembunyi di baliknya. k = 0..1 */
export const wipe = (
  out: CanvasRenderingContext2D, k: number, prop: HTMLCanvasElement,
  drawOld: () => void, drawNew: () => void, dir: 1 | -1 = -1,
) => {
  const w = prop.width;
  const mid = dir === -1 ? lerp(W + w / 2, -w / 2, k) : lerp(-w / 2, W + w / 2, k);
  drawOld();
  out.save();
  out.beginPath();
  if (dir === -1) out.rect(mid, 0, W * 3, H);
  else out.rect(mid - W * 3, 0, W * 3, H);
  out.clip();
  drawNew();
  out.restore();
  out.drawImage(prop, mid - w / 2, 0);
};
