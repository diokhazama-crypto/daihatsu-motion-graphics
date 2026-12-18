// "Foundation 2 Jam Jadi Gelap" — versi 20 dtk tema pink (uji animasi). Timeline: src/fpink.json (scripts/build_fpink.py)
import React from "react";
import data from "./fpink.json";
import { K } from "./cakey/kit";
import { Shell, ShellData } from "./body/Shell";
import { Beli, FP, Hook, Oks, Salah } from "./fpink/scenes";

export const FPink: React.FC = () => (
  <Shell
    cfg={{
      data: data as unknown as ShellData,
      scenes: { hook: Hook, beli: Beli, salah: Salah, oks: Oks },
      mood: {
        hook: ["#FFE4EE", "#FFF6F9", FP.pink],
        beli: ["#FFF0F5", "#FFE3EC", FP.pink],
        salah: ["#FFE0EB", "#FFF0F5", FP.pink],
        oks: ["#F2E8FF", "#FFF0F6", K.purple],
      },
      chapters: [["MASALAH", "hook"], ["KEBIASAAN", "beli"], ["PENYEBAB", "oks"]],
      hits: [["0", 0.07, 12], ["gelap", 0.025, 5], ["oren", 0.035, 8], ["salah", 0.05, 0], ["oksidasi", 0.02, 4], ["ternyata", 0.025, 5], ["nggak", 0.05, 12]],
      brand: ["MAKEUP 101", "FOUNDATION"],
      accent: FP.pink,
      pill: FP.pink,
      lead: { iris: [FP.pink, K.purple], stripes: [K.purple, K.yellow], liquid: [K.purple, FP.pink] },
    }}
  />
);
