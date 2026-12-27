import { Composition } from "remotion";
import { GranMaxPromo } from "./GranMaxPromo";
import { GranMaxIklan } from "./GranMaxIklan";
import timeline from "./timeline.json";
import { Kartun } from "./kartun/Kartun";
import cerita from "./kartun/cerita.json";
import iklan from "./iklan.json";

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
    {/* Kartun 2.5D: karakter 2D di dunia 3D */}
    <Composition
      id="Kartun25D"
      component={Kartun}
      durationInFrames={Math.round(cerita.durasi * cerita.fps)}
      fps={cerita.fps}
      width={1080}
      height={1920}
    />
  </>
);
