// "Lotion Pencerah Habis 2 Botol Kok Gitu-Gitu Aja?" — alur jerawat/cakey v2, 60 fps
// Timeline: src/lotion.json (scripts/build_lotion.py). Audio: public/lotion_audio.wav (make_edu_audio.py src/lotion.json)
import React from "react";
import data from "./lotion.json";
import { K } from "./cakey/kit";
import { Shell, ShellData } from "./body/Shell";
import { Akibat, Bertahap, Cara, Cta, Hook, LT, Salah, Sebab, Tebal } from "./lotion/scenes";

export const Lotion: React.FC = () => (
  <Shell
    cfg={{
      data: data as unknown as ShellData,
      scenes: { hook: Hook, tebal: Tebal, salah: Salah, akibat: Akibat, sebab: Sebab, cara: Cara, bertahap: Bertahap, cta: Cta },
      mood: {
        hook: ["#FFEADF", "#FFF7EE", LT.peach],
        tebal: ["#FFF3E2", "#FFE6DA", K.orange],
        salah: ["#FFE0CC", LT.peach, K.pink],
        akibat: ["#FFE8E4", "#FFF6EE", K.red],
        sebab: ["#FFEDE2", "#FFF8F0", LT.peach],
        cara: ["#DDF7EE", "#FFF4EA", LT.mint],
        bertahap: ["#E2F7EF", "#FFEFE6", LT.mint],
        cta: ["#FFF1D9", "#ECE6FF", LT.peach],
      },
      chapters: [["MASALAH", "hook"], ["KEBIASAAN", "tebal"], ["AKIBAT", "akibat"], ["KESALAHAN", "sebab"], ["SOLUSI", "cara"], ["INGAT", "bertahap"], ["KAMU?", "cta"]],
      hits: [["0", 0.07, 12], ["cepet", 0.04, 9], ["salah", 0.05, 0], ["lengket", 0.025, 6], ["open1", 0.015, 4], ["open2", 0.02, 5], ["open3", 0.045, 11], ["stop", 0.03, 7], ["komen", 0.04, 9]],
      brand: ["BODY CARE", "101"],
      accent: LT.peach,
      pill: LT.peach,
      lead: { iris: [LT.peach, LT.mint], stripes: [LT.mint, K.yellow], liquid: [LT.mint, LT.peach] },
    }}
  />
);
