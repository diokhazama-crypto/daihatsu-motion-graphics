import { SariTest } from "./sari/Test";
import { Composition } from "remotion";
import { GranMaxPromo } from "./GranMaxPromo";
import { GranMaxIklan } from "./GranMaxIklan";
import timeline from "./timeline.json";
import iklan from "./iklan.json";
import { EduEksfoliasi } from "./EduEksfoliasi";
import edu from "./edu.json";
import { MakeupCakey } from "./MakeupCakey";
import cakey from "./cakey.json";
import { MakeupCakey2 } from "./MakeupCakey2";
import cakey2 from "./cakey2.json";
import { AcneFix } from "./AcneFix";
import acne from "./acne.json";
import { HairFall } from "./HairFall";
import { Ketiak } from "./Ketiak";
import { Gluta } from "./Gluta";
import { Lotion } from "./Lotion";
import { FPink } from "./FPink";
import { Stretch } from "./Stretch";
import { Dahi } from "./Dahi";
import { D25 } from "./D25";
import d25 from "./d25.json";
import { Sari3D } from "./Sari3D";
import { Kadaluarsa } from "./Kadaluarsa";
import { Bekas } from "./Bekas";
import bekas from "./bekas.json";
import kadaluarsa from "./kadaluarsa.json";
import dahi from "./dahi.json";
import stretch from "./stretch.json";
import { CharPick } from "./fpink/chars";
import { CharPick2, CharPick3, CharPick4, HeroPick, HeroPickH } from "./fpink/chars2";
import fpink from "./fpink.json";
import lotion from "./lotion.json";
import gluta from "./gluta.json";
import ketiak from "./ketiak.json";
import hair from "./hair.json";
import { SunscreenEdu } from "./SunscreenEdu";
import sun from "./sun.json";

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
    {/* Edukasi TikTok: eksfoliasi AHA/BHA/PHA (voiceover + motion graphic) */}
    <Composition
      id="EduEksfoliasi"
      component={EduEksfoliasi}
      durationInFrames={edu.durationInFrames}
      fps={edu.fps}
      width={1080}
      height={1920}
    />
    {/* Edukasi TikTok: "Kenapa Makeup Orang Lain Mulus, Punyamu Cakey?" (tema cerah, 30 fps) */}
    <Composition
      id="MakeupCakey"
      component={MakeupCakey}
      durationInFrames={cakey.durationInFrames}
      fps={cakey.fps}
      width={1080}
      height={1920}
    />
    {/* Versi 2 video cakey: dibuat ulang dari data TikTok Studio (hook kuat, ±42 dtk) */}
    <Composition
      id="MakeupCakey2"
      component={MakeupCakey2}
      durationInFrames={cakey2.durationInFrames}
      fps={cakey2.fps}
      width={1080}
      height={1920}
    />
    <Composition
      id="MakeupCakey2-60"
      component={MakeupCakey2}
      durationInFrames={Math.round(cakey2.end * 60)}
      fps={60}
      width={1080}
      height={1920}
    />
    {/* Edukasi TikTok: "Jerawat Balik Lagi? Bukan Karena Kamu Jorok" (60 fps) */}
    <Composition id="Ketiak" component={Ketiak} durationInFrames={ketiak.durationInFrames} fps={ketiak.fps} width={1080} height={1920} />
    <Composition id="Gluta" component={Gluta} durationInFrames={gluta.durationInFrames} fps={gluta.fps} width={1080} height={1920} />
    <Composition id="Lotion" component={Lotion} durationInFrames={lotion.durationInFrames} fps={lotion.fps} width={1080} height={1920} />
    <Composition id="FPink" component={FPink} durationInFrames={fpink.durationInFrames} fps={fpink.fps} width={1080} height={1920} />
    <Composition id="Stretch" component={Stretch} durationInFrames={stretch.durationInFrames} fps={stretch.fps} width={1080} height={1920} />
    <Composition id="Sari3D" component={Sari3D} durationInFrames={300} fps={30} width={720} height={1280} />
    <Composition id="D25" component={D25} durationInFrames={d25.durationInFrames} fps={d25.fps} width={1080} height={1920} />
    <Composition id="Dahi" component={Dahi} durationInFrames={dahi.durationInFrames} fps={dahi.fps} width={1080} height={1920} />
    <Composition id="Kadaluarsa" component={Kadaluarsa} durationInFrames={kadaluarsa.durationInFrames} fps={kadaluarsa.fps} width={1080} height={1920} />
    <Composition id="Bekas" component={Bekas} durationInFrames={bekas.durationInFrames} fps={bekas.fps} width={1080} height={1920} />
    <Composition id="CharPick" component={CharPick} durationInFrames={1} fps={30} width={1080} height={2100} />
    <Composition id="CharPick2" component={CharPick2} durationInFrames={1} fps={30} width={1080} height={2100} />
    <Composition id="CharPick3" component={CharPick3} durationInFrames={1} fps={30} width={1080} height={2100} />
    <Composition id="CharPick4" component={CharPick4} durationInFrames={1} fps={30} width={1080} height={2100} />
    <Composition id="HeroPick" component={HeroPick} durationInFrames={1} fps={30} width={1080} height={1350} />
    <Composition id="HeroPickH" component={HeroPickH} durationInFrames={1} fps={30} width={1080} height={1350} />
    <Composition id="AcneFix" component={AcneFix} durationInFrames={acne.durationInFrames} fps={acne.fps} width={1080} height={1920} />
    {/* Edukasi TikTok: "Rambut Rontok Tiap Keramas?" (60 fps) */}
    <Composition id="HairFall" component={HairFall} durationInFrames={hair.durationInFrames} fps={hair.fps} width={1080} height={1920} />
    {/* Edukasi TikTok: "Udah Pakai Sunscreen, Kok Tetap Kusam & Flek?" (tema sinematik cahaya, 30 fps) */}
    <Composition
      id="SunscreenEdu"
      component={SunscreenEdu}
      durationInFrames={sun.durationInFrames}
      fps={sun.fps}
      width={1080}
      height={1920}
    />
        <Composition id="SariTest" component={SariTest} durationInFrames={1} fps={30} width={1080} height={1920} />
    </>
);
