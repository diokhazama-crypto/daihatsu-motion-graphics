// Cartoon explainer composition: 3D toon shots + word-by-word captions + pop overlays.
// Everything is driven by src/explainer/timeline.json (built by scripts/explainer/build.py).
import React from "react";
import { AbsoluteFill, Audio, Easing, Sequence, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import "@fontsource/montserrat/800.css";
import "@fontsource/montserrat/900.css";
import { Character, Van, Truck, Tree, House, Gallon, Cloud, Road, Sign, Expr } from "./actors";

type V3 = [number, number, number];
export type Actor = {
  type: "char" | "van" | "truck" | "tree" | "house" | "gallon" | "sign" | "cloud";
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
  type: "badge" | "arrow" | "ha" | "q" | "bigtext";
  at?: number; // seconds after shot start
  text?: string;
  color?: string;
  x?: number; // % of width
  y?: number; // % of height
  rot?: number; // arrow direction degrees (0 = down)
};
export type Shot = {
  from: number;
  dur: number;
  set: "street" | "alley" | "field" | "none";
  sky?: [string, string];
  cam: { from: V3; to?: V3; look: V3; lookTo?: V3; fov?: number; shake?: number };
  punch?: boolean; // quick zoom-in on cut
  actors: Actor[];
  overlays?: Overlay[];
};
export type Word = { f: number; d: number; text: string; color?: string };
export type Timeline = { fps: number; durationInFrames: number; audio?: string; shots: Shot[]; words: Word[] };

const lerp3 = (a: V3, b: V3, t: number): V3 => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];

// ------------------------------------------------------------------ 3D
const CamRig: React.FC<{ shot: Shot; t: number; frame: number }> = ({ shot, t, frame }) => {
  const { camera } = useThree();
  const e = Easing.inOut(Easing.cubic)(t);
  const p = lerp3(shot.cam.from, shot.cam.to ?? shot.cam.from, e);
  const l = lerp3(shot.cam.look, shot.cam.lookTo ?? shot.cam.look, e);
  const sh = shot.cam.shake ?? 0;
  if (sh) {
    p[0] += Math.sin(frame * 1.7) * sh;
    p[1] += Math.cos(frame * 2.3) * sh;
  }
  camera.position.set(p[0], p[1], p[2]);
  camera.lookAt(l[0], l[1], l[2]);
  const fov = shot.cam.fov ?? 40;
  // @ts-expect-error perspective camera
  if (camera.fov !== fov) {
    // @ts-expect-error perspective camera
    camera.fov = fov;
    camera.updateProjectionMatrix();
  }
  return null;
};

const SetPiece: React.FC<{ set: Shot["set"] }> = ({ set }) => {
  if (set === "none") return null;
  const trees: V3[] = [];
  // deterministic tree ring
  for (let i = 0; i < 40; i++) {
    const a = i * 2.399;
    const r = 18 + ((i * 37) % 23);
    trees.push([Math.cos(a) * r, 0, Math.sin(a) * r - 8]);
  }
  return (
    <group>
      <mesh rotation={[-Math.PI / 2, 0, 0]} receiveShadow>
        <planeGeometry args={[400, 400]} />
        <meshToonMaterial color={set === "alley" ? "#c9c2b4" : "#6cc04a"} />
      </mesh>
      {set === "street" && <Road z={0} />}
      {set !== "alley" && trees.filter((p) => Math.abs(p[2]) > 5).map((p, i) => <Tree key={i} position={p} s={0.9 + (i % 4) * 0.2} />)}
      {set === "alley" && (
        <group>
          {/* narrow lane (2.5 m) along z, houses both sides */}
          {Array.from({ length: 8 }).map((_, i) => (
            <group key={i}>
              <House position={[-3.3, 0, -i * 4.6]} w={4.4} d={4.1} h={3 + (i % 3) * 0.5} rotY={Math.PI / 2} color={["#efe0c2", "#d9e7d3", "#f0d2c4", "#e2dcef"][i % 4]} />
              <House position={[3.3, 0, -i * 4.6]} w={4.4} d={4.1} h={3.2 + ((i + 1) % 3) * 0.5} rotY={-Math.PI / 2} color={["#f0d2c4", "#efe0c2", "#e2dcef", "#d9e7d3"][i % 4]} />
            </group>
          ))}
          <mesh rotation={[-Math.PI / 2, 0, 0]} position={[0, 0.01, -14]} receiveShadow>
            <planeGeometry args={[2.5, 40]} />
            <meshToonMaterial color="#a9a69e" />
          </mesh>
          {/* main road crossing the alley mouth */}
          <Road z={5.5} width={6} />
          {[-24, -17, 17, 24].map((x) => (
            <Tree key={x} position={[x, 0, 11]} s={1.1} />
          ))}
        </group>
      )}
      {[-30, -8, 15, 34].map((x, i) => (
        <Cloud key={i} position={[x, 22 + (i % 2) * 4, -60]} s={3 + (i % 3)} />
      ))}
    </group>
  );
};

const ActorView: React.FC<{ a: Actor; t: number; frame: number }> = ({ a, t, frame }) => {
  const et = a.ease === "linear" ? t : a.ease === "out" ? Easing.out(Easing.cubic)(t) : Easing.inOut(Easing.quad)(t);
  const pos = a.to ? lerp3(a.pos, a.to, et) : a.pos;
  const moving = !!a.to;
  const spin = moving ? -frame * 0.35 : 0;
  const expr = a.expr2 && t >= (a.exprAt ?? 0.5) ? a.expr2 : a.expr;
  const p = a as any;
  switch (a.type) {
    case "char":
      return (
        <Character
          position={pos}
          rotY={a.rotY ?? 0}
          body={p.body}
          hat={p.hat}
          hatColor={p.hatColor}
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
      return <Van position={pos} rotY={a.rotY} color={p.color} spin={spin} />;
    case "truck":
      return <Truck position={pos} rotY={a.rotY} cab={p.cab} bed={p.bed} spin={spin} />;
    case "tree":
      return <Tree position={pos} s={p.s} />;
    case "house":
      return <House position={pos} w={p.w} d={p.d} h={p.h} color={p.color} rotY={a.rotY} />;
    case "gallon":
      return <Gallon position={pos} s={p.s} />;
    case "sign":
      return <Sign position={pos} rotY={a.rotY} color={p.color} />;
    case "cloud":
      return <Cloud position={pos} s={p.s} />;
  }
  return null;
};

const ShotView: React.FC<{ shot: Shot }> = ({ shot }) => {
  const f = useCurrentFrame(); // local to Sequence
  const { width, height } = useVideoConfig();
  const t = Math.min(1, f / Math.max(1, shot.dur - 1));
  const sky = shot.sky ?? ["#5aa9e6", "#cfe9f7"];
  const punch = shot.punch ? interpolate(f, [0, 7], [1.12, 1], { extrapolateRight: "clamp", easing: Easing.out(Easing.cubic) }) : 1;
  return (
    <AbsoluteFill style={{ background: `linear-gradient(${sky[0]}, ${sky[1]} 60%)` }}>
      <AbsoluteFill style={{ transform: `scale(${punch})` }}>
        <ThreeCanvas width={width} height={height} shadows>
          <CamRig shot={shot} t={t} frame={f} />
          <ambientLight intensity={1.2} color="#dfe8ff" />
          <hemisphereLight intensity={0.6} color="#ffffff" groundColor="#6a7fa6" />
          <directionalLight
            position={[12, 20, 10]}
            intensity={2.2}
            castShadow
            shadow-mapSize={[2048, 2048]}
            shadow-camera-left={-25}
            shadow-camera-right={25}
            shadow-camera-top={25}
            shadow-camera-bottom={-25}
            shadow-bias={-0.0005}
          />
          <SetPiece set={shot.set} />
          {shot.actors.map((a, i) => (
            <ActorView key={i} a={a} t={t} frame={f} />
          ))}
        </ThreeCanvas>
      </AbsoluteFill>
      {(shot.overlays ?? []).map((o, i) => (
        <OverlayView key={i} o={o} local={f} />
      ))}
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
