import { Composition } from "remotion";
import { GranMaxPromo } from "./GranMaxPromo";
import { GranMaxIklan } from "./GranMaxIklan";
import { DroneKlandasan, SampulKlandasan } from "./DroneKlandasan";
import drone from "./drone.json";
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
    {/* Drone POV kota 3D, 16:9 */}
    <Composition id="SampulKlandasan" component={SampulKlandasan} durationInFrames={1} fps={30} width={1080} height={1920} />
    <Composition
      id="DroneKlandasan"
      component={DroneKlandasan}
      durationInFrames={drone.durationInFrames}
      fps={drone.fps}
      width={1080}
      height={1920}
    />
  </>
);
