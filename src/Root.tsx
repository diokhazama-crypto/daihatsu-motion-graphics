import { Composition } from "remotion";
import { GranMaxPromo } from "./GranMaxPromo";
import { GranMaxIklan } from "./GranMaxIklan";
import { DroneKlandasan, SampulKlandasan, ThumbKlandasan } from "./DroneKlandasan";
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
    <Composition id="ThumbAtap" component={ThumbKlandasan} durationInFrames={1} fps={30} width={1080} height={1920} defaultProps={{ img: "drone/thumb_atap.png", pill: "BALIKPAPAN", l1: "MOBIL PARKIR", l2: "DI ATAP?!", s1: 118, s2: 188, sub: "Showroom Daihatsu 4 lantai" }} />
    <Composition id="ThumbRocky" component={ThumbKlandasan} durationInFrames={1} fps={30} width={1080} height={1920} defaultProps={{ img: "drone/thumb_rocky.png", pill: "POV", l1: "MASUK SHOWROOM", l2: "4 LANTAI", s1: 90, s2: 194, sub: "Astra Daihatsu Klandasan, Balikpapan" }} />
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
