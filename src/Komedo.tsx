// "Komedo Hidung Balik Lagi" — tema mint/aqua kamar mandi, 60 fps. Timeline: src/komedo.json (scripts/build_komedo.py)
import React from "react";
import data from "./komedo.json";
import { K } from "./cakey/kit";
import { Shell, ShellData } from "./body/Shell";
import { Fil, Habit, Hook, KM, PollScene, Pori, Punch, Salah, Step } from "./komedo/scenes";

export const Komedo: React.FC = () => (
  <Shell
    cfg={{
      data: data as unknown as ShellData,
      scenes: { hook: Hook, habit: Habit, salah: Salah, pori: Pori, fil: Fil, step: Step, punch: Punch, poll: PollScene },
      mood: {
        hook: ["#D9F7EF", "#F2FCFF", KM.teal],
        habit: ["#E2F6FF", "#EFFFFA", KM.teal],
        salah: ["#E0FAF3", "#F4FFFC", KM.teal],
        pori: ["#FFF0EE", "#F3FFFB", KM.red],
        fil: ["#E6F4FF", "#F1FFFB", KM.teal],
        step: ["#DDF8F0", "#F5FDFF", KM.teal],
        punch: ["#FFF8DC", "#EAFBF5", KM.oil2],
        poll: ["#E2F7FF", "#F4FFFB", KM.teal],
      },
      chapters: [["MASALAH", "hook"], ["KEBIASAAN", "habit"], ["PENYEBAB", "fil"], ["SOLUSI", "step"], ["VOTE", "poll"]],
      hits: [["0", 0.07, 12], ["eh", 0.03, 7], ["salah", 0.05, 0], ["melar", 0.03, 5], ["bukan", 0.025, 5], ["satu", 0.02, 4], ["dua", 0.02, 4], ["dan3", 0.03, 7], ["kerja", 0.04, 8]],
      brand: ["SKINCARE 101", "KOMEDO"],
      accent: KM.teal,
      pill: KM.teal,
      lead: { iris: [KM.teal, KM.aqua], stripes: [KM.teal, K.yellow], liquid: [KM.aqua, KM.teal] },
    }}
  />
);
