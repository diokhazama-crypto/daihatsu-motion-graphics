// "MINUM 8 GELAS, KULIT TETAP KERING" — alur foundation/body care (hook frame 0, 3 slot terkunci, SALAH!, ginjal, ember bocor,
// 3 langkah kartu flip, punchline, polling). Timeline: src/minum.json (scripts/build_minum.py). Audio: public/minum_audio.wav
import React from "react";
import data from "./minum.json";
import { K } from "./cakey/kit";
import { Shell, ShellData } from "./body/Shell";
import { Ember, Ginjal, Hook, Lapis, MN, Minum as MinumScene, Salah } from "./minum/scenesA";
import { Cta, Langkah, Punch } from "./minum/scenesB";

export const Minum: React.FC = () => (
  <Shell
    cfg={{
      data: data as unknown as ShellData,
      scenes: { hook: Hook, minum: MinumScene, salah: Salah, ginjal: Ginjal, lapis: Lapis, ember: Ember, langkah: Langkah, punch: Punch, cta: Cta },
      mood: {
        hook: ["#DDF3FF", "#FFF8E1", MN.aqua],
        minum: ["#E6F7FF", "#FFF6D6", MN.aqua],
        salah: ["#D2EEFF", "#EAF7FF", MN.blue],
        ginjal: ["#E3F6FF", "#FFF1F3", MN.blue],
        lapis: ["#FFF3E6", "#E3F6FF", MN.coral],
        ember: ["#E0F4FF", "#FFF7D6", MN.aqua],
        langkah: ["#E6F8FF", "#FFF4DC", MN.blue],
        punch: ["#E3F8F1", "#E3F4FF", K.teal],
        cta: ["#E3F4FF", "#FFF0E8", MN.blue],
      },
      chapters: [["MASALAH", "hook"], ["KEBIASAAN", "minum"], ["FAKTA", "ginjal"], ["PENYEBAB", "lapis"], ["SOLUSI", "langkah"], ["KAMU?", "cta"]],
      hits: [["0", 0.07, 12], ["kering", 0.04, 9], ["toilet", 0.02, 6], ["salah", 0.05, 0], ["ginjal", 0.02, 5], ["bocor", 0.025, 6], ["ditambal0", 0.03, 7], ["open1", 0.015, 4], ["open2", 0.02, 5], ["open3", 0.045, 11], ["lama", 0.03, 8], ["dibanjiri", 0.04, 10], ["komen", 0.04, 9]],
      brand: ["SKINCARE 101", "KULIT KERING"],
      accent: MN.blue,
      pill: MN.blue,
      lead: { iris: [MN.aqua, K.yellow], stripes: [MN.coral, MN.aqua], liquid: [MN.aqua, MN.blue] },
    }}
  />
);
