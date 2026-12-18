// "Mata Panda Nggak Hilang" — alur foundation/fpink: hook frame 0 + slot terkunci, kebiasaan, SALAH!, fakta, 3 jenis, 3 cara (flip), punchline, polling. 30 fps
// Timeline: src/panda.json (scripts/build_panda.py). Audio: public/panda_audio.wav (make_edu_audio.py src/panda.json)
import React from "react";
import data from "./panda.json";
import { K } from "./cakey/kit";
import { Shell, ShellData } from "./body/Shell";
import { Bukan, Cara, Cta, Hook, Jenis, PD, Punch, Salah, Tidur } from "./panda/scenes";

export const Panda: React.FC = () => (
  <Shell
    cfg={{
      data: data as unknown as ShellData,
      scenes: { hook: Hook, tidur: Tidur, salah: Salah, bukan: Bukan, jenis: Jenis, cara: Cara, punch: Punch, cta: Cta },
      mood: {
        hook: ["#E9E2FF", "#FFF1F6", PD.lav],
        tidur: ["#D8D2FF", "#EFEAFF", "#7C6FE0"],
        salah: ["#E3DBFF", "#F2EEFF", PD.lav],
        bukan: ["#EFE8FF", "#FFF4E8", "#9C7BFF"],
        jenis: ["#FFF3E2", "#F1EAFF", "#F2A25C"],
        cara: ["#FFF8DD", "#E9F6FF", "#F5B33E"],
        punch: ["#E4F7EC", "#FFF8E6", PD.mint],
        cta: ["#FFF1E6", "#ECE8FF", PD.lav],
      },
      chapters: [["MASALAH", "hook"], ["KEBIASAAN", "tidur"], ["FAKTA", "bukan"], ["JENIS", "jenis"], ["CARA", "cara"], ["KAMU?", "cta"]],
      hits: [["0", 0.07, 12], ["panda0", 0.03, 5], ["hilang", 0.02, 6], ["salah", 0.05, 0], ["parah", 0.03, 6], ["bukan", 0.02, 4],
        ["c1", 0.015, 3], ["c2", 0.015, 3], ["c3", 0.015, 3], ["open1", 0.015, 4], ["open2", 0.02, 5], ["open3", 0.045, 11],
        ["pandap", 0.03, 6], ["komen", 0.04, 9]],
      brand: ["SKINCARE 101", "MATA PANDA"],
      accent: PD.lav,
      pill: PD.lav,
      lead: { iris: [PD.lav, K.yellow], stripes: ["#F5B33E", PD.lav], liquid: [PD.peach, PD.lav] },
    }}
  />
);
