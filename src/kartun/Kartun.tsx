import React, { useLayoutEffect, useRef, useState } from "react";
import { AbsoluteFill, Html5Audio, continueRender, delayRender, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import "@fontsource/archivo-black/400.css";
import { Engine, H, Stage, W, clamp, pop, wipe } from "./engine";
import { penyapuPadi } from "./draw";
import { adeganMotor, adeganPikap } from "./adegan";
import cerita from "./cerita.json";

const PEMBUAT: (() => Stage)[] = [adeganMotor, adeganPikap];
const PENYAPU = [penyapuPadi];

type Isi = { eng: Engine; stages: Stage[]; props: HTMLCanvasElement[] };

/** Caption: 1-2 kata, selalu ada, ganti tepat di awal kata, pop kecil 3-4 frame */
const Caption: React.FC<{ t: number }> = ({ t }) => {
  const aktif = [...cerita.captions].reverse().find((c) => t >= (c[0] as number));
  if (!aktif) return null;
  const s = 0.8 + 0.2 * pop(t, (aktif[0] as number) - 0.034, 0.16);
  return (
    <div style={{ position: "absolute", top: "70%", width: "100%", textAlign: "center", transform: `translateY(-50%) scale(${s})`,
      font: "400 74px 'Archivo Black', sans-serif", color: "#fff", WebkitTextStroke: "14px #000", paintOrder: "stroke fill",
      textShadow: "0 5px 10px rgba(0,0,0,.55)" }}>{aktif[1]}</div>
  );
};

export const Kartun: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const ref = useRef<HTMLCanvasElement>(null);
  const [isi, setIsi] = useState<Isi | null>(null);
  const [siap] = useState(() => delayRender("Menyiapkan set 3D"));

  useLayoutEffect(() => {
    let e: Engine | null = null, batal = false;
    // font harus siap dulu karena dipakai di tekstur kanvas
    document.fonts.load("80px 'Archivo Black'").then(() => {
      if (batal) return;
      e = new Engine();
      setIsi({ eng: e, stages: PEMBUAT.map((f) => f()), props: PENYAPU.map((f) => f()) });
    });
    return () => { batal = true; e?.dispose(); };
  }, []);

  useLayoutEffect(() => {
    if (!isi) return;
    const c = ref.current!.getContext("2d")!;
    const gambar = (i: number) => isi.eng.draw(isi.stages[i], t, c);
    const i = cerita.wipes.findIndex((w) => t < w.t + w.dur);
    const w = cerita.wipes[i];
    if (w && t >= w.t) wipe(c, clamp((t - w.t) / w.dur), isi.props[i], () => gambar(i), () => gambar(i + 1), w.arah as 1 | -1);
    else gambar(i === -1 ? isi.stages.length - 1 : i);
    continueRender(siap);
  }, [isi, t, siap]);

  return (
    <AbsoluteFill style={{ background: "#000" }}>
      <canvas ref={ref} width={W} height={H} style={{ width: "100%", height: "100%" }} />
      <Caption t={t} />
      <Html5Audio src={staticFile("kartun/sfx.mp3")} />
    </AbsoluteFill>
  );
};
