// "BEKAS JERAWAT NGGAK HILANG-HILANG" — Sari. Timeline: src/bekas.json (scripts/build_bekas.py)
import React from "react";
import data from "./bekas.json";
import { K } from "./cakey/kit";
import { Shell, ShellData } from "./body/Shell";
import { BK, Cta, Gelap, Hook, Langkah, Pencet, Punch, Salah, Ternyata } from "./bekas/scenes";

export const Bekas: React.FC = () => (
  <Shell
    cfg={{
      data: data as unknown as ShellData,
      scenes: { hook: Hook, pencet: Pencet, salah: Salah, gelap: Gelap, ternyata: Ternyata, langkah: Langkah, punch: Punch, cta: Cta },
      mood: {
        hook: ["#FFF1E2", "#FDF7EE", BK.cocoa],
        pencet: ["#FFEDEE", "#FFF6EA", BK.red],
        salah: ["#FFEBD2", "#FFF6EA", BK.cocoa],
        gelap: ["#F6EDE6", "#FFF1E2", BK.cocoa],
        ternyata: ["#FFF6EA", "#FFEDEE", BK.cocoa],
        langkah: ["#EAF7F5", "#FFF4E2", BK.teal],
        punch: ["#FFF4E2", "#EAF6FF", BK.cocoa],
        cta: ["#F6EDE6", "#FFEDEE", BK.cocoa],
      },
      chapters: [["MASALAH", "hook"], ["KEBIASAAN", "pencet"], ["AKIBAT", "gelap"], ["FAKTA", "ternyata"], ["CARA", "langkah"], ["KAMU?", "cta"]],
      hits: [["0", 0.07, 12], ["tapi", 0.03, 6], ["salah", 0.05, 0], ["gelap0", 0.03, 8], ["ternyata", 0.025, 5], ["satu", 0.015, 4], ["dua", 0.015, 4], ["tiga", 0.04, 10], ["komen", 0.04, 9]],
      brand: ["SKIN CARE", "FAKTA"],
      accent: BK.cocoa,
      pill: BK.cocoa,
      lead: { iris: [BK.cocoa, K.yellow], stripes: [BK.teal, BK.cocoa], liquid: [BK.red, BK.cocoa] },
    }}
  />
);
