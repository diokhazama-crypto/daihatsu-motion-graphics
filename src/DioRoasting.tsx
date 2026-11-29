import "@fontsource/anton/400.css";
import "@fontsource/montserrat/500.css";
import "@fontsource/montserrat/700.css";
import "@fontsource/montserrat/800.css";
import React, { useEffect, useState } from "react";
import {
  AbsoluteFill,
  Audio,
  Easing,
  Img,
  OffthreadVideo,
  Sequence,
  continueRender,
  delayRender,
  interpolate,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import roastingJson from "./roasting.json";
import aylaJson from "./ayla.json";
import voDioJson from "./vo_dio.json";
import rig from "./rig.json";

const RIG_K = 0.62; // skala badan rig di layar
const POSES_HANDS = { point: 1, palm: 1, palmup: 1, fist: 1, thumb: 1, ok: 1, relax: 1 };

// Gaya "roasting" ala presenter kartun kanan-bawah: karakter sales Daihatsu lip-sync,
// kedip, goyang & angguk tiap kata; sisipan heboh = potong ke close-up ekspresi.
// Teks 1 kata per layar (tebal miring, putih bergaris hitam).
// Data: scripts/build_roasting.py (suara TTS) / scripts/build_ayla.py (rekaman suara sendiri)

// eslint-disable-next-line @typescript-eslint/no-explicit-any
type RoastData = any;

const makeRoasting = (data: RoastData): React.FC => {
  type Word = { f: number; e: number; cap: string; hl: boolean; react: boolean };
  type Line = { f: number; d: number; kind: string; face: number; text: string; i: number; cap?: string };
  type Shot = { f: number; d: number; clip: string; t: number; label: string; rate?: number };
  const words = data.words as Word[];
  const lines = data.lines as Line[];
  const shots = data.shots as Shot[];
  const talkLines = lines.filter((l) => l.kind === "talk");
  const reacts = lines.filter((l) => l.kind === "react");

  const RED = "#E4002B";
  const NAVY = "#14215A";
  const YELLOW = "#FFD21F";
  const CAP = "Anton, Impact, sans-serif";
  const SANS = "Montserrat, Arial, sans-serif";
  const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
  const outBack = Easing.out(Easing.back(2.2));
  const outCubic = Easing.out(Easing.cubic);

  const useFonts = () => {
    const [h] = useState(() => delayRender("fonts"));
    useEffect(() => {
      Promise.all([
        document.fonts.load("400 100px Anton"),
        document.fonts.load("500 40px Montserrat"),
        document.fonts.load("700 40px Montserrat"),
        document.fonts.load("800 40px Montserrat"),
      ]).then(() => continueRender(h));
    }, [h]);
  };

  // pegas teredam: 0 di t=0, puncak ~1, lalu meredam ke 0
  const kick = (t: number, len = 10) => (t < 0 || t > len * 2 ? 0 : Math.sin((t / len) * Math.PI) * Math.exp(-t / len));

  const reactAt = (f: number) => reacts.find((r) => f >= r.f - 3 && f < r.f + r.d + 12);

  // ------------------------------------------------------------------ latar
  const Placeholder: React.FC<{ s: Shot; i: number }> = ({ s, i }) => {
    const f = useCurrentFrame();
    const hues = [[NAVY, "#2B3F9E"], ["#5A0B16", RED], ["#0F3B4F", "#1E7A8C"], ["#2A2A2A", "#555"]];
    const [a, b] = hues[i % hues.length];
    return (
      <AbsoluteFill style={{ background: `linear-gradient(${160 + i * 23}deg, ${a}, ${b})` }}>
        <AbsoluteFill
          style={{
            backgroundImage: "repeating-linear-gradient(115deg, rgba(255,255,255,0.05) 0 40px, transparent 40px 110px)",
            transform: `translateX(${-f * 2}px) scale(1.4)`,
          }}
        />
        <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", paddingTop: 120 }}>
          <div style={{ fontFamily: SANS, fontWeight: 700, fontSize: 30, letterSpacing: 10, color: "rgba(255,255,255,0.45)" }}>
            B-ROLL · {s.clip}.mp4 @ {s.t}s
          </div>
          <div style={{ fontFamily: CAP, fontSize: 110, color: "rgba(255,255,255,0.22)", marginTop: 10 }}>{s.label}</div>
        </AbsoluteFill>
      </AbsoluteFill>
    );
  };

  const ShotView: React.FC<{ s: Shot; i: number }> = ({ s, i }) => {
    const f = useCurrentFrame();
    const { fps } = useVideoConfig();
    // potongan keras + "punch" zoom kecil seperti video referensi, lalu ken-burns pelan
    const punch = interpolate(f, [0, 7], [0.1, 0], { ...clamp, easing: outCubic });
    const drift = interpolate(f, [0, s.d], [1.04, 1.1], clamp);
    return (
      <AbsoluteFill style={{ transform: `scale(${drift + punch})` }}>
        {data.hasClips ? (
          <OffthreadVideo
            src={staticFile(`clips/${s.clip}.mp4`)}
            startFrom={Math.round(s.t * fps)}
            playbackRate={s.rate ?? 1}
            muted
            style={{ width: "100%", height: "100%", objectFit: "cover" }}
          />
        ) : (
          <Placeholder s={s} i={i} />
        )}
      </AbsoluteFill>
    );
  };

  const Background: React.FC = () => {
    const f = useCurrentFrame();
    const r = reactAt(f);
    let zoom = 1;
    let dim = 0;
    let blur = 0;
    let sx = 0;
    let sy = 0;
    if (r) {
      const k = f - r.f;
      const inn = interpolate(f, [r.f - 3, r.f + 2], [0, 1], clamp);
      const out = interpolate(f, [r.f + r.d + 4, r.f + r.d + 12], [1, 0], clamp);
      const v = Math.min(inn, out);
      zoom = 1 + 0.18 * v;
      dim = 0.45 * v;
      blur = 7 * v;
      const shake = Math.exp(-Math.max(0, k) / 6) * 22 * v;
      sx = Math.sin(k * 2.7) * shake;
      sy = Math.cos(k * 3.3) * shake;
    }
    return (
      <AbsoluteFill style={{ transform: `translate(${sx}px, ${sy}px) scale(${zoom})`, filter: blur ? `blur(${blur}px)` : undefined }}>
        {shots.map((s, i) => (
          <Sequence key={i} from={s.f} durationInFrames={s.d}>
            <ShotView s={s} i={i} />
          </Sequence>
        ))}
        <AbsoluteFill style={{ background: `rgba(0,0,0,${dim})` }} />
      </AbsoluteFill>
    );
  };

  // garis kecepatan / burst saat sisipan heboh
  const Burst: React.FC = () => {
    const f = useCurrentFrame();
    const r = reactAt(f);
    if (!r) return null;
    const v = Math.min(interpolate(f, [r.f - 3, r.f + 3], [0, 1], clamp), interpolate(f, [r.f + r.d + 2, r.f + r.d + 12], [1, 0], clamp));
    const colors: Record<number, string> = { 1: "255,210,31", 3: "255,210,31", 5: "228,0,43", 6: "120,190,255", 2: "255,255,255", 7: "255,255,255" };
    const c = colors[r.face] ?? "255,255,255";
    return (
      <AbsoluteFill
        style={{
          opacity: v * 0.55,
          backgroundImage: `repeating-conic-gradient(from ${f * 4}deg at 50% 68%, rgba(${c},0.9) 0deg 4deg, transparent 4deg 14deg)`,
          maskImage: "radial-gradient(circle at 50% 68%, transparent 22%, black 60%)",
          WebkitMaskImage: "radial-gradient(circle at 50% 68%, transparent 22%, black 60%)",
        }}
      />
    );
  };

  // ------------------------------------------------------------------ rig lengan
  // sudut: derajat searah jarum jam dari arah "ke bawah" (0 = lengan menggantung, + = ke kiri layar)
  type ArmPose = { a1: number; aF: number; hand: string; bend: number; handPrev?: string; mix?: number };
  const REST_A: ArmPose = { a1: 10, aF: 6, hand: "relax", bend: 0 };
  const REST_B: ArmPose = { a1: -10, aF: -6, hand: "relax", bend: 0 };
  const POSES: Record<string, { A: ArmPose; B: ArmPose }> = {
    rest: { A: REST_A, B: REST_B },
    // aturan: |bend| pergelangan <= 12 derajat (telapak lurus dgn lengan bawah), tekukan siku <= ~105 derajat
    point: { A: { a1: 42, aF: 162, hand: "point", bend: 12 }, B: REST_B },
    pointUp: { A: { a1: 46, aF: 170, hand: "point", bend: 12 }, B: REST_B },
    palms: { A: { a1: 58, aF: 160, hand: "palm", bend: -8 }, B: { a1: -26, aF: -146, hand: "palm", bend: 10 } },
    explain: { A: { a1: 50, aF: 154, hand: "palmup", bend: 10 }, B: REST_B },
    open: { A: { a1: 50, aF: 154, hand: "palmup", bend: 10 }, B: { a1: -30, aF: -136, hand: "palmup", bend: -10 } },
    thumb: { A: REST_A, B: { a1: -50, aF: -152, hand: "thumb", bend: -8 } },
    ok: { A: REST_A, B: { a1: -50, aF: -152, hand: "ok", bend: -8 } },
    fist: { A: REST_A, B: { a1: -50, aF: -152, hand: "fist", bend: -8 } },
  };
  const CYCLE = ["point", "explain", "palms", "open", "thumb", "point", "ok"];
  const poseName = (l: Line | undefined, i: number) => (l ? (l as Line & { pose?: string }).pose ?? CYCLE[i % CYCLE.length] : "rest");

  const ang = (v: [number, number]) => (Math.atan2(-v[0], v[1]) * 180) / Math.PI;
  const rot = (v: [number, number], d: number): [number, number] => {
    const r = (d * Math.PI) / 180;
    return [v[0] * Math.cos(r) - v[1] * Math.sin(r), v[0] * Math.sin(r) + v[1] * Math.cos(r)];
  };

  const armPoseAt = (f: number, side: "A" | "B"): ArmPose => {
    const idx = talkLines.findIndex((l, i) => f >= l.f - 8 && (i === talkLines.length - 1 || f < talkLines[i + 1].f - 8));
    const cur = POSES[poseName(talkLines[idx], idx)] ?? POSES.rest;
    const prev = POSES[idx <= 0 ? "rest" : poseName(talkLines[idx - 1], idx - 1)] ?? POSES.rest;
    const t0 = idx < 0 ? 0 : talkLines[idx].f - 8;
    // gerak antar-pose: percepat lalu melambat dengan sedikit lontaran (follow-through) seperti tangan asli
    const k = idx < 0 ? 1 : interpolate(f, [t0, t0 + 12], [0, 1], { ...clamp, easing: Easing.bezier(0.45, 0, 0.25, 1.16) });
    const kh = idx < 0 ? 1 : f >= t0 + 5 ? 1 : 0; // telapak berganti saat lengan bergerak paling cepat (tertutup gerakan)
    const a = prev[side];
    const b = cur[side];
    const p: ArmPose = {
      a1: a.a1 + (b.a1 - a.a1) * k,
      aF: a.aF + (b.aF - a.aF) * k,
      bend: a.bend + (b.bend - a.bend) * k,
      hand: b.hand,
      handPrev: a.hand,
      mix: kh,
    };
    // gerak siku & pergelangan mengikuti kata (lebih kuat di kata penting) + ayunan pelan
    const dir = side === "A" ? 1 : -1;
    const active = b.hand !== "relax";
    let beat = 0;
    for (const w of words) {
      if (w.react || w.f > f || f - w.f > 24) continue;
      beat += kick(f - w.f, 5) * (w.hl ? 1.5 : 0.8);
    }
    const idle = Math.sin((f / 30) * 2 * Math.PI * 0.35 + (side === "A" ? 0 : 1.7));
    if (active) {
      p.aF += dir * (beat * 7 + idle * 3);
      p.a1 += dir * (beat * 2.5 + idle * 1.2);
      p.bend += dir * (beat * 7 + idle * 2.5);
    }
    p.bend = Math.max(-16, Math.min(16, p.bend)); // pergelangan tidak pernah menekuk berlebihan
    return p;
  };

  // tabung kulit berujung bulat, lebar mengecil; shading: tepi gelap -> tengah terang + kilap lembut
  const ArmTube: React.FC<{ id: string; pts: [number, number][]; ws: number[] }> = ({ id, pts, ws }) => {
    const shape = (k: number, dx = 0, dy = 0) => {
      const out: React.ReactNode[] = [];
      for (let i = 0; i < pts.length - 1; i++) {
        const [ax, ay] = pts[i];
        const [bx, by] = pts[i + 1];
        const L = Math.hypot(bx - ax, by - ay) || 1;
        const nx = -(by - ay) / L;
        const ny = (bx - ax) / L;
        const wa = (ws[i] * k) / 2;
        const wb = (ws[i + 1] * k) / 2;
        out.push(
          <polygon
            key={`s${i}`}
            points={`${ax + nx * wa + dx},${ay + ny * wa + dy} ${bx + nx * wb + dx},${by + ny * wb + dy} ${bx - nx * wb + dx},${by - ny * wb + dy} ${ax - nx * wa + dx},${ay - ny * wa + dy}`}
          />,
        );
      }
      pts.forEach(([x, y], i) => out.push(<circle key={`c${i}`} cx={x + dx} cy={y + dy} r={(ws[i] * k) / 2} />));
      return out;
    };
    // arah cahaya dari kiri-atas -> kilap sedikit ke kiri
    return (
      <svg width={rig.body.w} height={rig.body.h} style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }}>
        <defs>
          <clipPath id={`tube${id}`}>{shape(1)}</clipPath>
          <filter id={`b1${id}`} x="-50%" y="-50%" width="200%" height="200%">
            <feGaussianBlur stdDeviation={7} />
          </filter>
          <filter id={`b2${id}`} x="-50%" y="-50%" width="200%" height="200%">
            <feGaussianBlur stdDeviation={9} />
          </filter>
        </defs>
        <g fill="rgb(232,152,108)">{shape(1)}</g>
        <g clipPath={`url(#tube${id})`}>
          <g fill="rgb(250,180,140)" filter={`url(#b1${id})`}>{shape(0.72)}</g>
          <g fill="rgb(255,203,170)" opacity={0.85} filter={`url(#b2${id})`}>{shape(0.32, -5, -2)}</g>
        </g>
      </svg>
    );
  };

  const RigArm: React.FC<{ side: "A" | "B"; f: number; layer: "back" | "front" }> = ({ side, f, layer }) => {
    const p = armPoseAt(f, side);
    const up = rig.parts[`upper${side}` as "upperA"];
    const fo = rig.parts[`fore${side}` as "foreA"];
    const S = side === "A" ? rig.shoulderA : rig.shoulderB;
    const AX = rig.armSX;
    const AY = rig.armSY;
    const vU: [number, number] = [(up.end[0] - up.pivot[0]) * AX, (up.end[1] - up.pivot[1]) * AY];
    const r1 = p.a1 - ang(vU);
    const dU = rot(vU, r1);
    const E: [number, number] = [S[0] + dU[0], S[1] + dU[1]];
    const sF = (fo as { scale?: number }).scale ?? 1;
    const vF: [number, number] = [(fo.end[0] - fo.pivot[0]) * sF * AX, (fo.end[1] - fo.pivot[1]) * sF * AY];
    const r2 = p.aF - ang(vF);
    const dF = rot(vF, r2);
    const Wp: [number, number] = [E[0] + dF[0], E[1] + dF[1]];
    // kulit lengan = satu tabung utuh (bahu -> siku -> pergelangan): siku tanpa sambungan
    const uLen = Math.hypot(dU[0], dU[1]);
    const P0: [number, number] = [S[0] + (dU[0] / uLen) * uLen * 0.42, S[1] + (dU[1] / uLen) * uLen * 0.42];
    const fLen = Math.hypot(dF[0], dF[1]);
    const Wx: [number, number] = [Wp[0] + (dF[0] / fLen) * 10, Wp[1] + (dF[1] / fLen) * 10];
    const wU = 120 * AX;
    const wE = 112 * AX;
    const wW = (fo as { wristW?: number }).wristW ?? 58;
    void sF;
    // ---- bendy bone: tekstur lengan utuh dibengkokkan per irisan (siku melengkung mulus)
    const bendy = (() => {
      const am = rig.parts[`arm${side}` as "armA"];
      const th1 = p.a1;
      let th2 = p.aF;
      while (th2 - th1 > 180) th2 -= 360;
      while (th2 - th1 < -180) th2 += 360;
      const bw = am.elbowW * 0.8; // panjang daerah lengkung siku
      const smooth = (x: number) => (x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x));
      const angAt = (y: number) => th1 + (th2 - th1) * smooth((y - (am.elbow - bw)) / (2 * bw));
      const dir = (a: number): [number, number] => [-Math.sin((a * Math.PI) / 180), Math.cos((a * Math.PI) / 180)];
      const d1 = dir(th1);
      let x = S[0] + d1[0] * am.start;
      let y0 = S[1] + d1[1] * am.start;
      const STEP = 2;
      const slices: React.ReactNode[] = [];
      let wrist: [number, number] = [x, y0];
      let elbowPos: [number, number] = [x, y0];
      for (let y = 0; y < am.h; y += STEP) {
        const a = angAt(y + STEP / 2);
        const dd = dir(a);
        const cx = x + dd[0] * (STEP / 2);
        const cy = y0 + dd[1] * (STEP / 2);
        const hh = STEP * 3;
        slices.push(
          <div
            key={`sl${side}${y}`}
            style={{
              position: "absolute",
              left: cx - am.w / 2,
              top: cy - hh / 2,
              width: am.w,
              height: hh,
              overflow: "hidden",
              transform: `rotate(${a}deg)`,
              transformOrigin: "50% 50%",
            }}
          >
            <Img src={staticFile(`rig/arm${side}.png`)} style={{ position: "absolute", left: 0, top: -(y + STEP / 2 - hh / 2), width: am.w, height: am.h }} />
          </div>,
        );
        if (y <= am.wrist && am.wrist < y + STEP) wrist = [x + dd[0] * (am.wrist - y), y0 + dd[1] * (am.wrist - y)];
        if (y <= am.elbow && am.elbow < y + STEP) elbowPos = [x + dd[0] * (am.elbow - y), y0 + dd[1] * (am.elbow - y)];
        x += dd[0] * STEP;
        y0 += dd[1] * STEP;
      }
      // bayangan lipatan di bagian dalam siku (makin menekuk makin terlihat)
      const delta = th2 - th1;
      const aE = (th1 + th2) / 2;
      const rE = (aE * Math.PI) / 180;
      const sgn = Math.sign(delta) || 1;
      const nIn: [number, number] = [Math.cos(rE) * sgn, Math.sin(rE) * sgn];
      const amt = Math.min(1, Math.abs(delta) / 110);
      const cw = am.elbowW;
      const crease = (
        <div
          key={`cr${side}`}
          style={{
            position: "absolute",
            left: elbowPos[0] + nIn[0] * cw * 0.3 - cw * 0.45,
            top: elbowPos[1] + nIn[1] * cw * 0.3 - cw * 0.16,
            width: cw * 0.9,
            height: cw * 0.32,
            borderRadius: "50%",
            transform: `rotate(${aE + 90}deg)`,
            background: "radial-gradient(ellipse at center, rgba(160,80,50,0.55) 0%, rgba(160,80,50,0) 70%)",
            opacity: amt * 0.5,
            filter: "blur(3px)",
          }}
        />
      );
      return { slices, wrist, foreAng: th2, crease };
    })();
    const hands = rig.hands as Record<string, { w: number; h: number; wrist: number[]; stub: string; scale: number }>;
    const names = Object.keys(POSES_HANDS);
    const part = (src: string, w: number, h: number, pv: number[], at: number[], deg: number, sx = 1, sy = sx, show: boolean | number = true) => (
      <Img
        key={src}
        src={staticFile(`rig/${src}.png`)}
        style={{
          position: "absolute",
          width: w,
          height: h,
          left: at[0] - pv[0],
          top: at[1] - pv[1],
          transformOrigin: `${pv[0]}px ${pv[1]}px`,
          transform: `rotate(${deg}deg) scale(${sx}, ${sy})`,
          opacity: typeof show === "number" ? show : show ? 1 : 0,
        }}
      />
    );
    return (
      <>
        {/* belakang badan: kulit lengan atas (tidak "tembus" badan)
            depan badan: lengan baju (ikut berputar, menggantikan lengan baju bawaan) -> lengan bawah -> telapak */}
        {/* belakang badan: kulit lengan (pangkal di dalam lengan baju) -> lengan baju; depan: telapak */}
        {layer === "back" && (
          // garis tepi lembut warna kulit gelap (seperti tepi telapak) + menghaluskan tepi irisan
          <div style={{ position: "absolute", left: 0, top: 0, width: rig.body.w, height: rig.body.h, filter: "drop-shadow(0 0 1.2px rgba(175,100,70,0.75))" }}>
            {bendy.slices}
          </div>
        )}
        {layer === "back" && bendy.crease}
        {/* lengan baju ikut ~93% putaran lengan (sedikit tertinggal, terasa seperti kain) */}
        {layer === "back" && part(`sleeve${side}`, up.w, up.h, up.pivot, S, r1 - p.a1 * 0.07, AX, AY)}
        {layer === "front" && names.map((hn) => {
          const h = hands[`${hn}_${side}`];
          const natural = p.aF + 180 - (h.stub === "up" ? 180 : 0);
          const m = p.mix ?? 1;
          const op = hn === p.hand && hn === p.handPrev ? 1 : hn === p.hand ? m : hn === p.handPrev ? 1 - m : 0;
          return part(`hand_${hn}_${side}`, h.w, h.h, h.wrist, bendy.wrist, natural + p.bend, h.scale, h.scale, op);
        })}
      </>
    );
  };

  // ------------------------------------------------------------------ karakter
  const OPEN = [0, 0.35, 0.65, 1, 0.7, 0.55, 0];
  const SPR = 886; // ukuran sprite (px)

  const Avatar: React.FC = () => {
    const f = useCurrentFrame();
    const { fps } = useVideoConfig();
    const t = f / fps;
    const ch = data.mouth[Math.min(f, data.mouth.length - 1)] ?? "0";
    const blink = ch >= "a";
    const mouth = blink ? ch.charCodeAt(0) - 97 : Number(ch);
    const r = reactAt(f);

    // buka mulut rata-rata (untuk ayunan badan saat bicara)
    let open = 0;
    for (let k = 0; k < 6; k++) {
      const c = data.mouth[Math.max(0, f - k)] ?? "0";
      open += OPEN[c >= "a" ? c.charCodeAt(0) - 97 : Number(c)] / 6;
    }

    // condong per kalimat (ganti "pose" seperti presenter referensi)
    const idx = talkLines.findIndex((l, i) => f >= l.f && (i === talkLines.length - 1 || f < talkLines[i + 1].f));
    const leanOf = (i: number) => (i < 0 ? 0 : [-2.6, 1.8, -1.2, 2.6, 0.4][talkLines[i].i % 5]);
    const lean =
      idx < 0
        ? 0
        : interpolate(f, [talkLines[idx].f - 4, talkLines[idx].f + 8], [leanOf(idx - 1), leanOf(idx)], { ...clamp, easing: Easing.inOut(Easing.cubic) });

    // angguk & dorong tiap kata, lebih kuat di kata penting
    let nod = 0;
    let pop = 0;
    for (const w of words) {
      if (w.react || w.f > f || f - w.f > 24) continue;
      nod += kick(f - w.f, 5) * (w.hl ? 1.8 : 1);
      if (w.hl) pop += kick(f - w.f, 6);
    }

    const sway = 1.5 * Math.sin(t * 2 * Math.PI * 0.32) + 0.7 * Math.sin(t * 2 * Math.PI * 0.77 + 1.3);
    // motion "awal" = gerak versi pertama (angguk/goyang tiap kata, condong per kalimat, napas); lainnya = badan diam
    const lively = data.motion === "awal";
    const breathe = lively ? 1 + 0.008 * Math.sin(t * 2 * Math.PI * 0.4) : 1;
    const enter = interpolate(f, [0, 16], [700, 0], { ...clamp, easing: outBack });

    const ty = lively ? enter - open * 10 - nod * 14 : enter;
    const bodyRot = lively ? sway + lean - nod * 2.2 : 0;
    const bodySc = lively ? 1.02 + pop * 0.045 : 1.02;

    // reaksi close-up
    let faceV = 0;
    let faceScale = 1;
    let faceRot = 0;
    if (r) {
      const k = f - r.f;
      faceV = f >= r.f - 1 && f < r.f + r.d + 10 ? 1 : 0; // potong keras, seperti referensi
      faceScale = interpolate(k, [-3, 4], [0.7, 1], { ...clamp, easing: outBack }) * (lively ? 1 + 0.02 * Math.sin(k * 0.5) : 1);
      faceRot = lively ? Math.sin(k * 1.9) * 5 * Math.exp(-Math.max(0, k) / 5) + ([5, 6].includes(r.face) ? Math.sin(k * 3) * 1.2 : 0) : 0;
    }

    const layer: React.CSSProperties = { position: "absolute", left: 0, top: 0, width: SPR, height: SPR };
    return (
      <>
        {data.character === "sprite" ? (
          <>
        {/* versi karakter foto (tanpa tangan): sprite mulut/kedip, badan diam */}
        <div
          style={{
            position: "absolute",
            width: SPR,
            height: SPR,
            left: 1080 - SPR + 150,
            top: 1920 - SPR + 20,
            transform: `translateY(${ty}px) rotate(${bodyRot}deg) scale(${bodySc * breathe}, ${bodySc})`,
            transformOrigin: "50% 100%",
            opacity: 1 - faceV,
            filter: "drop-shadow(0 12px 24px rgba(0,0,0,0.45))",
          }}
        >
          {[0, 1, 2, 3, 4, 5, 6].map((m) => (
            <React.Fragment key={m}>
              <Img src={staticFile(`avatar/talk_${m}.png`)} style={{ ...layer, opacity: !blink && m === mouth ? 1 : 0 }} />
              <Img src={staticFile(`avatar/blink_${m}.png`)} style={{ ...layer, opacity: blink && m === mouth ? 1 : 0 }} />
            </React.Fragment>
          ))}
        </div>
          </>
        ) : (
          <>
        {/* badan + lengan rig (badan diam; bahu/siku/pergelangan bergerak) */}
        <div
          style={{
            position: "absolute",
            width: rig.body.w,
            height: rig.body.h,
            left: 545 - (rig.body.w / 2) * RIG_K,
            top: 1920 - rig.body.h * RIG_K + 70,
            transformOrigin: "0 0",
            transform: `translateY(${ty}px) scale(${RIG_K})`,
            opacity: 1 - faceV,
            filter: "drop-shadow(0 12px 24px rgba(0,0,0,0.45))",
          }}
        >
          <RigArm side="A" f={f} layer="back" />
          <RigArm side="B" f={f} layer="back" />
          <Img src={staticFile("rig/body.png")} style={{ position: "absolute", left: 0, top: 0 }} />
          {[0, 1, 2, 3, 4, 5, 6].map((m) => (
            <Img key={m} src={staticFile(`rig/mouth_${m}.png`)} style={{ position: "absolute", left: rig.face.mouth[0], top: rig.face.mouth[1], opacity: m === mouth ? 1 : 0 }} />
          ))}
          <Img src={staticFile("rig/eyes_closed.png")} style={{ position: "absolute", left: rig.face.eyes[0], top: rig.face.eyes[1], opacity: blink ? 1 : 0 }} />
          <RigArm side="A" f={f} layer="front" />
          <RigArm side="B" f={f} layer="front" />
        </div>
          </>
        )}
        {/* close-up ekspresi */}
        <div
          style={{
            position: "absolute",
            width: SPR,
            height: SPR,
            left: (1080 - SPR) / 2 + 20,
            top: 1920 - SPR + 10,
            transformOrigin: "50% 100%",
            transform: `rotate(${faceRot}deg) scale(${faceScale * 1.12})`,
            opacity: faceV,
            filter: "drop-shadow(0 16px 30px rgba(0,0,0,0.55))",
          }}
        >
          {[0, 1, 2, 3, 4, 5, 6, 7].map((k) => (
            <Img key={k} src={staticFile(`avatar/face_${k}.png`)} style={{ ...layer, opacity: r && r.face === k ? 1 : 0 }} />
          ))}
        </div>
      </>
    );
  };

  // ------------------------------------------------------------------ teks
  const capStyle = (size: number, color: string): React.CSSProperties => ({
    fontFamily: CAP,
    fontSize: size,
    color,
    WebkitTextStroke: `${Math.round(size * 0.11)}px #000`,
    paintOrder: "stroke fill",
    textShadow: "0 8px 0 rgba(0,0,0,0.85), 0 14px 30px rgba(0,0,0,0.5)",
    letterSpacing: 2,
    whiteSpace: "nowrap",
    lineHeight: 1,
  });

  const Caption: React.FC = () => {
    const f = useCurrentFrame();
    let cur: Word | undefined;
    for (let i = 0; i < words.length; i++) {
      const w = words[i];
      if (w.react) continue;
      const next = words[i + 1];
      const until = Math.min(next ? next.f : w.e + 8, w.e + 8);
      if (f >= w.f && f < until) cur = w;
    }
    if (!cur || reactAt(f) || (data.cta.comment && f >= data.cta.follow)) return null;
    const k = f - cur.f;
    const s = interpolate(k, [0, 4], [1.35, 1], { ...clamp, easing: outCubic });
    const len = cur.cap.length;
    const size = Math.min(140, 960 / (len * 0.5));
    const y = f < data.card.e + 6 ? 760 : f >= data.cta.f ? 800 : (data.capY ?? 330);
    return (
      <AbsoluteFill style={{ alignItems: "center", top: y, height: 220 }}>
        <div style={{ ...capStyle(size, cur.hl ? YELLOW : "#fff"), transform: `skewX(-10deg) scale(${s}) rotate(${cur.hl ? -3 : 0}deg)` }}>{cur.cap}</div>
      </AbsoluteFill>
    );
  };

  const ReactCaption: React.FC = () => {
    const f = useCurrentFrame();
    const r = reactAt(f);
    if (!r) return null;
    const k = f - r.f;
    const s = interpolate(k, [-3, 5], [2.4, 1], { ...clamp, easing: outBack });
    const o = interpolate(f, [r.f + r.d + 6, r.f + r.d + 12], [1, 0], clamp);
    const col = [5].includes(r.face) ? RED : YELLOW;
    return (
      <AbsoluteFill style={{ alignItems: "center", top: 430 }}>
        <div style={{ ...capStyle(210, col), opacity: o, transform: `skewX(-10deg) rotate(${-6 + Math.sin(k * 0.4) * 1.5}deg) scale(${s})` }}>
          {r.cap}
        </div>
      </AbsoluteFill>
    );
  };

  // komentar penonton (pembuka)
  const Card: React.FC = () => {
    const f = useCurrentFrame();
    const c = data.card;
    if (f > c.e + 14) return null;
    const inn = interpolate(f, [c.f - 8, c.f + 6], [0, 1], { ...clamp, easing: outBack });
    const out = interpolate(f, [c.e, c.e + 12], [1, 0], { ...clamp, easing: Easing.in(Easing.cubic) });
    return (
      <div
        style={{
          position: "absolute",
          left: 56,
          top: 170,
          width: 760,
          transformOrigin: "0 0",
          transform: `scale(${inn * (0.6 + 0.4 * out)}) rotate(${(1 - out) * -8}deg)`,
          opacity: out,
          background: "#fff",
          borderRadius: 22,
          padding: "26px 32px 30px",
          boxShadow: "0 18px 50px rgba(0,0,0,0.4)",
        }}
      >
        <div style={{ display: "flex", alignItems: "center", gap: 14, marginBottom: 12 }}>
          <div style={{ width: 52, height: 52, borderRadius: 26, background: "linear-gradient(135deg,#9AA6C8,#5B6A9A)" }} />
          <div style={{ fontFamily: SANS, fontWeight: 700, fontSize: 28, color: "#888" }}>Balas komentar {c.user}</div>
        </div>
        <div style={{ fontFamily: SANS, fontWeight: 500, fontSize: 42, color: "#161823", lineHeight: 1.3 }}>{c.text}</div>
      </div>
    );
  };

  // promo + kontak + follow
  const Cta: React.FC = () => {
    const f = useCurrentFrame();
    const c = data.cta;
    if (f < c.f - 6) return null;
    const k = f - c.f;
    const inn = interpolate(k, [-6, 10], [0, 1], { ...clamp, easing: outBack });
    const line = (d: number) => interpolate(k, [d, d + 10], [0, 1], { ...clamp, easing: outCubic });
    const fk = f - c.follow;
    const fv = interpolate(fk, [0, 10], [0, 1], { ...clamp, easing: outBack });
    const tap = fk > 22 ? 1 : 0;
    const press = kick(fk - 22, 4);
    return (
      <>
        <div
          style={{
            position: "absolute",
            left: 60,
            right: 60,
            top: 150,
            transform: `translateY(${(1 - inn) * -420}px) rotate(${(1 - inn) * -6}deg)`,
            borderRadius: 30,
            overflow: "hidden",
            boxShadow: "0 24px 60px rgba(0,0,0,0.5)",
          }}
        >
          <div style={{ background: RED, padding: "26px 0", textAlign: "center" }}>
            <div style={{ ...capStyle(56, "#fff"), WebkitTextStroke: "0px", textShadow: "0 4px 0 rgba(0,0,0,0.35)", transform: "skewX(-8deg)" }}>
              {c.promo}
            </div>
          </div>
          <div style={{ background: "#fff", padding: "30px 40px 34px", textAlign: "center" }}>
            <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: 40, color: NAVY, letterSpacing: 6, opacity: line(6) }}>CHAT SEKARANG</div>
            <div style={{ fontFamily: CAP, fontSize: 108, color: NAVY, marginTop: 8, opacity: line(10), transform: `translateY(${(1 - line(10)) * 20}px)` }}>
              {c.name}
            </div>
            <div
              style={{
                display: "inline-flex",
                alignItems: "center",
                gap: 18,
                marginTop: 14,
                background: "#25D366",
                borderRadius: 60,
                padding: "14px 38px",
                opacity: line(16),
                transform: `scale(${0.8 + 0.2 * line(16) + 0.04 * Math.sin(k * 0.25)})`,
              }}
            >
              <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: 30, color: "#25D366", background: "#fff", borderRadius: 30, width: 54, height: 54, display: "flex", alignItems: "center", justifyContent: "center" }}>WA</div>
              <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: 60, color: "#fff" }}>{c.phone}</div>
            </div>
            <div style={{ fontFamily: SANS, fontWeight: 500, fontSize: 24, color: "#888", marginTop: 16, opacity: line(20) }}>{c.fine}</div>
          </div>
        </div>
        {fk >= 0 && c.comment && (
          <div style={{ position: "absolute", left: 60, right: 60, top: 800, transform: `scale(${fv})`, transformOrigin: "20% 50%" }}>
            <div style={{ display: "flex", alignItems: "center", gap: 18, background: "#fff", borderRadius: 60, padding: "18px 22px 18px 36px", boxShadow: "0 16px 40px rgba(0,0,0,0.45)" }}>
              <div style={{ flex: 1, fontFamily: SANS, fontWeight: 700, fontSize: 50, color: "#161823" }}>
                {c.comment.slice(0, Math.max(0, Math.floor((fk - 8) / 4)))}
                <span style={{ opacity: Math.floor(fk / 8) % 2 ? 0 : 1, color: "#FE2C55" }}>|</span>
              </div>
              <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: 34, color: "#fff", background: "#FE2C55", borderRadius: 40, padding: "14px 30px", transform: `scale(${1 + kick(fk - 8 - c.comment.length * 4 - 6, 4) * 0.25})` }}>
                KIRIM
              </div>
            </div>
            <div style={{ fontFamily: SANS, fontWeight: 700, fontSize: 32, color: "#fff", marginTop: 18, marginLeft: 20, textShadow: "0 3px 8px rgba(0,0,0,0.8)" }}>Ketik "{c.comment}" di komentar ya!</div>
          </div>
        )}
        {fk >= 0 && !c.comment && (
          <div style={{ position: "absolute", left: 90, top: 1130, transform: `scale(${fv * (1 - press * 0.12)})`, transformOrigin: "50% 50%" }}>
            <div
              style={{
                display: "flex",
                alignItems: "center",
                gap: 16,
                background: tap ? "#3A3B45" : "#FE2C55",
                borderRadius: 18,
                padding: "22px 44px",
                boxShadow: "0 12px 0 rgba(0,0,0,0.35)",
              }}
            >
              <div style={{ fontFamily: SANS, fontWeight: 800, fontSize: 52, color: "#fff" }}>{tap ? "✓ Diikuti" : "+ FOLLOW"}</div>
            </div>
            <div style={{ fontFamily: SANS, fontWeight: 700, fontSize: 34, color: "#fff", marginTop: 22, textShadow: "0 3px 8px rgba(0,0,0,0.8)" }}>{c.handle}</div>
            {/* jari menekan */}
            <div
              style={{
                position: "absolute",
                left: 250,
                top: interpolate(fk, [8, 20, 22, 30], [220, 60, 50, 90], clamp),
                width: 64,
                height: 64,
                borderRadius: 32,
                background: "rgba(255,255,255,0.9)",
                border: "6px solid rgba(0,0,0,0.25)",
                opacity: interpolate(fk, [8, 14, 34, 40], [0, 1, 1, 0], clamp),
                transform: `scale(${1 - press * 0.3})`,
              }}
            />
          </div>
        )}
      </>
    );
  };

  const Vignette: React.FC = () => (
    <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 45%, transparent 55%, rgba(0,0,0,0.45) 100%)", pointerEvents: "none" }} />
  );

  const Main: React.FC = () => {
    useFonts();
    return (
      <AbsoluteFill style={{ backgroundColor: "#000" }}>
        <Background />
        <Vignette />
        <Burst />
        <Card />
        <Cta />
        <Avatar />
        <Caption />
        <ReactCaption />
        <Audio src={staticFile(data.audio)} />
        {data.music && <Audio src={staticFile(data.music)} volume={0.1} loop />}
      </AbsoluteFill>
    );
  };
  return Main;
};

export const DioRoasting = makeRoasting(roastingJson);
export const DioAyla = makeRoasting(aylaJson);
export const DioVO = makeRoasting(voDioJson);
