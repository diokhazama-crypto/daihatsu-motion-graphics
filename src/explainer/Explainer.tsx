// Cartoon explainer composition: detailed 3D shots + camera effects + word-by-word captions + pop overlays.
// Everything is driven by src/explainer/timeline.json (built by scripts/explainer/build.py).
import React, { useEffect } from "react";
import * as THREE from "three";
import { AbsoluteFill, Audio, Easing, Img, Sequence, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useFrame, useThree } from "@react-three/fiber";
import { EffectComposer, RenderPass, EffectPass, DepthOfFieldEffect, BloomEffect, VignetteEffect, HueSaturationEffect, BrightnessContrastEffect } from "postprocessing";
import { N8AOPostPass } from "n8ao";
import { RoomEnvironment } from "three/examples/jsm/environments/RoomEnvironment.js";
import "@fontsource/montserrat/800.css";
import "@fontsource/montserrat/900.css";
import { Character, Gallon, Expr } from "./characters";
import { Van, Truck } from "./vehicles";
import { Tree, Bush, House, Cloud, Sign, Pole, Lamp, SetPiece } from "./world";

type V3 = [number, number, number];
export type Actor = {
  type: "char" | "van" | "truck" | "tree" | "bush" | "house" | "gallon" | "sign" | "cloud" | "pole" | "lamp";
  pos: V3;
  to?: V3; // moves pos -> to over the shot (eased)
  ease?: "linear" | "inout" | "out";
  rotY?: number;
  expr?: Expr;
  expr2?: Expr; // switch to this expression at exprAt (0..1 of shot)
  exprAt?: number;
  walk?: boolean;
  laugh?: boolean;
  [k: string]: unknown;
};
export type Overlay = {
  type: "badge" | "arrow" | "ha" | "q" | "bigtext" | "speed";
  at?: number; // seconds after shot start
  text?: string;
  color?: string;
  x?: number; // % of width
  y?: number; // % of height
  rot?: number; // arrow direction degrees (0 = down)
};
export type Cam = {
  from: V3;
  to?: V3;
  look: V3;
  lookTo?: V3;
  fov?: number;
  fovTo?: number; // animated zoom
  shake?: number; // impact shake amplitude (m)
  handheld?: number; // gentle handheld drift (default 0.02, 0 = locked off)
  orbit?: number; // degrees to orbit around `look` during the shot
  roll?: number; // dutch angle in degrees
  dof?: boolean | number; // depth of field (default on; number = bokeh strength)
  ease?: "inout" | "linear" | "out";
};
export type Shot = {
  from: number;
  dur: number;
  set: "street" | "alley" | "field" | "none";
  sky?: [string, string];
  cam: Cam;
  punch?: boolean; // quick zoom-in on cut
  trans?: "cut" | "whip" | "flash" | "zoom"; // transition INTO this shot
  actors: Actor[];
  overlays?: Overlay[];
};
export type Word = { f: number; d: number; text: string; color?: string };
export type Timeline = { fps: number; durationInFrames: number; audio?: string; shots: Shot[]; words: Word[] };

const lerp3 = (a: V3, b: V3, t: number): V3 => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];
// smooth pseudo-noise for handheld drift
const wob = (f: number, s: number) => Math.sin(f * 0.031 + s) * 0.6 + Math.sin(f * 0.067 + s * 2.1) * 0.3 + Math.sin(f * 0.13 + s * 3.7) * 0.1;

// ------------------------------------------------------------------ 3D
const camPose = (shot: Shot, t: number, frame: number) => {
  const c = shot.cam;
  const e = c.ease === "linear" ? t : c.ease === "out" ? Easing.out(Easing.cubic)(t) : Easing.inOut(Easing.cubic)(t);
  const p = lerp3(c.from, c.to ?? c.from, e);
  const l = lerp3(c.look, c.lookTo ?? c.look, e);
  if (c.orbit) {
    const a = ((c.orbit * Math.PI) / 180) * (e - 0.5);
    const dx = p[0] - l[0], dz = p[2] - l[2];
    p[0] = l[0] + dx * Math.cos(a) - dz * Math.sin(a);
    p[2] = l[2] + dx * Math.sin(a) + dz * Math.cos(a);
  }
  const hh = c.handheld ?? 0.02;
  p[0] += wob(frame, 1) * hh;
  p[1] += wob(frame, 2) * hh;
  const sh = c.shake ?? 0;
  if (sh) {
    const decay = Math.max(0.25, 1 - t);
    p[0] += Math.sin(frame * 1.7) * sh * decay;
    p[1] += Math.cos(frame * 2.3) * sh * decay;
  }
  const fov = c.fov ?? 40;
  return { p, l, fov: c.fovTo ? fov + (c.fovTo - fov) * e : fov, roll: ((c.roll ?? 0) * Math.PI) / 180 };
};

const CamRig: React.FC<{ shot: Shot; t: number; frame: number }> = ({ shot, t, frame }) => {
  const { camera } = useThree();
  const { p, l, fov, roll } = camPose(shot, t, frame);
  camera.position.set(p[0], p[1], p[2]);
  camera.up.set(Math.sin(roll), Math.cos(roll), 0);
  camera.lookAt(l[0], l[1], l[2]);
  const pc = camera as THREE.PerspectiveCamera;
  if (pc.fov !== fov) {
    pc.fov = fov;
    pc.updateProjectionMatrix();
  }
  return null;
};

/** Image-based lighting: gives paint, chrome and glass real reflections. */
const Env: React.FC = () => {
  const { gl, scene } = useThree();
  useEffect(() => {
    const pm = new THREE.PMREMGenerator(gl);
    const env = pm.fromScene(new RoomEnvironment(), 0.04).texture;
    scene.environment = env;
    scene.environmentIntensity = 0.55;
    return () => {
      env.dispose();
      pm.dispose();
    };
  }, [gl, scene]);
  return null;
};

/** Sky dome: vertical gradient + sun glow, drawn in 3D so post-processing keeps it. */
const SkyDome: React.FC<{ top: string; bottom: string }> = ({ top, bottom }) => {
  const mat = React.useMemo(
    () =>
      new THREE.ShaderMaterial({
        side: THREE.BackSide,
        depthWrite: false,
        fog: false,
        uniforms: {
          top: { value: new THREE.Color(top) },
          bottom: { value: new THREE.Color(bottom) },
          sunDir: { value: new THREE.Vector3(0.45, 0.55, -0.7).normalize() },
        },
        vertexShader: `varying vec3 vDir; void main(){ vDir = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }`,
        fragmentShader: `uniform vec3 top; uniform vec3 bottom; uniform vec3 sunDir; varying vec3 vDir;
          void main(){
            float h = clamp(vDir.y * 1.6 + 0.05, 0.0, 1.0);
            vec3 c = mix(bottom, top, pow(h, 0.8));
            float s = max(dot(normalize(vDir), sunDir), 0.0);
            c += vec3(1.0, 0.95, 0.8) * (pow(s, 600.0) * 1.5 + pow(s, 12.0) * 0.25);
            gl_FragColor = vec4(c, 1.0);
            #include <colorspace_fragment>
          }`,
      }),
    [top, bottom]
  );
  return (
    <mesh material={mat} renderOrder={-1}>
      <sphereGeometry args={[400, 32, 16]} />
    </mesh>
  );
};

const ActorView: React.FC<{ a: Actor; t: number; frame: number }> = ({ a, t, frame }) => {
  const et = a.ease === "linear" ? t : a.ease === "out" ? Easing.out(Easing.cubic)(t) : Easing.inOut(Easing.quad)(t);
  const pos = a.to ? lerp3(a.pos, a.to, et) : a.pos;
  const dist = a.to ? Math.hypot(pos[0] - a.pos[0], pos[2] - a.pos[2]) : 0; // metres rolled -> wheel spin
  const expr = a.expr2 && t >= (a.exprAt ?? 0.5) ? a.expr2 : a.expr;
  const p = a as any;
  switch (a.type) {
    case "char":
      return (
        <Character
          position={pos}
          rotY={a.rotY ?? 0}
          body={p.body}
          shirt={p.shirt}
          outfit={p.outfit}
          hat={p.hat}
          hatColor={p.hatColor}
          logo={p.logo}
          glasses={p.glasses}
          expr={expr}
          hold={p.hold}
          armUp={p.armUp}
          walk={a.walk ? frame * 0.45 : 0}
          bob={a.laugh ? frame * 0.6 : 0}
          blink={!a.laugh && frame % 90 < 3}
          scale={p.scale}
        />
      );
    case "van":
      return <Van position={pos} rotY={a.rotY} color={p.color} dist={dist} label={p.label} labelColor={p.labelColor} plate={p.plate} />;
    case "truck":
      return <Truck position={pos} rotY={a.rotY} cab={p.cab} bed={p.bed} dist={dist} label={p.label} />;
    case "tree":
      return <Tree position={pos} s={p.s} seed={p.seed} kind={p.kind} />;
    case "bush":
      return <Bush position={pos} s={p.s} seed={p.seed} flowers={p.flowers} />;
    case "house":
      return <House position={pos} w={p.w} d={p.d} h={p.h} color={p.color} rotY={a.rotY} seed={p.seed} />;
    case "gallon":
      return <Gallon position={pos} s={p.s} />;
    case "sign":
      return <Sign position={pos} rotY={a.rotY} color={p.color} />;
    case "cloud":
      return <Cloud position={pos} s={p.s} />;
    case "pole":
      return <Pole position={pos} />;
    case "lamp":
      return <Lamp position={pos} rotY={a.rotY} />;
  }
  return null;
};

/** Post-processing built synchronously (useMemo), so it is ready on the very first frame
 *  Remotion renders after a shot mounts. (The @react-three/postprocessing wrapper needs two React
 *  state updates before it draws, which leaves the first frame of every shot blank.)
 *  Chain: render -> ambient occlusion -> depth of field + bloom + grade + vignette. */
const Effects: React.FC<{ shot: Shot; t: number; frame: number }> = ({ shot, t, frame }) => {
  const { gl, scene, camera, size } = useThree();
  const dofOn = shot.cam.dof ?? true;
  const bokeh = typeof dofOn === "number" ? dofOn : 1.6;
  const fx = React.useMemo(() => {
    const composer = new EffectComposer(gl, { frameBufferType: THREE.HalfFloatType, multisampling: 4 });
    composer.addPass(new RenderPass(scene, camera));
    const ao = new N8AOPostPass(scene, camera, size.width, size.height);
    ao.configuration.aoRadius = 1.2;
    ao.configuration.distanceFalloff = 1;
    ao.configuration.intensity = 2.2;
    ao.configuration.halfRes = true;
    ao.setQualityMode("Medium");
    composer.addPass(ao);
    const dof = new DepthOfFieldEffect(camera, { focalLength: 0.06, bokehScale: bokeh, height: 960 });
    dof.target = new THREE.Vector3();
    const effects = [
      ...(dofOn ? [dof] : []),
      new BloomEffect({ intensity: 0.25, luminanceThreshold: 0.95, luminanceSmoothing: 0.2, mipmapBlur: true }),
      new HueSaturationEffect({ saturation: 0.1 }),
      new BrightnessContrastEffect({ brightness: 0.03, contrast: 0.06 }),
      new VignetteEffect({ offset: 0.32, darkness: 0.42 }),
    ];
    composer.addPass(new EffectPass(camera, ...effects));
    composer.setSize(size.width, size.height);
    return { composer, dof };
  }, [gl, scene, camera, size.width, size.height, dofOn, bokeh]);
  useEffect(() => () => fx.composer.dispose(), [fx]);
  const { l } = camPose(shot, t, frame);
  (fx.dof.target as THREE.Vector3).set(l[0], l[1], l[2]);
  // priority 1 => R3F skips its own render; we draw through the composer instead
  useFrame((_, delta) => fx.composer.render(delta), 1);
  return null;
};

const ShotView: React.FC<{ shot: Shot }> = ({ shot }) => {
  const f = useCurrentFrame(); // local to Sequence
  const { width, height } = useVideoConfig();
  const t = Math.min(1, f / Math.max(1, shot.dur - 1));
  const sky = shot.sky ?? ["#4f9fe3", "#d6edf9"];
  const punch = shot.punch || shot.trans === "zoom" ? interpolate(f, [0, 8], [shot.trans === "zoom" ? 1.35 : 1.12, 1], { extrapolateRight: "clamp", easing: Easing.out(Easing.cubic) }) : 1;
  // whip-pan in: slide + horizontal smear for the first frames
  const whip = shot.trans === "whip" ? interpolate(f, [0, 6], [1, 0], { extrapolateRight: "clamp", easing: Easing.out(Easing.cubic) }) : 0;
  const flash = shot.trans === "flash" ? interpolate(f, [0, 5], [1, 0], { extrapolateRight: "clamp" }) : 0;
  const fogCol = sky[1];
  return (
    <AbsoluteFill style={{ background: `radial-gradient(circle at 75% 12%, #fffbe8 0%, rgba(255,251,232,0) 22%), linear-gradient(${sky[0]}, ${sky[1]} 62%)` }}>
      <AbsoluteFill style={{ transform: `scale(${punch}) translateX(${whip * -40}%)`, filter: whip > 0.02 ? `blur(${whip * 18}px)` : undefined }}>
        <ThreeCanvas width={width} height={height} shadows="soft" camera={{ far: 1000, near: 0.1 }} gl={{ antialias: false, preserveDrawingBuffer: true, toneMapping: THREE.ACESFilmicToneMapping, toneMappingExposure: 1.05 }}>
          <fog attach="fog" args={[fogCol, 45, 190]} />
          <SkyDome top={sky[0]} bottom={sky[1]} />
          <Env />
          <CamRig shot={shot} t={t} frame={f} />
          <hemisphereLight intensity={0.9} color="#dff0ff" groundColor="#7c8f5a" />
          <directionalLight
            position={[14, 22, 12]}
            intensity={2.6}
            color="#fff1d6"
            castShadow
            shadow-mapSize={[2048, 2048]}
            shadow-camera-left={-30}
            shadow-camera-right={30}
            shadow-camera-top={30}
            shadow-camera-bottom={-30}
            shadow-camera-far={90}
            shadow-bias={-0.0004}
            shadow-normalBias={0.03}
            shadow-radius={4}
          />
          <directionalLight position={[-10, 8, 14]} intensity={0.5} color="#b8d4ff" />
          <SetPiece set={shot.set} />
          {shot.actors.map((a, i) => (
            <ActorView key={i} a={a} t={t} frame={f} />
          ))}
          <Effects shot={shot} t={t} frame={f} />
        </ThreeCanvas>
      </AbsoluteFill>
      <Img src={staticFile("grain.png")} style={{ position: "absolute", inset: 0, width: "100%", height: "100%", objectFit: "cover", opacity: 0.06, mixBlendMode: "overlay", transform: `translate(${(f * 37) % 50}px, ${(f * 53) % 50}px) scale(1.1)` }} />
      {(shot.overlays ?? []).map((o, i) => (
        <OverlayView key={i} o={o} local={f} />
      ))}
      {flash > 0 && <AbsoluteFill style={{ background: "white", opacity: flash }} />}
    </AbsoluteFill>
  );
};

// ------------------------------------------------------------------ 2D overlays
const pop = (f: number) => interpolate(f, [0, 5, 9], [0, 1.18, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });

const OverlayView: React.FC<{ o: Overlay; local: number }> = ({ o, local }) => {
  const { fps } = useVideoConfig();
  const f = local - Math.round((o.at ?? 0) * fps);
  if (f < 0) return null;
  const x = o.x ?? 50;
  const y = o.y ?? 22;
  const base: React.CSSProperties = { position: "absolute", left: `${x}%`, top: `${y}%`, fontFamily: "Montserrat", fontWeight: 900 };
  if (o.type === "badge") {
    const s = pop(f);
    return (
      <div style={{ ...base, transform: `translate(-50%,-50%) scale(${s}) rotate(-3deg)` }}>
        <div
          style={{
            background: `linear-gradient(${o.color ?? "#e8433a"}, ${shade(o.color ?? "#e8433a")})`,
            color: "white",
            fontSize: 74,
            padding: "14px 48px",
            borderRadius: 999,
            border: "7px solid #1a1a1a",
            boxShadow: "0 10px 0 rgba(0,0,0,0.35)",
            whiteSpace: "nowrap",
            WebkitTextStroke: "3px #1a1a1a",
            paintOrder: "stroke",
          }}
        >
          {o.text}
        </div>
      </div>
    );
  }
  if (o.type === "arrow") {
    const bob = Math.sin(f * 0.35) * 18;
    return (
      <div style={{ ...base, transform: `translate(-50%,-50%) rotate(${o.rot ?? 0}deg) translateY(${bob}px) scale(${pop(f)})` }}>
        <svg width="120" height="150" viewBox="0 0 120 150">
          <path d="M40 0 H80 V80 H115 L60 145 L5 80 H40 Z" fill={o.color ?? "#ffc21a"} stroke="#1a1a1a" strokeWidth="8" strokeLinejoin="round" />
        </svg>
      </div>
    );
  }
  if (o.type === "speed") {
    // anime-style speed lines radiating from the edges
    const lines = Array.from({ length: 36 }, (_, i) => {
      const a = (i / 36) * Math.PI * 2 + ((i * 7) % 5) * 0.03;
      const jitter = ((f * 13 + i * 29) % 17) / 17;
      const r0 = 520 + jitter * 160;
      return { a, r0, w: 6 + ((i * 11) % 7) * 2 };
    });
    return (
      <AbsoluteFill style={{ opacity: 0.55 }}>
        <svg width="100%" height="100%" viewBox="-540 -960 1080 1920">
          {lines.map((l, i) => (
            <path key={i} d={`M ${Math.cos(l.a - 0.012) * 1400} ${Math.sin(l.a - 0.012) * 1400} L ${Math.cos(l.a) * l.r0} ${Math.sin(l.a) * l.r0} L ${Math.cos(l.a + 0.012) * 1400} ${Math.sin(l.a + 0.012) * 1400} Z`} fill="white" />
          ))}
        </svg>
      </AbsoluteFill>
    );
  }
  if (o.type === "ha" || o.type === "q" || o.type === "bigtext") {
    const txt = o.type === "ha" ? "HA HA" : o.type === "q" ? "?" : o.text;
    const wob = o.type === "ha" ? Math.sin(f * 0.8) * 6 : 0;
    return (
      <div
        style={{
          ...base,
          fontSize: o.type === "bigtext" ? 120 : 110,
          color: o.color ?? (o.type === "ha" ? "#ffd23f" : "#ffffff"),
          WebkitTextStroke: "10px #1a1a1a",
          paintOrder: "stroke",
          transform: `translate(-50%,-50%) scale(${pop(f)}) rotate(${-8 + wob}deg)`,
          whiteSpace: "nowrap",
        }}
      >
        {txt}
      </div>
    );
  }
  return null;
};

const shade = (hex: string) => {
  const n = parseInt(hex.slice(1), 16);
  const r = Math.round(((n >> 16) & 255) * 0.72);
  const g = Math.round(((n >> 8) & 255) * 0.72);
  const b = Math.round((n & 255) * 0.72);
  return `rgb(${r},${g},${b})`;
};

// ------------------------------------------------------------------ captions
const Captions: React.FC<{ words: Word[] }> = ({ words }) => {
  const frame = useCurrentFrame();
  // current word = last word that has started and whose hold hasn't expired
  let w: Word | undefined;
  for (const x of words) {
    if (x.f <= frame && frame < x.f + x.d) w = x;
  }
  if (!w) return null;
  const s = interpolate(frame - w.f, [0, 3, 6], [0.8, 1.08, 1], { extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ justifyContent: "flex-start", alignItems: "center" }}>
      <div
        style={{
          marginTop: "122%",
          fontFamily: "Montserrat",
          fontWeight: 900,
          fontSize: 88,
          color: w.color ?? "#ffffff",
          WebkitTextStroke: "14px #111",
          paintOrder: "stroke",
          textShadow: "0 8px 0 rgba(0,0,0,0.45)",
          transform: `scale(${s})`,
          letterSpacing: -1,
          whiteSpace: "nowrap",
        }}
      >
        {w.text}
      </div>
    </AbsoluteFill>
  );
};

// ------------------------------------------------------------------ root
export const Explainer: React.FC<{ timeline: Timeline }> = ({ timeline }) => (
  <AbsoluteFill style={{ background: "#000" }}>
    {timeline.shots.map((s, i) => (
      <Sequence key={i} from={s.from} durationInFrames={s.dur} layout="none">
        <AbsoluteFill>
          <ShotView shot={s} />
        </AbsoluteFill>
      </Sequence>
    ))}
    <Captions words={timeline.words} />
    {timeline.audio && <Audio src={staticFile(timeline.audio)} />}
  </AbsoluteFill>
);
