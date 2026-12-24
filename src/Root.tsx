import { Kebanyakan, kebanyakanMeta } from "./kebanyakan/Kebanyakan";
import { Niacinamide, niacinamideMeta } from "./niacinamide/Niacinamide";
import { Belang, belangMeta } from "./belang/Belang";
import { Foundation, foundationMeta } from "./foundation/Foundation";
import { Ayla, aylaMeta } from "./ayla/Ayla";
import { Composition } from "remotion";
import { GranMaxPromo } from "./GranMaxPromo";
import { GranMaxIklan } from "./GranMaxIklan";
import { GranMaxAnimasi, animasiMeta } from "./animasi/GranMaxAnimasi";
import { Komedo } from "./komedo/Komedo";
import { Glow } from "./glow/Glow";
import { Skincare, skincareMeta } from "./skincare/Skincare";
import { Karakter } from "./karakter/Karakter";
import { Baju } from "./karakter/Baju";
import { Gigi, gigiMeta } from "./gigi/Gigi";
import { Makeup, makeupMeta } from "./makeup/Makeup";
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
    {/* Versi 4: animasi kartun bercerita, semua gambar dari kode */}
    <Composition id="GranMaxAnimasi" component={GranMaxAnimasi} {...animasiMeta} width={1080} height={1920} />
    {/* Edukasi 2.5D: komedo (three.js), render dengan --gl=swangle */}
    <Composition id="Komedo" component={Komedo} durationInFrames={600} fps={60} width={1080} height={1920} />
    {/* Karakter 3D (VRM): jalankan scripts/ambil_karakter.sh dulu, render dengan --gl=swangle */}
    <Composition id="Glow" component={Glow} durationInFrames={720} fps={60} width={1080} height={1920} />
    {/* Cerita skincare 47 dtk: suara asli + karakter 3D bicara. Render dengan --gl=swangle */}
    <Composition id="Skincare" component={Skincare} {...skincareMeta} width={1080} height={1920} />
    <Composition id="Karakter" component={Karakter} durationInFrames={1} fps={60} width={1080} height={2410} />
    <Composition id="Baju" component={Baju} durationInFrames={1} fps={60} width={1080} height={2050} />
    {/* Edukasi gigi bolong 10 dtk; render 720p: --scale=0.6666666666666666 --gl=swangle */}
    <Composition id="Gigi" component={Gigi} {...gigiMeta} width={1080} height={1920} />
    <Composition id="Makeup" component={Makeup} {...makeupMeta} width={1080} height={1920} />
    {/* Mobil Ayla 3D dari kode, berputar 360 derajat */}
    <Composition id="Ayla" component={Ayla} {...aylaMeta} width={1080} height={1920} />
    {/* Kenapa foundation menggelap, 82 dtk: suara asli + dunia 3D. python3 scripts/build_foundation.py dulu, render --gl=swangle */}
    <Composition id="Foundation" component={Foundation} {...foundationMeta} width={1080} height={1920} />
    {/* 60 fps utuh, dan frame sela saja (untuk disisipkan di antara hasil render 30 fps) */}
    <Composition id="Foundation60" component={Foundation} defaultProps={{ laju: 0.5 }} fps={60} durationInFrames={foundationMeta.durationInFrames * 2} width={1080} height={1920} />
    <Composition id="FoundationSela" component={Foundation} defaultProps={{ geser: 0.5 }} {...foundationMeta} width={1080} height={1920} />
    {/* Kenapa tangan belang, 57 dtk. python3 scripts/build_belang.py dulu, render --gl=swangle */}
    <Composition id="Belang" component={Belang} {...belangMeta} width={1080} height={1920} />
    <Composition id="Belang60" component={Belang} defaultProps={{ laju: 0.5 }} fps={60} durationInFrames={belangMeta.durationInFrames * 2} width={1080} height={1920} />
    {/* Niacinamide 5% vs 10%, 61 dtk. python3 scripts/build_niacinamide.py dulu, render --gl=swangle */}
    <Composition id="Niacinamide" component={Niacinamide} {...niacinamideMeta} width={1080} height={1920} />
    <Composition id="Niacinamide60" component={Niacinamide} defaultProps={{ laju: 0.5 }} fps={60} durationInFrames={niacinamideMeta.durationInFrames * 2} width={1080} height={1920} />
    {/* Kebanyakan skincare, 65 dtk. python3 scripts/build_kebanyakan.py dulu, render --gl=swangle */}
    <Composition id="Kebanyakan" component={Kebanyakan} {...kebanyakanMeta} width={1080} height={1920} />
    <Composition id="Kebanyakan60" component={Kebanyakan} defaultProps={{ laju: 0.5 }} fps={60} durationInFrames={kebanyakanMeta.durationInFrames * 2} width={1080} height={1920} />
  </>
);
