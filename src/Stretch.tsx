// "STRETCH MARK BISA HILANG TOTAL?" — Sari. Timeline: src/stretch.json (scripts/build_stretch.py)
import React from "react";
import data from "./stretch.json";
import { K } from "./cakey/kit";
import { Shell, ShellData } from "./body/Shell";
import { Cta, Ganti, Hook, Langkah, Normal, Regang, SM, Salah, Warna } from "./stretch/scenes";

export const Stretch: React.FC = () => (
  <Shell
    cfg={{
      data: data as unknown as ShellData,
      scenes: { hook: Hook, ganti: Ganti, salah: Salah, regang: Regang, warna: Warna, langkah: Langkah, normal: Normal, cta: Cta },
      mood: {
        hook: ["#F1E6FF", "#FFF3F7", SM.plum],
        ganti: ["#FFEAF1", "#FFF6EC", SM.rose],
        salah: ["#E9DAFF", "#F6EEFF", SM.plum],
        regang: ["#FFF0EA", "#F3E9FF", SM.rose],
        warna: ["#F4ECFF", "#FFF2F6", SM.plum],
        langkah: ["#ECF8F4", "#F4ECFF", K.teal],
        normal: ["#FFF4E6", "#FFE8F0", SM.rose],
        cta: ["#EFE5FF", "#FFEFF4", SM.plum],
      },
      chapters: [["MASALAH", "hook"], ["KEBIASAAN", "ganti"], ["PENYEBAB", "regang"], ["FAKTA", "warna"], ["CARA", "langkah"], ["KAMU?", "cta"]],
      hits: [["0", 0.07, 12], ["kok", 0.03, 6], ["salah", 0.05, 0], ["cepat", 0.03, 8], ["ternyata", 0.025, 5], ["satu", 0.015, 4], ["dua", 0.015, 4], ["tiga", 0.04, 10], ["komen", 0.04, 9]],
      brand: ["BODY CARE", "FAKTA"],
      accent: SM.plum,
      pill: SM.plum,
      lead: { iris: [SM.plum, K.yellow], stripes: [K.teal, SM.plum], liquid: [SM.rose, SM.plum] },
    }}
  />
);
