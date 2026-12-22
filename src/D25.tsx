// "Foundation Berubah Gelap" versi 2.5D, versi lengkap 59 dtk. Timeline: src/d25.json (scripts/build_d25.py)
import React from "react";
import data from "./d25.json";
import { Shell, ShellData } from "./body/Shell";
import { C } from "./d25/depth";
import { Beli, Hook, Oks, Pantul, Pasir, Sebum } from "./d25/ref";
import { Jeruk, Pilih, PollScene, Tes, Under } from "./d25/steps";
import { Salah } from "./d25/scenes";

const m: [string, string, string] = ["#FFE4EE", "#FFF6F9", C.pink];
export const D25: React.FC = () => (
  <Shell
    cfg={{
      data: data as unknown as ShellData,
      scenes: { hook: Hook, beli: Beli, salah: Salah, oks: Oks, sebum: Sebum, pantul: Pantul, pasir: Pasir, tes: Tes, under: Under, pilih: Pilih, jeruk: Jeruk, poll: PollScene },
      mood: { hook: m, beli: m, salah: m, oks: m, sebum: m, pantul: m, pasir: m, tes: m, under: m, pilih: m, jeruk: m, poll: m },
      chapters: [["MASALAH", "hook"], ["KEBIASAAN", "beli"], ["PENYEBAB", "oks"], ["ANALOGI", "pasir"], ["SOLUSI", "tes"], ["KAMU?", "poll"]],
      hits: [["0", 0.06, 8], ["gelap", 0.02, 4], ["oren", 0.025, 5], ["salah", 0.07, 16], ["nggak", 0.04, 10], ["bisa", 0.025, 4], ["gelap2", 0.03, 7], ["gelap3", 0.03, 6], ["rahang", 0.02, 3], ["kering", 0.03, 5], ["jeruk", 0.05, 11], ["vanila", 0.025, 4], ["atau", 0.04, 8]],
      brand: ["MAKEUP 101", "FOUNDATION"], accent: C.pink, pill: C.pink,
      lead: { iris: [C.pink, "#7C5BB8"], stripes: [C.plum, "#FFE3A0"], liquid: ["#5B5BD6", "#5FE0F0"] },
    }}
  />
);
