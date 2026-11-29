import { Composition } from "remotion";
import { GranMaxPromo } from "./GranMaxPromo";
import { GranMaxIklan } from "./GranMaxIklan";
import timeline from "./timeline.json";
import iklan from "./iklan.json";
import roasting from "./roasting.json";
import { DioAyla, DioRoasting, DioVO } from "./DioRoasting";
import voDio from "./vo_dio.json";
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
    {/* Roasting: karakter sales Daihatsu (gaya presenter kartun) */}
    <Composition
      id="DioRoasting"
      component={DioRoasting}
      durationInFrames={roasting.durationInFrames}
      fps={roasting.fps}
      width={1080}
      height={1920}
    />
    {/* Ayla "jangan beli Ayla!": rekaman suara sendiri (scripts/build_ayla.py) */}
    <Composition
      id="DioAyla"
      component={DioAyla}
      durationInFrames={ayla.durationInFrames}
      fps={ayla.fps}
      width={1080}
      height={1920}
    />
    {/* Dio Daihatsu voice over: footage + VO jadi, ditambah karakter (scripts/build_vo_dio.py) */}
    <Composition
      id="DioVO"
      component={DioVO}
      durationInFrames={voDio.durationInFrames}
      fps={voDio.fps}
      width={1080}
      height={1920}
    />
  </>
);
