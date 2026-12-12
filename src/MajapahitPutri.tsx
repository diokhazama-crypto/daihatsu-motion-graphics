import React from "react";
import { AbsoluteFill, Img, Easing, interpolate, random, staticFile, useCurrentFrame, useVideoConfig } from "remotion";

const CHAR_W = 980;
const CHAR_H = 1960;
const NECK_Y = 590; // batas kepala/badan di gambar karakter (px)
const DISP_W = 840; // lebar karakter di layar
const K = DISP_W / CHAR_W;

const smooth = (t: number) => t * t * (3 - 2 * t);

export const MajapahitPutri: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const t = frame / fps;
  const T = durationInFrames / fps;

  // kamera: dorong pelan + parallax
  const prog = interpolate(frame, [0, durationInFrames], [0, 1], { easing: Easing.inOut(Easing.sin) });
  const camScale = 1.02 + prog * 0.07;
  const bgX = -14 + prog * 28;
  const bgY = 6 - prog * 10;
  const fgX = 6 - prog * 12;

  // napas & gerak kepala
  const breath = Math.sin((t / 3.4) * Math.PI * 2);
  const breathY = 1 + breath * 0.0055;
  const bodySway = Math.sin((t / 6.5) * Math.PI * 2) * 3;
  const turn = smooth(Math.min(1, Math.max(0, (t - 3) / 1.8))) - smooth(Math.min(1, Math.max(0, (t - 6.6) / 2)));
  const headRot = Math.sin((t / 5.2) * Math.PI * 2) * 0.8 + turn * -2.6;
  const headX = turn * 9 + Math.sin((t / 5.2) * Math.PI * 2) * 2;
  const headY = breath * -1.5 + turn * 2;

  // kedip (sapuan kelopak palsu: dim halus pada mata dilewati; cukup mikro-gerak kepala)
  const flick = 0.85 + 0.15 * Math.sin(t * 9.1) * Math.sin(t * 3.7 + 1);

  // fade masuk-keluar
  const fade = interpolate(t, [0, 0.8, T - 0.9, T], [1, 0, 0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });

  const charStyle = (extra: React.CSSProperties): React.CSSProperties => ({
    position: "absolute",
    left: 0,
    top: 0,
    width: CHAR_W,
    height: CHAR_H,
    ...extra,
  });

  const maskHead = `linear-gradient(to bottom, #000 0, #000 ${NECK_Y - 40}px, transparent ${NECK_Y + 30}px)`;
  const maskBody = `linear-gradient(to bottom, transparent ${NECK_Y - 40}px, #000 ${NECK_Y + 30}px)`;

  const rain = Array.from({ length: 90 }, (_, i) => {
    const sp = 900 + random(`rs${i}`) * 900;
    const x0 = random(`rx${i}`) * 1400 - 150;
    const y = ((random(`ry${i}`) * 2200 + t * sp) % 2200) - 140;
    const len = 40 + random(`rl${i}`) * 90;
    return { x: x0 - y * 0.18, y, len, o: 0.1 + random(`ro${i}`) * 0.16 };
  });

  const motes = Array.from({ length: 26 }, (_, i) => {
    const x = (random(`mx${i}`) * 1200 + Math.sin(t * 0.6 + i) * 30) % 1080;
    const y = 1900 - ((random(`my${i}`) * 2000 + t * (18 + random(`ms${i}`) * 30)) % 2000);
    return { x, y, r: 3 + random(`mr${i}`) * 5, o: 0.25 + random(`mo${i}`) * 0.35 };
  });

  const shaft = (i: number) => {
    const o = 0.13 + 0.06 * Math.sin(t * 0.7 + i * 1.7);
    return o;
  };

  return (
    <AbsoluteFill style={{ background: "#0c0b24", overflow: "hidden" }}>
      {/* latar (hasil bake MajapahitBG) */}
      <AbsoluteFill style={{ transform: `translate(${bgX}px, ${bgY}px) scale(${camScale})`, transformOrigin: "50% 62%" }}>
        <Img src={staticFile("majapahit/bg.png")} style={{ width: 1080, height: 1920 }} />

        {/* berkas cahaya */}
        <svg viewBox="0 0 1080 1920" width="1080" height="1920" style={{ position: "absolute", inset: 0, mixBlendMode: "screen" }}>
          <defs>
            <linearGradient id="sh" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0" stopColor="#fff6e0" stopOpacity="0.9" />
              <stop offset="1" stopColor="#cfc8ff" stopOpacity="0" />
            </linearGradient>
          </defs>
          {[0, 1, 2, 3, 4].map((i) => (
            <polygon
              key={i}
              points={`${120 + i * 170},0 ${190 + i * 170},0 ${520 + i * 190},1250 ${380 + i * 190},1250`}
              fill="url(#sh)"
              opacity={shaft(i)}
            />
          ))}
        </svg>

        {/* kedip lampu minyak */}
        <div
          style={{
            position: "absolute",
            left: -120,
            top: 1060,
            width: 330,
            height: 460,
            background: "radial-gradient(ellipse at center, rgba(255,190,90,0.55), rgba(255,190,90,0) 68%)",
            opacity: flick,
            mixBlendMode: "screen",
          }}
        />
      </AbsoluteFill>

      {/* kabut bergerak */}
      {[0, 1, 2].map((i) => {
        const x = ((t * (14 + i * 9) + i * 420) % 1700) - 520;
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: x,
              top: 1020 + i * 150,
              width: 900,
              height: 240,
              background: "radial-gradient(ellipse at center, rgba(214,208,250,0.34), rgba(214,208,250,0) 70%)",
            }}
          />
        );
      })}

      {/* karakter */}
      <div
        style={{
          position: "absolute",
          left: 540 - DISP_W / 2 - 80 + fgX,
          top: 1920 - CHAR_H * K + 4,
          width: DISP_W,
          height: CHAR_H * K,
          filter: "drop-shadow(0 0 34px rgba(255,170,90,0.28)) saturate(1.06)",
        }}
      >
        <div style={{ position: "absolute", left: 0, top: 0, transform: `scale(${K})`, transformOrigin: "0 0", width: CHAR_W, height: CHAR_H }}>
          {/* badan: napas dari pinggang */}
          <div
            style={charStyle({
              transform: `translateX(${bodySway}px) scale(${1 + (breathY - 1) * 0.4}, ${breathY})`,
              transformOrigin: "50% 100%",
              WebkitMaskImage: maskBody,
              maskImage: maskBody,
            })}
          >
            <Img src={staticFile("majapahit/char.png")} style={{ width: CHAR_W, height: CHAR_H }} />
          </div>
          {/* kepala: berputar di leher */}
          <div
            style={charStyle({
              transform: `translate(${bodySway + headX}px, ${headY}px) rotate(${headRot}deg) scale(${1 + (breathY - 1) * 0.4}, ${breathY})`,
              transformOrigin: `${CHAR_W * 0.52}px ${NECK_Y}px`,
              WebkitMaskImage: maskHead,
              maskImage: maskHead,
            })}
          >
            <Img src={staticFile("majapahit/char.png")} style={{ width: CHAR_W, height: CHAR_H }} />
          </div>
        </div>
      </div>

      {/* hujan tipis & debu cahaya */}
      <svg viewBox="0 0 1080 1920" width="1080" height="1920" style={{ position: "absolute", inset: 0 }}>
        {rain.map((r, i) => (
          <line key={i} x1={r.x} y1={r.y} x2={r.x - r.len * 0.18} y2={r.y + r.len} stroke="#e8e4ff" strokeWidth={1.6} strokeLinecap="round" opacity={r.o} />
        ))}
        {motes.map((m, i) => (
          <circle key={i} cx={m.x} cy={m.y} r={m.r} fill="#ffe2a8" opacity={m.o} />
        ))}
      </svg>

      {/* tekstur kertas / grain */}
      <AbsoluteFill
        style={{
          backgroundImage: `url(${staticFile("grain.png")})`,
          backgroundSize: "512px 512px",
          backgroundPosition: `${(frame * 37) % 512}px ${(frame * 91) % 512}px`,
          opacity: 0.1,
          mixBlendMode: "overlay",
        }}
      />
      {/* vignette halus + fade */}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 58%, rgba(8,7,30,0.45) 100%)" }} />
      <AbsoluteFill style={{ background: "#0c0b24", opacity: fade }} />
    </AbsoluteFill>
  );
};
