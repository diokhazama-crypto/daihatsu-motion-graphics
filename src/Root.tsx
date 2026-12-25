import { Composition } from "remotion";
import { GranMaxPromo } from "./GranMaxPromo";
import { GranMaxIklan } from "./GranMaxIklan";
import { FrameAdegan } from "./spv/FrameAdegan";
import { DURASI, SpvBaruKami } from "./spv/SpvBaruKami";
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
    {/* "SPV Baru Kami": satu frame per shot untuk persetujuan */}
    <Composition id="SpvBaruKamiFrame" component={FrameAdegan} durationInFrames={18} fps={30} width={1080} height={1920} />
    <Composition id="SpvBaruKami" component={SpvBaruKami} durationInFrames={DURASI} fps={60} width={1080} height={1920} />
  </>
);
