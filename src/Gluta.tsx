// "Sebulan Pakai Sabun Gluta Kok Nggak Putih?" — alur jerawat/cakey v2, 60 fps
// Timeline: src/gluta.json (scripts/build_gluta.py). Audio: public/gluta_audio.wav (make_edu_audio.py src/gluta.json)
import React from "react";
import data from "./gluta.json";
import { K } from "./cakey/kit";
import { Shell, ShellData } from "./body/Shell";
import { Akibat, Cara, Cari, Cta, GL, Hook, Salah, Sebab, Stop } from "./gluta/scenes";

export const Gluta: React.FC = () => (
  <Shell
    cfg={{
      data: data as unknown as ShellData,
      scenes: { hook: Hook, cari: Cari, salah: Salah, akibat: Akibat, sebab: Sebab, cara: Cara, stop: Stop, cta: Cta },
      mood: {
        hook: ["#FFE6F1", "#E3F8FB", GL.pink],
        cari: ["#FFF0DD", "#FFE6F1", K.orange],
        salah: ["#C9F3F8", GL.aqua, K.pink],
        akibat: ["#EEF1F5", "#FFE6EA", K.red],
        sebab: ["#E3F8FB", "#FFF0F6", GL.aqua],
        cara: ["#DFF8F0", "#E8F8FC", K.teal],
        stop: ["#FFE8E6", "#FFF4EC", K.red],
        cta: ["#FFE6F1", "#DFF6FA", GL.pink],
      },
      chapters: [["MASALAH", "hook"], ["KEBIASAAN", "cari"], ["AKIBAT", "akibat"], ["ALASAN", "sebab"], ["SOLUSI", "cara"], ["STOP", "stop"], ["KAMU?", "cta"]],
      hits: [["0", 0.07, 12], ["nendang", 0.04, 9], ["salah", 0.05, 0], ["ginjal", 0.03, 7], ["open1", 0.015, 4], ["open2", 0.02, 5], ["open3", 0.045, 11], ["stop", 0.035, 8], ["komen", 0.04, 9]],
      brand: ["BODY CARE", "101"],
      accent: GL.aqua,
      pill: GL.pink,
      lead: { iris: [GL.pink, GL.aqua], stripes: [GL.aqua, K.yellow], liquid: [GL.aqua, GL.pink] },
    }}
  />
);
