// "MAKEUP KEDALUWARSA" — Sari. Timeline: src/kadaluarsa.json (scripts/build_kadaluarsa.py)
import React from "react";
import data from "./kadaluarsa.json";
import { K } from "./cakey/kit";
import { Shell, ShellData } from "./body/Shell";
import { Bakteri, Cta, Habis, Hook, KD, Langkah, Punch, Salah, Ternyata } from "./kadaluarsa/scenes";

export const Kadaluarsa: React.FC = () => (
  <Shell
    cfg={{
      data: data as unknown as ShellData,
      scenes: { hook: Hook, habis: Habis, salah: Salah, bakteri: Bakteri, ternyata: Ternyata, langkah: Langkah, punch: Punch, cta: Cta },
      mood: {
        hook: ["#FCE8F0", "#FFF6EE", KD.berry],
        habis: ["#FFF1E4", "#FCE8F0", KD.berry],
        salah: ["#FFE1EC", "#FFF2F6", KD.berry],
        bakteri: ["#F1EAFF", "#FCEAF2", KD.plum],
        ternyata: ["#FFF3E8", "#F7E8F2", KD.berry],
        langkah: ["#F2F8F1", "#FCEAF2", KD.plum],
        punch: ["#FFF4E0", "#FCE8F0", KD.berry],
        cta: ["#FCE8F0", "#EAF6EE", KD.berry],
      },
      chapters: [["MASALAH", "hook"], ["KEBIASAAN", "habis"], ["BAHAYA", "bakteri"], ["FAKTA", "ternyata"], ["TANDA", "langkah"], ["KAMU?", "cta"]],
      hits: [["0", 0.07, 12], ["setahun", 0.03, 6], ["salah", 0.05, 0], ["sarang", 0.03, 8], ["ternyata", 0.025, 5], ["satu", 0.015, 4], ["dua", 0.015, 4], ["tiga", 0.04, 10], ["komen", 0.04, 9]],
      brand: ["MAKEUP", "FAKTA"],
      accent: KD.berry,
      pill: KD.berry,
      lead: { iris: [KD.berry, K.yellow], stripes: [KD.gold, KD.berry], liquid: [KD.bact, KD.berry] },
    }}
  />
);
