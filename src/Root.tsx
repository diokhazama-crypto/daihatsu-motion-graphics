import { Composition, Still } from "remotion";
import { PutriSheet } from "./PutriSheet";
import { PutriShot } from "./PutriShot";
import { MajapahitHoror } from "./MajapahitHoror";
import { KUYANG_FRAMES, Kuyang } from "./Kuyang";
import { BayiSheet, KuyangSheet, LatarPembuka, SuamiSheet } from "./KuyangDesign";
import { IbuSheet, TampakSampingSheet, TanganSheet } from "./KuyangIbu";
import { InteriorKamar, InteriorLorong, InteriorRuangTengah, IPhoneSheet } from "./KuyangInterior";
import { GranMaxPromo } from "./GranMaxPromo";
import { GranMaxIklan } from "./GranMaxIklan";
import { MajapahitToon } from "./MajapahitToon";
import { MajapahitCinematic } from "./MajapahitCinematic";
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
    {/* Kartun Majapahit 5 dtk, digambar dengan kode (tanpa AI video) */}
    <Composition
      id="MajapahitToon"
      component={MajapahitToon}
      durationInFrames={150}
      fps={30}
      width={1080}
      height={1920}
    />
    {/* Kartun Majapahit sinematik 3 shot, 16 dtk, digambar dengan kode */}
    <Composition
      id="MajapahitCinematic"
      component={MajapahitCinematic}
      durationInFrames={480}
      fps={30}
      width={1080}
      height={1920}
    />
    {/* Character sheet putri (gambar diam) */}
    <Still id="PutriSheet" component={PutriSheet} width={2400} height={1600} />
    {/* Putri V2: close-up 5 detik */}
    <Composition id="PutriShot" component={PutriShot} durationInFrames={150} fps={30} width={1080} height={1920} />
    {/* Horor 20 detik dengan narator */}
    <Composition id="MajapahitHoror" component={MajapahitHoror} durationInFrames={600} fps={30} width={1080} height={1920} />
    {/* Kuyang: animasi dari narasi pengguna */}
    <Composition id="Kuyang" component={Kuyang} durationInFrames={KUYANG_FRAMES} fps={30} width={1080} height={1920} />
    <Still id="BayiSheet" component={BayiSheet} width={2400} height={1600} />
    <Still id="SuamiSheet" component={SuamiSheet} width={2400} height={1600} />
    <Still id="KuyangSheet" component={KuyangSheet} width={2400} height={1600} />
    <Still id="LatarPembuka" component={LatarPembuka} width={1080} height={1920} />
    <Still id="IbuSheet" component={IbuSheet} width={2400} height={1600} />
    <Still id="TanganSheet" component={TanganSheet} width={2400} height={1600} />
    <Still id="TampakSampingSheet" component={TampakSampingSheet} width={2400} height={1600} />
    <Still id="InteriorRuangTengah" component={InteriorRuangTengah} width={1080} height={1920} />
    <Still id="InteriorKamar" component={InteriorKamar} width={1080} height={1920} />
    <Still id="InteriorLorong" component={InteriorLorong} width={1080} height={1920} />
    <Still id="IPhoneSheet" component={IPhoneSheet} width={2400} height={1600} />
  </>
);
