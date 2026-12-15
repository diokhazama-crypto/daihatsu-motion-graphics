import { Composition } from "remotion";
import { GranMaxPromo } from "./GranMaxPromo";
import { GranMaxIklan } from "./GranMaxIklan";
import timeline from "./timeline.json";
import iklan from "./iklan.json";
import { EdukasiKusam, EDU_FRAMES } from "./edukasi/EdukasiKusam";
import { SeriKusam, SERI_FRAMES } from "./seri/SeriKusam";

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
    {/* Edukasi TikTok affiliate: tokoh 2D + latar 2.5D, sinkron voiceover */}
    <Composition id="EdukasiKusam" component={EdukasiKusam} durationInFrames={EDU_FRAMES} fps={30} width={1080} height={1920} />
    {/* Edukasi skincare gaya serial kartun (tokoh badan penuh, depan toko, kamera close-up/lebar) */}
    <Composition id="SeriKusam" component={SeriKusam} durationInFrames={SERI_FRAMES} fps={30} width={1080} height={1920} />
  </>
);
