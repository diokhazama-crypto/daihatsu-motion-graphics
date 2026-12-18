// "JERAWAT DI DAHI" — Sari. Timeline: src/dahi.json (scripts/build_dahi.py)
import React from "react";
import data from "./dahi.json";
import { K } from "./cakey/kit";
import { Shell, ShellData } from "./body/Shell";
import { Cta, DH, Diet, Hook, Langkah, Peta, Punch, Salah, Ternyata } from "./dahi/scenes";

export const Dahi: React.FC = () => (
  <Shell
    cfg={{
      data: data as unknown as ShellData,
      scenes: { hook: Hook, diet: Diet, salah: Salah, peta: Peta, ternyata: Ternyata, langkah: Langkah, punch: Punch, cta: Cta },
      mood: {
        hook: ["#E4FAF4", "#FFF6E6", DH.teal],
        diet: ["#F0FBE8", "#FFF4E2", DH.teal],
        salah: ["#DDF8F2", "#F1FFFB", DH.teal],
        peta: ["#FFF6E2", "#EAF8FF", DH.coral],
        ternyata: ["#E8F6FF", "#FFF4EC", DH.teal],
        langkah: ["#EEF7FF", "#F4EEFF", DH.navy],
        punch: ["#FFF6E2", "#E9FAF4", DH.teal],
        cta: ["#E4FAF4", "#F4ECFF", DH.teal],
      },
      chapters: [["MASALAH", "hook"], ["KEBIASAAN", "diet"], ["MITOS", "peta"], ["FAKTA", "ternyata"], ["LETAK", "langkah"], ["KAMU?", "cta"]],
      hits: [["0", 0.07, 12], ["cerna", 0.03, 6], ["salah", 0.05, 0], ["belum", 0.03, 8], ["ternyata", 0.025, 5], ["satu", 0.015, 4], ["dua", 0.015, 4], ["tiga", 0.04, 10], ["komen", 0.04, 9]],
      brand: ["SKIN CARE", "FAKTA"],
      accent: DH.teal,
      pill: DH.teal,
      lead: { iris: [DH.teal, K.yellow], stripes: [DH.sun, DH.teal], liquid: [DH.coral, DH.teal] },
    }}
  />
);
