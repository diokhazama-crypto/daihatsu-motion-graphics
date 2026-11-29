import { Composition } from "remotion";
import { GranMaxPromo } from "./GranMaxPromo";
import { GranMaxIklan } from "./GranMaxIklan";
import timeline from "./timeline.json";
import iklan from "./iklan.json";
import { AylaShowroom } from "./AylaShowroom";
import ayla from "./ayla.json";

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
    {/* Versi 4: Ayla, transisi ala video referensi (flash, whip, glitch, light leak) */}
    <Composition
      id="AylaShowroom"
      component={AylaShowroom}
      durationInFrames={ayla.durationInFrames}
      fps={ayla.fps}
      width={1080}
      height={1920}
    />
  </>
);
