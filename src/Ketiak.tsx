// "Ketek Hitam Padahal Rajin Luluran?" — alur jerawat/cakey v2 (hook frame 0, slot terkunci, SALAH!, 3 penyebab, 4 langkah, dokter, polling), 60 fps
// Timeline: src/ketiak.json (scripts/build_ketiak.py). Audio: public/ketiak_audio.wav (make_edu_audio.py src/ketiak.json)
import React from "react";
import data from "./ketiak.json";
import { K } from "./cakey/kit";
import { Shell, ShellData } from "./body/Shell";
import { Akibat, Cara, Cta, Dokter, Gosok, Hook, KT, Salah, Sebab } from "./ketiak/scenes";

export const Ketiak: React.FC = () => (
  <Shell
    cfg={{
      data: data as unknown as ShellData,
      scenes: { hook: Hook, gosok: Gosok, salah: Salah, akibat: Akibat, sebab: Sebab, cara: Cara, dokter: Dokter, cta: Cta },
      mood: {
        hook: ["#EFE7FF", "#FFF0E6", KT.lilac],
        gosok: ["#F2FBD9", "#FFF0E0", KT.leaf],
        salah: ["#D9CCFF", KT.lilac, K.pink],
        akibat: ["#FFE6E3", "#F4EEFF", K.red],
        sebab: ["#EFE7FF", "#FFF4EC", KT.lilac],
        cara: ["#E3F8F1", "#F3EEFF", K.teal],
        dokter: ["#FFEDE6", "#EFE7FF", K.red],
        cta: ["#EAE2FF", "#E3F8F1", KT.lilac],
      },
      chapters: [["MASALAH", "hook"], ["KEBIASAAN", "gosok"], ["AKIBAT", "akibat"], ["PENYEBAB", "sebab"], ["SOLUSI", "cara"], ["DOKTER", "dokter"], ["KAMU?", "cta"]],
      hits: [["0", 0.07, 12], ["jeruk", 0.04, 9], ["salah", 0.05, 0], ["gelap", 0.025, 6], ["open1", 0.015, 4], ["open2", 0.02, 5], ["open3", 0.045, 11], ["dokter", 0.02, 5], ["komen", 0.04, 9]],
      brand: ["BODY CARE", "101"],
      accent: KT.lilac,
      pill: KT.lilac,
      lead: { iris: [KT.lilac, K.yellow], stripes: [K.teal, KT.lilac], liquid: [KT.peach, KT.lilac] },
    }}
  />
);
