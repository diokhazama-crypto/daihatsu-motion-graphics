// "BIBIR KERING MAKIN PECAH-PECAH" — alur foundation/ketiak (hook frame 0 + slot terkunci, PERNAH, SALAH!, ternyata, 3 langkah flip, punchline, polling). 30 fps
// Timeline: src/bibir.json (scripts/build_bibir.py). Audio: public/bibir_audio.wav (make_edu_audio.py src/bibir.json)
import React from "react";
import data from "./bibir.json";
import { K } from "./cakey/kit";
import { Shell, ShellData } from "./body/Shell";
import { BB, Cta, EsKrim, Hook, Kupas, Langkah, Luka, Salah, Siklus, Uap } from "./bibir/scenes";

export const Bibir: React.FC = () => (
  <Shell
    cfg={{
      data: data as unknown as ShellData,
      scenes: { hook: Hook, kupas: Kupas, salah: Salah, luka: Luka, uap: Uap, siklus: Siklus, langkah: Langkah, eskrim: EsKrim, cta: Cta },
      mood: {
        hook: ["#FFE6DA", "#FFF6EF", BB.coral],
        kupas: ["#E3F7EF", "#FFF2EA", BB.mint],
        salah: ["#FFD5CC", BB.coral, K.yellow],
        luka: ["#FFE1DE", "#FFF4EF", K.red],
        uap: ["#E2F1FF", "#FFF3EC", BB.blue],
        siklus: ["#FFE3DE", "#FFF1E6", K.red],
        langkah: ["#FFEADF", "#FFF7EE", BB.coral],
        eskrim: ["#E6F8F1", "#FFEFF4", "#FF8FB0"],
        cta: ["#FFE6DA", "#E8F4FF", BB.coral],
      },
      chapters: [["MASALAH", "hook"], ["KEBIASAAN", "kupas"], ["AKIBAT", "luka"], ["PENYEBAB", "uap"], ["SOLUSI", "langkah"], ["KAMU?", "cta"]],
      hits: [["0", 0.07, 12], ["pecah", 0.05, 10], ["salah", 0.05, 0], ["luka", 0.03, 7], ["enzim", 0.02, 4], ["lingkaran", 0.05, 12],
        ["open1", 0.015, 4], ["open2", 0.02, 5], ["open3", 0.045, 11], ["jangan", 0.04, 9], ["komen", 0.04, 9]],
      brand: ["LIP CARE", "101"],
      accent: BB.coral,
      pill: BB.coral,
      lead: { iris: [BB.coral, K.yellow], stripes: [BB.mint, BB.coral], liquid: [BB.blue, BB.blue2] },
    }}
  />
);
