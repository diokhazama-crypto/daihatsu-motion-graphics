import { Composition } from "remotion";
import { GranMaxPromo } from "./GranMaxPromo";
import { GranMaxIklan } from "./GranMaxIklan";
import { FPS, ROCKY_FRAMES, RockyPromo } from "./RockyPromo";
import timeline from "./timeline.json";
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
    {/* Rocky 20 detik: sapuan cahaya, teks di belakang mobil, kartu info */}
    <Composition id="RockyPromo" component={RockyPromo} durationInFrames={ROCKY_FRAMES} fps={FPS} width={1080} height={1920} />
  </>
);
