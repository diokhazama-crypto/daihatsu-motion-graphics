import { Composition } from "remotion";
import { GranMaxPromo } from "./GranMaxPromo";
import { GranMaxIklan } from "./GranMaxIklan";
import { FrameAdegan } from "./spv/FrameAdegan";
import { ADEGAN, FrameJoget } from "./joget/FrameJoget";
import { JogetClosing } from "./joget/JogetClosing";
import { SalesVsEmak } from "./emak/SalesVsEmak";
import { ThumbnailEmak } from "./emak/Thumbnail";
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
    {/* "SPV Baru Kami": satu frame per adegan untuk persetujuan (frame 0-9 = adegan 1-10) */}
    <Composition id="SpvBaruKamiFrame" component={FrameAdegan} durationInFrames={10} fps={30} width={1080} height={1920} />
    {/* "Joget Closing": satu frame per adegan untuk persetujuan */}
    <Composition id="JogetClosingFrame" component={FrameJoget} durationInFrames={ADEGAN.length} fps={30} width={1080} height={1920} />
    {/* "Joget Closing" 42 dtk; musik.wav dibuat scripts/joget_audio.py dan tidak ada di repo */}
    <Composition id="JogetClosing" component={JogetClosing} durationInFrames={1260} fps={30} width={1080} height={1920} />
    {/* "1000 Sales vs 1000 Emak-Emak" 70,5 dtk; gambar dari blender/emak_adegan.py, campuran.wav dari scripts/emak_audio.py */}
    <Composition id="SalesVsEmak" component={SalesVsEmak} durationInFrames={4230} fps={60} width={1080} height={1920} />
    <Composition id="ThumbnailEmak" component={ThumbnailEmak} durationInFrames={1} fps={30} width={1080} height={1920} />
  </>
);
