import { Composition } from "remotion";
import { GranMaxPromo } from "./GranMaxPromo";
import { GranMaxIklan } from "./GranMaxIklan";
import timeline from "./timeline.json";
import iklan from "./iklan.json";
import { Explainer, Timeline } from "./explainer/Explainer";
import explainerTl from "./explainer/timeline.json";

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
    {/* Cartoon explainer: kartun 3D + narasi + caption per kata (stories/*.json) */}
    <Composition
      id="Explainer"
      component={Explainer}
      durationInFrames={explainerTl.durationInFrames}
      fps={explainerTl.fps}
      width={1080}
      height={1920}
      defaultProps={{ timeline: explainerTl as unknown as Timeline }}
    />
  </>
);
