import { Composition } from "remotion";
import { GranMaxPromo } from "./GranMaxPromo";
import { GranMaxIklan } from "./GranMaxIklan";
import timeline from "./timeline.json";
import iklan from "./iklan.json";
import { DioStyle, dioDuration } from "./dio/DioStyle";
import { dioEleganDemo, dioJedagDemo } from "./dio/demo";
import type { DioConfig } from "./dio/types";

export const RemotionRoot: React.FC = () => (
  <>
    {/* Versi 1-2: jedag jedug TikTok, sinkron lagu */}
    <Composition
      id="GranMaxPromo"
      component={GranMaxPromo}
      durationInFrames={timeline.durationInFrames}
      fps={timeline.fps}
      width={1080}
      height={1920}
    />
    {/* Versi 3: iklan profesional, musik cinematic */}
    <Composition
      id="GranMaxIklan"
      component={GranMaxIklan}
      durationInFrames={iklan.durationInFrames}
      fps={iklan.fps}
      width={1080}
      height={1920}
    />
    {/* DioStyle: template gabungan (mode jedag / elegan). Contoh tanpa footage. */}
    {[
      { id: "DioJedag", cfg: dioJedagDemo },
      { id: "DioElegan", cfg: dioEleganDemo },
    ].map(({ id, cfg }) => (
      <Composition
        key={id}
        id={id}
        component={DioStyle}
        defaultProps={cfg as DioConfig}
        fps={cfg.fps}
        width={1080}
        height={1920}
        durationInFrames={dioDuration(cfg)}
        calculateMetadata={({ props }) => ({ durationInFrames: dioDuration(props), fps: props.fps })}
      />
    ))}
  </>
);
