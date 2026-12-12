import { Composition, Still } from "remotion";
import { MajapahitPutri } from "./MajapahitPutri";
import { MajapahitBg } from "./MajapahitBg";
import { GranMaxPromo } from "./GranMaxPromo";
import { GranMaxIklan } from "./GranMaxIklan";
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
    {/* Putri Majapahit: 10 detik, meniru video referensi */}
    <Composition id="MajapahitPutri" component={MajapahitPutri} durationInFrames={300} fps={30} width={1080} height={1920} />
    {/* Bake latar -> public/majapahit/bg.png */}
    <Still id="MajapahitBG" component={MajapahitBg} width={1350} height={2400} />
  </>
);
