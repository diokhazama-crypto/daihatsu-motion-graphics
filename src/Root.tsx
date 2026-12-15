import { Composition } from "remotion";
import { GranMaxPromo } from "./GranMaxPromo";
import { GranMaxIklan } from "./GranMaxIklan";
import { KartunDemo, KARTUN_FRAMES } from "./kartun/KartunDemo";
import { KartunScarlett, SCARLETT_FRAMES } from "./kartun/KartunScarlett";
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
    {/* Demo kartun chibi, digambar 100% pakai kode SVG */}
    <Composition id="KartunDemo" component={KartunDemo} durationInFrames={KARTUN_FRAMES} fps={30} width={1080} height={1920} />
    {/* Video penuh dengan VO: storyboard di src/kartun/scarlett.json */}
    <Composition id="KartunScarlett" component={KartunScarlett} durationInFrames={SCARLETT_FRAMES} fps={30} width={1080} height={1920} />
  </>
);
