import { Composition } from "remotion";
import { GranMaxPromo } from "./GranMaxPromo";
import { GranMaxIklan } from "./GranMaxIklan";
import timeline from "./timeline.json";
import iklan from "./iklan.json";
import roasting from "./roasting.json";
import { DioRoasting } from "./DioRoasting";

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
    {/* Roasting: karakter sales Daihatsu (gaya presenter kartun) */}
    <Composition
      id="DioRoasting"
      component={DioRoasting}
      durationInFrames={roasting.durationInFrames}
      fps={roasting.fps}
      width={1080}
      height={1920}
    />
    {/* Roasting: karakter digambar dengan kode (SVG, lengan bisa menunjuk/gestur) */}
    <Composition
      id="DioRoastingToon"
      component={DioRoasting}
      defaultProps={{ toon: true }}
      durationInFrames={roasting.durationInFrames}
      fps={roasting.fps}
      width={1080}
      height={1920}
    />
  </>
);
