// "BIBIR KERING MAKIN PECAH-PECAH" — adegan. Tema peach/coral, luar ruangan berangin.
// Karakter: Sari (kuncir kuda), baju/pose/ekspresi beda tiap adegan. Semua animasi dipicu waktu kata (EV).
import React from "react";
import { AbsoluteFill } from "remotion";
import data from "../bibir.json";
import { Card, E, K, SANS, SERIF, Spark, Stage2, Title2, ip, spr } from "../cakey/kit";
import { Burst, CommentSticker, LockStrip, Poll, SalahScene } from "../body/common";
import { Ex, Look2, SARI } from "../fpink/chars2";
import {
  BB, BalmPot, BalmStick, BigLips, Drop, Enzyme, Girl, Hand, INK, IceCream, LipSkin, Moon, NoSign, Note, Outdoor, Steam, Sun, Tag, Viewfinder,
  Zzz, mix,
} from "./kit";

type P = { t: number };
const EV = data.ev as Record<string, number>;
const ST = Object.fromEntries(data.scenes.map((s) => [s.id, s.s])) as Record<string, number>;
const EN = Object.fromEntries(data.scenes.map((s) => [s.id, s.e])) as Record<string, number>;
export { BB };

// identitas SARI (kuncir kuda, rambut gelap, iris cokelat); baju beda per adegan, ikat kepala hanya bila cocok
const BASE = { hairStyle: SARI.hairStyle, hair: SARI.hair, iris: SARI.iris, skin: BB.skin, earring: "none" as const };
const LOOK: Record<string, Look2> = {
  hook: { ...BASE, id: "bh", outfit: "cardigan", top: "#FFF4E6", pattern: "#FFB38A", clip: K.yellow },
  kupas: { ...BASE, id: "bk", outfit: "hoodie", top: "#7FD6C0", earring: "none" },
  luka: { ...BASE, id: "bl", outfit: "blouse", top: "#CDB8FF" },
  uap: { ...BASE, id: "bu", outfit: "tee", top: "#FFC93C", pattern: BB.coral, glasses: true },
  siklus: { ...BASE, id: "bs", outfit: "cardigan", top: "#FFFFFF", pattern: "#FF8A75" },
  s1: { ...BASE, id: "b1", outfit: "tee", top: "#8FC8FF", pattern: "#FFFFFF", earring: "star" },
  s2: { ...BASE, id: "b2", outfit: "pajama", top: "#9DB0FF", pattern: "#FFE08A", eyemask: "#FF9EB5", earring: "none" },
  s3: { ...BASE, id: "b3", outfit: "blouse", top: "#FFE08A", sunhat: BB.coral },
  es: { ...BASE, id: "be", outfit: "cardigan", top: "#FFFFFF", pattern: "#9BE0C9" },
};
const lerp = (a: number, b: number, p: number) => a + (b - a) * p;
const win = (t: number, a: number, b: number, f = 0.2) => ip(t, [a - f, a, b - f, b], [0, 1, 1, 0]);

/** wadah lingkaran kaca pembesar berisi bibir */
const Bubble: React.FC<{ x: number; y: number; r: number; s: number; id: string; children: React.ReactNode; handle?: boolean; ring?: string }> = ({
  x, y, r, s, id, children, handle, ring = "#fff",
}) =>
  s > 0.01 ? (
    <g transform={`translate(${x} ${y}) scale(${s})`}>
      {handle ? (
        <g transform="rotate(45)">
          <rect x={r - 6} y={-22} width={110} height={44} rx={20} fill={INK} />
          <rect x={r + 2} y={-15} width={94} height={30} rx={14} fill={BB.coral} />
          <rect x={r + 14} y={-11} width={70} height={7} rx={3.5} fill="#fff" opacity={0.5} />
        </g>
      ) : null}
      <circle r={r + 14} fill={INK} transform="translate(0 8)" />
      <circle r={r + 14} fill={ring} stroke={INK} strokeWidth={6} />
      <clipPath id={`bub${id}`}>
        <circle r={r} />
      </clipPath>
      <g clipPath={`url(#bub${id})`}>{children}</g>
      <circle r={r} fill="none" stroke={INK} strokeWidth={4} />
      <path d={`M${-r * 0.7} ${-r * 0.35} A${r * 0.8} ${r * 0.8} 0 0 1 ${-r * 0.2} ${-r * 0.78}`} fill="none" stroke="#fff" strokeWidth={10} strokeLinecap="round" opacity={0.7} />
    </g>
  ) : null;

// ================================================================== 1. HOOK: close-up bibir pecah sejak frame 0 -> tarik mundur ke karakter
export const Hook: React.FC<P> = ({ t }) => {
  const pB = ip(t, [EV.ada - 0.15, EV.ada + 0.35], [0, 1], E.io);
  const lp = ip(t, [EV.jilat - 0.08, EV.jilat + 0.8], [0, 1]);
  const lick = lp > 0 && lp < 1 ? lp : -1;
  const wet = ip(t, [EV.jilat, EV.jilat + 0.4, EV.malah, EV.pecah], [0, 1, 0.9, 0]);
  const widen = ip(t, [EV.pecah - 0.05, EV.pecah + 0.3], [0, 1], E.back);
  const lipsP = { t, dry: 1, crack: 0.78 + 0.22 * widen, widen, flake: 0.7 + widen * 0.3, wet, lick };
  const hot = ip(t, [EV.ketiga - 0.1, EV.ketiga + 0.12], [0, 1]);
  const shakeA = Math.exp(-Math.max(0, t - EV.pecah) * 7) * (t > EV.pecah ? 1 : 0);
  const sh = Math.sin(t * 70) * 10 * shakeA;
  // fase B: karakter
  const cin = spr(t, EV.ada - 0.05, 11, 170);
  const licking = t > EV.biar2 - 0.1 && t < EV.lagi + 0.3;
  const ex: Ex = {
    t, wind: 1, lips: 1, brow: t > EV.ketiga - 0.1 ? "up" : "worry",
    eyes: t > EV.ketiga - 0.1 ? "shock" : "open", look: t > EV.ketiga - 0.1 ? [10, 10] : [12, -4],
    mouth: licking ? "lick" : t > EV.ketiga - 0.1 ? "o" : "wavy", tongue: Math.sin(t * 9),
  };
  return (
    <AbsoluteFill>
      <Stage2>
        <Outdoor t={t} wind={1} />
        {/* ---- fase A: kartu close-up kamera */}
        {pB < 0.99 ? (
          <g transform={`translate(${lerp(540, 770, pB) + sh} ${lerp(863, 790, pB)}) scale(${lerp(1, 0.38, pB)})`} opacity={1 - pB}>
            <rect x={-430} y={-245} width={860} height={490} rx={44} fill={INK} transform="translate(0 10)" />
            <clipPath id="hkcard">
              <rect x={-430} y={-245} width={860} height={490} rx={44} />
            </clipPath>
            <g clipPath="url(#hkcard)">
              <LipSkin w={860} h={490} id="hk" />
              <g transform="translate(0 26) scale(1.28)">
                <BigLips id="hk" {...lipsP} />
              </g>
              {/* serpihan kering terbawa angin */}
              {Array.from({ length: 7 }, (_, i) => {
                const ph = (t * 0.7 + i / 7) % 1;
                return (
                  <g key={i} transform={`translate(${-100 + ph * 520} ${60 - ph * 160 + Math.sin(ph * 8 + i) * 20}) rotate(${ph * 400})`} opacity={Math.sin(ph * Math.PI) * 0.9}>
                    <path d="M0 0 L12 -4 L18 2 L10 8 Z" fill="#F7DED7" stroke="#B9817E" strokeWidth={2} />
                  </g>
                );
              })}
            </g>
            <rect x={-430} y={-245} width={860} height={490} rx={44} fill="none" stroke={INK} strokeWidth={6} />
            <g transform="translate(-430 -245)">
              <Viewfinder t={t} x={0} y={0} w={860} h={490} label="ZOOM 4x" />
            </g>
          </g>
        ) : null}
        <Tag x={250} y={672} text="KERING" bg={K.ink} s={spr(t, EV.kering - 0.05, 9, 260) * (1 - pB)} rot={-5} />
        <Tag x={808} y={676} text="DIJILAT" bg={BB.blue} s={spr(t, EV.jilat - 0.05, 9, 260) * (1 - pB)} rot={4} />
        <Tag x={540} y={1062} text="PECAH-PECAH!" bg={K.red} size={36} s={spr(t, EV.pecah - 0.02, 8, 300) * (1 - pB)} rot={-3} />
        <Burst t={t} t0={EV.pecah} x={540} y={900} n={12} r={260} c={K.yellow} />
        {/* ---- fase B: karakter (cardigan, rambut tertiup angin) + lingkaran close-up */}
        {cin > 0.01 ? (
          <g>
            <clipPath id="hkchar">
              <rect x={0} y={560} width={1080} height={566} />
            </clipPath>
            <g clipPath="url(#hkchar)">
              <g transform={`translate(${300 - (1 - cin) * 500} ${905 + Math.sin(t * 2.2) * 5}) scale(0.8) rotate(${Math.sin(t * 1.6) * 2})`}>
                <Girl l={LOOK.hook} ex={ex} L={{ to: [-26, 126], pose: "point", hr: -6 }} R={{ to: [170, 330], pose: "fist" }} />
              </g>
            </g>
            <Bubble x={770} y={790} r={160} s={spr(t, EV.ada + 0.05, 10, 210)} id="hkb" handle>
              <LipSkin w={360} h={360} id="hkb" />
              <g transform="translate(0 20) scale(0.56)">
                <BigLips id="hkb" t={t} dry={1} crack={1} widen={1} flake={1} />
              </g>
            </Bubble>
            <Tag x={790} y={980} text="PECAH" bg={K.red} s={spr(t, EV.ada + 0.25, 9, 240)} rot={5} size={24} />
          </g>
        ) : null}
        <LockStrip t={t} hot={hot} color={BB.coral} title="3 HAL" sub={["biar bibir nggak kering lagi", "no. 3 paling sering di-skip"]} />
        <CommentSticker t={t} t0={EV.ketiga + 0.3} x={600} y={1058} text="Tebak no. 3 apa?" word="" line2="tulis tebakanmu di komen" color={BB.coral} tail="down" />
      </Stage2>
      <Title2 t={t} t0={-1} kicker="BIBIR KERING?" lines={[["Dijilat", "malah"], [{ i: "pecah-pecah!" }]]} color={BB.coral} hl={BB.coral2} />
    </AbsoluteFill>
  );
};

// ================================================================== 2. KEBIASAAN: mengupas kulit bibir pakai jari, malu ngaku
export const Kupas: React.FC<P> = ({ t }) => {
  const s0 = ST.kupas;
  const pull = ip(t, [EV.kulit - 0.1, EV.kulit + 0.45], [0, 1], E.io);
  const ngaku = t > EV.ngaku - 0.1;
  const hand: [number, number] = [lerp(40, 128, pull), lerp(120, 168, pull)];
  const ex: Ex = ngaku
    ? { t, wind: 1, lips: 1, eyes: t > EV.ketik ? "side" : "happy", look: [-12, 4], blush: spr(t, EV.ngaku, 8, 200), mouth: "wavy", brow: "worry" }
    : { t, wind: 1, lips: 1, eyes: "half", look: [6, 10], mouth: "flat", brow: "normal" };
  const scratch = ngaku ? Math.sin(t * 16) * 10 : 0;
  return (
    <AbsoluteFill>
      <Stage2>
        <Outdoor t={t} wind={1} hill="#CFEFE3" hill2="#E6F7F0" leaf={BB.coral} />
        <clipPath id="kpchar">
          <rect x={0} y={560} width={1080} height={670} />
        </clipPath>
        <g clipPath="url(#kpchar)">
          <g transform={`translate(380 ${960 + Math.sin(t * 2) * 4}) scale(0.95) rotate(${ngaku ? -4 + Math.sin(t * 3) * 1.5 : 2})`}>
            <Girl
              l={{ ...LOOK.kupas, sweat: ngaku }}
              ex={ex}
              R={{
                to: hand, pose: "pinch", hr: -170,
                hold: pull > 0.05 ? (
                  <g transform="translate(64 6) rotate(20)">
                    <path d="M-10 -4 L10 -7 L14 2 L4 7 L-9 5 Z" fill="#F7DED7" stroke="#B9817E" strokeWidth={2.5} strokeLinejoin="round" />
                  </g>
                ) : undefined,
              }}
              L={ngaku ? { to: [-150 + scratch, -110], pose: "open", hr: -20 } : { to: [-180, 330], pose: "fist" }}
            />
          </g>
        </g>
        {/* kaca pembesar: kulit terkelupas */}
        <Bubble x={770} y={760} r={140} s={spr(t, s0 + 0.15, 10, 200)} id="kpb" handle ring={BB.mint2}>
          <LipSkin w={320} h={320} id="kpb" />
          <g transform="translate(-10 0) scale(0.55)">
            <BigLips id="kpb" t={t} dry={1} crack={0.8} flake={0.8} peel={pull} />
          </g>
          {/* ujung jari mencubit */}
          <g transform={`translate(${30 + pull * 50} ${30 - pull * 80}) rotate(-30)`}>
            <rect x={-6} y={-46} width={44} height={30} rx={15} fill={BB.skin} stroke={INK} strokeWidth={4} />
            <rect x={-2} y={-2} width={44} height={30} rx={15} fill={BB.skin} stroke={INK} strokeWidth={4} />
            <path d="M28 -40 Q36 -32 30 -24" fill="none" stroke={INK} strokeWidth={2.5} opacity={0.5} />
          </g>
        </Bubble>
        <Tag x={770} y={945} text="KUPAS!" bg={K.red} s={spr(t, EV.kupas - 0.05, 9, 260)} rot={-4} />
        <Tag x={760} y={1030} text="PAKAI TANGAN?!" bg={BB.coral} size={26} s={spr(t, EV.tangan - 0.05, 9, 260)} rot={3} />
        <Burst t={t} t0={EV.kulit + 0.3} x={820} y={700} n={8} r={110} c={BB.coral} />
        {/* NGAKU! gelembung malu */}
        {(() => {
          const p = spr(t, EV.ngaku - 0.05, 8, 260);
          if (p < 0.01) return null;
          return (
            <g transform={`translate(640 650) scale(${p}) rotate(${Math.sin(t * 6) * 4})`}>
              <path d="M-90 -36 Q-90 -60 -66 -60 L66 -60 Q90 -60 90 -36 L90 10 Q90 34 66 34 L-20 34 L-46 62 L-40 34 L-66 34 Q-90 34 -90 10 Z" fill="#fff" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
              <text y={-4} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={36} fill={BB.coral}>
                ehehe..
              </text>
            </g>
          );
        })()}
        <CommentSticker t={t} t0={EV.ngaku + 0.3} t1={ST.salah} x={330} y={1172} text="Kamu pernah juga?" word="PERNAH" color={BB.coral} rot={-3} />
      </Stage2>
      <Title2 t={t} t0={s0 - 0.05} kicker="KEBIASAAN" lines={[["Kulit bibir"], [{ i: "dikupas?" }]]} color={BB.coral} hl={BB.coral2} />
    </AbsoluteFill>
  );
};

// ================================================================== 3. SALAH!
export const Salah: React.FC<P> = ({ t }) => (
  <AbsoluteFill>
    <SalahScene t={t} t0={EV.salah - 0.02} sub="bibir bisa luka!" bg={["#FFD5CC", BB.coral]} ray={["#FF8E80", "#FFB3A8"]} dot={K.yellow} />
  </AbsoluteFill>
);

// ================================================================== 4. LUKA: retakan terbuka + tetes kecil merah; karakter kaget tutup mulut
export const Luka: React.FC<P> = ({ t }) => {
  const s0 = ST.luka;
  const widen = ip(t, [EV.luka - 0.08, EV.luka + 0.3], [0.4, 1.3], E.back);
  const blood = ip(t, [EV.berdarah - 0.05, EV.berdarah + 0.75], [0, 1]);
  const cin = spr(t, s0 + 0.15, 10, 220);
  return (
    <AbsoluteFill>
      <Stage2>
        <Outdoor t={t} wind={0.6} />
        <g transform={`translate(540 868) scale(${0.96 + spr(t, s0, 10, 200) * 0.04})`}>
          <rect x={-410} y={-220} width={820} height={440} rx={44} fill={INK} transform="translate(0 10)" />
          <clipPath id="lkcard">
            <rect x={-410} y={-220} width={820} height={440} rx={44} />
          </clipPath>
          <g clipPath="url(#lkcard)">
            <LipSkin w={820} h={440} id="lk" />
            <g transform="translate(0 10) scale(1.18)">
              <BigLips id="lk" t={t} dry={1} crack={1} widen={widen} flake={0.8} blood={blood} />
            </g>
            <g transform="translate(-90 160)" opacity={ip(t, [EV.luka, EV.luka + 0.2], [0, 1])}>
              {[0, 1, 2, 3].map((i) => (
                <path key={i} d="M0 0 L0 -26" stroke="#fff" strokeWidth={6} strokeLinecap="round" transform={`rotate(${-60 + i * 40}) translate(0 ${-60 - Math.sin(t * 9 + i) * 6})`} />
              ))}
            </g>
          </g>
          <rect x={-410} y={-220} width={820} height={440} rx={44} fill="none" stroke={INK} strokeWidth={6} />
        </g>
        <Tag x={780} y={1128} text="LUKA" bg={K.red} s={spr(t, EV.luka - 0.03, 8, 280)} rot={-4} />
        <Tag x={760} y={1200} text="BERDARAH" bg={BB.lipD} s={spr(t, EV.berdarah - 0.03, 8, 280)} rot={3} size={26} />
        <clipPath id="lkchar">
          <rect x={0} y={900} width={1080} height={330} />
        </clipPath>
        <g clipPath="url(#lkchar)">
          <g transform={`translate(${210 - (1 - cin) * 300} ${1100 + Math.sin(t * 14) * 2 * cin}) scale(0.48)`}>
            <Girl l={LOOK.luka} ex={{ t, wind: 0.6, eyes: "shock", brow: "worry", mouth: "o", blush: 0.3 }} L={{ to: [-24, 122], pose: "flat", hr: -10 }} R={{ to: [24, 128], pose: "flat", hr: 10 }} />
          </g>
        </g>
      </Stage2>
      <Title2 t={t} t0={s0 - 0.05} kicker="AKIBATNYA" lines={[["Bibir bisa"], [{ i: "luka & berdarah" }]]} color={K.red} hl={BB.coral2} />
    </AbsoluteFill>
  );
};

// ================================================================== 5. TERNYATA: air liur menguap bawa kelembapan -> enzim bikin iritasi
export const Uap: React.FC<P> = ({ t }) => {
  const s0 = ST.uap;
  const pB = ip(t, [EV.ada2 - 0.2, EV.ada2 + 0.35], [0, 1], E.io);
  const lp = ip(t, [EV.liur - 0.15, EV.liur + 0.55], [0, 1]);
  const wet = ip(t, [EV.liur, EV.liur + 0.4, EV.menguap + 0.2, EV.kelembapan + 0.6], [0, 1, 1, 0]);
  const dry = ip(t, [EV.menguap, EV.kelembapan + 0.6], [0.35, 1]);
  const lvl = ip(t, [EV.menguap, EV.kelembapan + 0.7], [0.9, 0.18], E.io);
  const irr = ip(t, [EV.iritasi - 0.25, EV.iritasi + 0.35], [0, 1]);
  const cx = lerp(390, 540, pB), cy = lerp(880, 880, pB), sc = lerp(0.72, 1, pB);
  const fadeA = 1 - pB;
  const enz = [[-250, -60], [250, -70], [-170, 120], [190, 120]];
  return (
    <AbsoluteFill>
      <Stage2>
        <Outdoor t={t} wind={0.8} hill="#DDEFFF" hill2="#EEF6FF" leaf={BB.blue} />
        <g transform={`translate(${cx} ${cy}) scale(${sc})`}>
          <rect x={-430} y={-230} width={860} height={460} rx={46} fill={INK} transform="translate(0 10)" />
          <clipPath id="uacard">
            <rect x={-430} y={-230} width={860} height={460} rx={46} />
          </clipPath>
          <g clipPath="url(#uacard)">
            <LipSkin w={860} h={460} id="ua" />
            <g transform="translate(0 20) scale(1.12)">
              <BigLips id="ua" t={t} dry={dry} crack={dry * 0.6} flake={dry * 0.5} wet={wet} lick={lp > 0 && lp < 1 ? lp : -1} irr={irr} />
            </g>
          </g>
          <rect x={-430} y={-230} width={860} height={460} rx={46} fill="none" stroke={INK} strokeWidth={6} />
          {/* enzim menggigit */}
          {enz.map(([x, y], i) => {
            const p = spr(t, EV.enzim - 0.05 + i * 0.12, 9, 240);
            if (p < 0.01) return null;
            const go = ip(t, [EV.pencernaan - 0.1 + i * 0.08, EV.pencernaan + 0.4 + i * 0.08], [0, 1], E.io);
            const tx = x * (1 - go * 0.45), ty = y * (1 - go * 0.55) + 20;
            return (
              <g key={i} transform={`translate(${tx} ${ty + Math.sin(t * 7 + i) * 5}) scale(${p * (x < 0 ? -1 : 1)}, ${p})`}>
                <Enzyme t={t + i * 0.3} s={1.1} chomp={go} c={["#9C6BFF", "#FF8A3D", "#13B5A3", "#FF4F8B"][i]} />
              </g>
            );
          })}
        </g>
        {/* uap naik membawa tetes air (fase A) */}
        {fadeA > 0.01 ? (
          <g opacity={fadeA}>
            {Array.from({ length: 8 }, (_, i) => {
              const st = EV.menguap - 0.1 + i * 0.22;
              const p = (t - st) / 1.6;
              return <Steam key={i} p={p} x={250 + (i % 4) * 90} y={860} s={0.9} drop={st + 0.2 > EV.bawa - 0.4} seed={i} />;
            })}
            {/* meter kelembapan (tanpa angka) */}
            {(() => {
              const p = spr(t, EV.menguap - 0.2, 11, 180);
              const X0 = 110, W = 560, Y = 1132;
              return (
                <g transform={`translate(0 ${(1 - p) * 60})`} opacity={p}>
                  <rect x={X0} y={Y} width={W} height={46} rx={23} fill={INK} transform="translate(0 6)" />
                  <rect x={X0} y={Y} width={W} height={46} rx={23} fill="#fff" stroke={INK} strokeWidth={4} />
                  <clipPath id="uamet">
                    <rect x={X0} y={Y} width={W} height={46} rx={23} />
                  </clipPath>
                  <g clipPath="url(#uamet)">
                    <rect x={X0} y={Y} width={W * lvl} height={46} fill={mix(K.red, BB.blue, lvl)} />
                    <rect x={X0 + ((t * 0.5) % 1.2) * W} y={Y} width={30} height={46} fill="#fff" opacity={0.35} transform={`skewX(-20)`} />
                  </g>
                  <g transform={`translate(${X0 - 4} ${Y + 23})`}>
                    <Drop s={0.9} />
                  </g>
                  <text x={X0 + 40} y={Y + 32} fontFamily={SANS} fontWeight={900} fontSize={24} fill={INK}>
                    kelembapan bibir
                  </text>
                  <text x={X0 + W - 16} y={Y + 32} textAnchor="end" fontFamily={SANS} fontWeight={900} fontSize={22} fill={lvl < 0.4 ? "#fff" : INK}>
                    {lvl < 0.4 ? "KERING" : "LEMBAP"}
                  </text>
                </g>
              );
            })()}
            {/* karakter mikir (kaos + kacamata), telunjuk di dagu */}
            <clipPath id="uachar">
              <rect x={700} y={860} width={380} height={370} />
            </clipPath>
            <g clipPath="url(#uachar)">
              <g transform={`translate(${845 + (1 - spr(t, s0 + 0.3, 10, 200)) * 300} 1040) scale(0.5) rotate(${-6 + Math.sin(t * 1.5) * 3})`}>
                <Girl l={LOOK.uap} ex={{ t, wind: 0.8, eyes: "open", look: [-10, -12], brow: t > EV.kelembapan ? "up" : "normal", mouth: t > EV.kelembapan ? "o" : "pout" }} R={{ to: [30, 160], pose: "point", hr: -80 }} L={{ to: [-170, 330], pose: "fist" }} />
              </g>
            </g>
            {(() => {
              const p = spr(t, s0 + 0.5, 9, 220);
              return p > 0.01 ? (
                <g transform={`translate(860 820) scale(${p})`}>
                  <circle cx={-40} cy={44} r={9} fill="#fff" stroke={INK} strokeWidth={3} />
                  <circle cx={-22} cy={24} r={13} fill="#fff" stroke={INK} strokeWidth={3} />
                  <ellipse rx={52} ry={40} fill="#fff" stroke={INK} strokeWidth={4} />
                  <text y={22} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={60} fill={BB.coral} transform={`rotate(${Math.sin(t * 5) * 8})`}>
                    ?
                  </text>
                </g>
              ) : null;
            })()}
          </g>
        ) : null}
        <Tag x={300} y={668} text="AIR LIUR" bg={BB.blue} s={spr(t, EV.liur - 0.05, 9, 260) * fadeA} rot={-4} />
        <Tag x={560} y={668} text="MENGUAP" bg={K.ink} s={spr(t, EV.menguap - 0.05, 9, 260) * fadeA} rot={3} />
        <Tag x={300} y={1162} text="ENZIM" bg={K.purple} s={spr(t, EV.enzim - 0.05, 9, 260)} rot={-4} />
        <Tag x={760} y={1162} text="IRITASI" bg={K.red} s={spr(t, EV.iritasi - 0.05, 9, 260)} rot={4} />
        <Burst t={t} t0={EV.enzim} x={540} y={880} n={10} r={240} c={K.purple} />
        <Note y={1228} />
      </Stage2>
      <div style={{ opacity: 1 - pB }}>
        <Title2 t={t} t0={s0 - 0.05} kicker="TERNYATA..." lines={[["Air liur"], [{ i: "cepat menguap" }]]} color={BB.blue} hl={BB.blue2} />
      </div>
      {pB > 0.01 ? (
        <div style={{ opacity: pB }}>
          <Title2 t={t} t0={EV.ada2 - 0.1} kicker="PLUS" lines={[["Ada", { i: "enzim" }], ["pencernaan"]]} color={K.purple} hl={K.lilac} />
        </div>
      ) : null}
    </AbsoluteFill>
  );
};

// ================================================================== 6. LINGKARAN SETAN: jilat -> kering -> jilat
export const Siklus: React.FC<P> = ({ t }) => {
  const s0 = ST.siklus;
  const C = [540, 905], R = 232;
  const spin = t * 50 + ip(t, [EV.lingkaran - 0.2, EV.setan + 0.3], [0, 260], E.io);
  const n1 = spr(t, EV.makin1 - 0.05, 8, 260), n2 = spr(t, EV.makin2 - 0.05, 8, 260);
  const hot1 = win(t, EV.makin1, EV.makin2), hot2 = t > EV.makin2 - 0.05 ? 1 : 0;
  const setan = t > EV.setan - 0.05;
  const ex: Ex = setan
    ? { t, wind: 0.5, lips: 1, eyes: "spiral", mouth: "wavy", brow: "worry" }
    : t > EV.makin2 - 0.05
      ? { t, wind: 0.5, lips: 1, eyes: "teary", brow: "worry", mouth: "frown" }
      : { t, wind: 0.5, lips: 0.7, eyes: "half", brow: "angry", mouth: "lick", tongue: Math.sin(t * 10) };
  const dot = (spin * Math.PI) / 180;
  return (
    <AbsoluteFill>
      <Stage2>
        <Outdoor t={t} wind={0.5} clouds={false} />
        <g transform={`translate(${C[0]} ${C[1]})`}>
          <circle r={R + 46} fill="#fff" opacity={0.5} />
          {/* tanduk + ekor setan di cincin */}
          {setan ? (
            <g transform={`scale(${spr(t, EV.setan - 0.02, 8, 300)})`}>
              {[-1, 1].map((sd) => (
                <path key={sd} transform={`translate(${sd * 96} ${-R + 6}) scale(${sd} 1)`} d="M-24 10 Q-30 -40 10 -70 Q-4 -30 22 8 Z" fill={K.red} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
              ))}
              <path d={`M${R - 20} ${60} Q${R + 60} 120 ${R + 20} 180`} fill="none" stroke={INK} strokeWidth={12} strokeLinecap="round" />
              <path d={`M${R - 20} ${60} Q${R + 60} 120 ${R + 20} 180`} fill="none" stroke={K.red} strokeWidth={6} strokeLinecap="round" />
              <path d={`M${R + 20} 180 l-24 -4 l18 -22 Z`} transform={`rotate(10 ${R + 20} 180)`} fill={K.red} stroke={INK} strokeWidth={4} strokeLinejoin="round" />
            </g>
          ) : null}
          {/* panah melingkar berputar */}
          <g transform={`rotate(${spin})`}>
            {[0, 180].map((a) => (
              <g key={a} transform={`rotate(${a})`}>
                <path d={`M${R} 0 A${R} ${R} 0 0 1 ${R * Math.cos(2.4)} ${R * Math.sin(2.4)}`} fill="none" stroke={INK} strokeWidth={22} strokeLinecap="round" />
                <path d={`M${R} 0 A${R} ${R} 0 0 1 ${R * Math.cos(2.4)} ${R * Math.sin(2.4)}`} fill="none" stroke={setan ? K.red : BB.coral} strokeWidth={12} strokeLinecap="round" />
                <g transform={`rotate(${(2.4 * 180) / Math.PI}) translate(${R} 0) rotate(90)`}>
                  <path d="M-30 -8 L0 30 L30 -8 Z" fill={setan ? K.red : BB.coral} stroke={INK} strokeWidth={5} strokeLinejoin="round" />
                </g>
              </g>
            ))}
          </g>
          <g transform={`translate(${Math.cos(dot * 1.3) * R} ${Math.sin(dot * 1.3) * R}) rotate(${t * 200})`}>
            <Spark s={1.5} c={K.yellow} />
          </g>
          {/* node JILAT (kiri) & KERING (kanan) */}
          {[
            { x: -R, p: n1, hot: hot1, label: "DIJILAT", c: BB.blue, lips: { dry: 0.3, wet: 0.8, lick: ((t * 0.9) % 1.4) / 1.4 } },
            { x: R, p: n2, hot: hot2, label: "KERING", c: K.red, lips: { dry: 1, crack: 1, widen: 0.6, flake: 1 } },
          ].map((n, i) => (
            <g key={i} transform={`translate(${n.x} 0) scale(${(0.75 + n.p * 0.25) * (1 + n.hot * 0.08 + n.hot * Math.sin(t * 8) * 0.02)})`}>
              <circle r={96} fill={INK} transform="translate(0 7)" />
              <circle r={96} fill="#fff" stroke={n.hot ? n.c : INK} strokeWidth={n.hot ? 9 : 5} />
              <clipPath id={`skn${i}`}>
                <circle r={88} />
              </clipPath>
              <g clipPath={`url(#skn${i})`}>
                <LipSkin w={200} h={200} id={`skn${i}`} />
                <g transform="translate(0 6) scale(0.3)">
                  <BigLips id={`skn${i}`} t={t} {...n.lips} />
                </g>
              </g>
              <g transform="translate(0 122)">
                <Tag x={0} y={0} text={n.label} bg={n.c} s={0.6 + n.p * 0.4} size={26} />
              </g>
            </g>
          ))}
        </g>
        {/* karakter di tengah lingkaran */}
        <g transform={`translate(540 ${880 + Math.sin(t * 2) * 4}) scale(0.48) rotate(${setan ? Math.sin(t * 9) * 5 : 0})`}>
          <clipPath id="skchar">
            <circle cx={0} cy={60} r={300} />
          </clipPath>
          <g clipPath="url(#skchar)">
            <Girl
              l={LOOK.siklus}
              ex={ex}
              L={setan ? { to: [-170, -40], pose: "open", hr: -30 } : { to: [-30, 128], pose: "point", hr: -8 }}
              R={setan ? { to: [170, -40], pose: "open", hr: 30 } : { to: [180, 320], pose: "fist" }}
            />
          </g>
        </g>
        {(() => {
          const p = spr(t, EV.lingkaran - 0.03, 8, 320);
          if (p < 0.01) return null;
          return (
            <g transform={`translate(540 1190) rotate(-4) scale(${2 - p})`} opacity={Math.min(1, p * 2)}>
              <rect x={-330} y={-44} width={660} height={88} rx={20} fill={INK} transform="translate(0 7)" />
              <rect x={-330} y={-44} width={660} height={88} rx={20} fill={K.red} stroke={INK} strokeWidth={6} />
              <rect x={-316} y={-30} width={632} height={60} rx={14} fill="none" stroke="#fff" strokeWidth={3} strokeDasharray="12 8" />
              <text y={18} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={50} fill="#fff" letterSpacing={2}>
                LINGKARAN SETAN
              </text>
            </g>
          );
        })()}
        <Note y={1124} />
      </Stage2>
      <Title2 t={t} t0={s0 - 0.05} kicker="MAKIN DIJILAT" lines={[["Makin"], [{ i: "kering!" }]]} color={K.red} hl={BB.coral2} />
    </AbsoluteFill>
  );
};

// ================================================================== 7. 3 LANGKAH: kartu terkunci -> flip, panel aksi per langkah
const STEPS = [
  { a: "STOP", b: "jilat & kupas", c: K.red },
  { a: "BALM TEBAL", b: "sebelum tidur", c: BB.navy2 },
  { a: "BALM SPF", b: "siang hari", c: "#F29A2E" },
];
const StepCard: React.FC<{ t: number; i: number; t0: number; next: number; s0: number }> = ({ t, i, t0, next, s0 }) => {
  const cx = 230 + i * 280, y = 612, w = 252, h = 128;
  const pop = spr(t, s0 + 0.05 + i * 0.1, 12, 180);
  const fl = ip(t, [t0 - 0.12, t0 + 0.18], [0, 1], E.io);
  const sx = fl < 0.5 ? 1 - fl * 2 : (fl - 0.5) * 2;
  const shown = fl >= 0.5;
  const act = shown && t < next - 0.15 ? 1 : 0;
  const done = shown && !act;
  const st = STEPS[i];
  const wob = shown ? 0 : Math.sin(t * 4 + i) * 2;
  if (pop < 0.01) return null;
  return (
    <g transform={`translate(${cx} ${y + h / 2 - act * 8}) rotate(${wob}) scale(${pop * Math.max(0.03, sx) * (1 + act * 0.05)}, ${pop * (1 + act * 0.05)})`}>
      <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={26} fill={INK} transform="translate(0 7)" />
      {shown ? (
        <g>
          <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={26} fill="#fff" stroke={act ? st.c : INK} strokeWidth={act ? 7 : 4} />
          <circle cx={-w / 2 + 30} cy={-h / 2 + 30} r={22} fill={st.c} stroke={INK} strokeWidth={4} />
          <text x={-w / 2 + 30} y={-h / 2 + 40} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={28} fill="#fff">
            {i + 1}
          </text>
          <text x={14} y={-4} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={st.a.length > 8 ? 27 : 32} fill={INK}>
            {st.a}
          </text>
          <text x={14} y={30} textAnchor="middle" fontFamily={SANS} fontWeight={700} fontSize={22} fill={K.ink2}>
            {st.b}
          </text>
          {done ? (
            <g transform={`translate(${w / 2 - 10} ${-h / 2 + 8})`}>
              <circle r={18} fill={K.teal} stroke={INK} strokeWidth={3} />
              <path d="M-8 0 L-2 6 L8 -6" fill="none" stroke="#fff" strokeWidth={4} strokeLinecap="round" strokeLinejoin="round" />
            </g>
          ) : null}
          <clipPath id={`scsh${i}`}>
            <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={26} />
          </clipPath>
          <g clipPath={`url(#scsh${i})`}>
            <rect x={ip(t, [t0 + 0.1, t0 + 0.6], [-260, 260])} y={-90} width={50} height={180} fill="#fff" opacity={0.6} transform="skewX(-20)" />
          </g>
        </g>
      ) : (
        <g>
          <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={26} fill="#FFF4EE" stroke={BB.coral} strokeWidth={4} strokeDasharray="12 8" />
          <circle cx={-w / 2 + 52} cy={0} r={32} fill="#fff" stroke={BB.coral} strokeWidth={4} strokeDasharray="8 6" />
          <text x={-w / 2 + 52} y={13} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={36} fill={BB.coral}>
            {i + 1}
          </text>
          <rect x={-30} y={-22} width={110} height={16} rx={8} fill={BB.coral} opacity={0.22} />
          <rect x={-30} y={8} width={70} height={12} rx={6} fill={BB.coral} opacity={0.15} />
          <text x={w / 2 - 30} y={22} textAnchor="middle" fontFamily={SERIF} fontStyle="italic" fontWeight={700} fontSize={56} fill={BB.coral}>
            ?
          </text>
        </g>
      )}
    </g>
  );
};

export const Langkah: React.FC<P> = ({ t }) => {
  const s0 = ST.langkah;
  const o1 = EV.open1, o2 = EV.open2, o3 = EV.open3;
  const night0 = EV.oles - 0.35;
  const sun2 = EV.bibir3 - 0.15;
  const w0 = 1 - ip(t, [o1 - 0.15, o1 + 0.1], [0, 1]);
  const w1 = win(t, o1, o2 - 0.05, 0.25) * (t > o1 - 0.2 ? 1 : 0);
  const w2a = win(t, o2, night0 + 0.1, 0.25) * (t > o2 - 0.25 ? 1 : 0);
  const w2b = win(t, night0, o3 - 0.05, 0.25) * (t > night0 - 0.25 ? 1 : 0);
  const w3a = win(t, o3, sun2 + 0.1, 0.25) * (t > o3 - 0.25 ? 1 : 0);
  const w3b = t > sun2 - 0.2 ? ip(t, [sun2 - 0.2, sun2 + 0.05], [0, 1]) : 0;
  const PX = 90, PY = 768, PW = 840, PH = 460;
  const panel = spr(t, s0 + 0.1, 12, 170);
  const bgc = (c: string, o: number) => (o > 0.01 ? <rect x={PX} y={PY} width={PW} height={PH} fill={c} opacity={o} /> : null);
  return (
    <AbsoluteFill>
      <Stage2>
        <Outdoor t={t} wind={0.8} />
        {[0, 1, 2].map((i) => (
          <StepCard key={i} t={t} i={i} t0={[o1, o2, o3][i]} next={[o2, o3, 999][i]} s0={s0} />
        ))}
        {[o1, o2, o3].map((o, i) => (
          <Burst key={i} t={t} t0={o + 0.12} x={230 + i * 280} y={676} n={i === 2 ? 12 : 8} r={i === 2 ? 140 : 100} c={i === 2 ? K.yellow : BB.coral} />
        ))}
        <g transform={`translate(0 ${(1 - panel) * 120})`} opacity={Math.min(1, panel * 2)}>
          <Card x={PX} y={PY} w={PW} h={PH} r={40} fill="#FFF1EA" />
          <clipPath id="lgpanel">
            <rect x={PX} y={PY} width={PW} height={PH} rx={40} />
          </clipPath>
          <g clipPath="url(#lgpanel)">
            {bgc("#FFE5DA", w0)}
            {bgc("#FFF0EB", w1)}
            {bgc("#FFF6E9", w2a)}
            {w2b > 0.01 ? (
              <g opacity={w2b}>
                <defs>
                  <linearGradient id="lgnight" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="0" stopColor="#26306A" />
                    <stop offset="1" stopColor="#5866B5" />
                  </linearGradient>
                </defs>
                <rect x={PX} y={PY} width={PW} height={PH} fill="url(#lgnight)" />
                {Array.from({ length: 14 }, (_, i) => (
                  <g key={i} transform={`translate(${PX + 40 + ((i * 137) % 760)} ${PY + 30 + ((i * 89) % 250)}) scale(${0.4 + 0.35 * Math.abs(Math.sin(t * 3 + i))})`}>
                    <Spark s={0.8} c="#FFF3B0" />
                  </g>
                ))}
                <g transform={`translate(${PX + 120} ${PY + 100})`}>
                  <Moon t={t} s={0.7} />
                </g>
              </g>
            ) : null}
            {bgc("#E4F3FF", w3a)}
            {w3b > 0.01 ? <rect x={PX} y={PY} width={PW} height={PH} fill="#FFF3C9" opacity={w3b} /> : null}

            {/* --- 0: terkunci */}
            {w0 > 0.01 ? (
              <g opacity={w0} transform={`translate(510 ${PY + 230}) rotate(${Math.sin(t * 9) * 4})`}>
                <rect x={-70} y={-30} width={140} height={110} rx={22} fill={BB.coral} stroke={INK} strokeWidth={6} />
                <path d="M-40 -30 L-40 -60 Q-40 -100 0 -100 Q40 -100 40 -60 L40 -30" fill="none" stroke={INK} strokeWidth={14} strokeLinecap="round" />
                <circle cx={0} cy={20} r={14} fill={INK} />
                <rect x={-5} y={20} width={10} height={30} rx={5} fill={INK} />
              </g>
            ) : null}

            {/* --- 1: STOP jilat & kupas (geleng + tangan X) */}
            {w1 > 0.01 ? (
              <g opacity={w1}>
                <g transform={`translate(210 ${PY + 200})`}>
                  <circle r={84} fill="#fff" stroke={INK} strokeWidth={5} />
                  <clipPath id="lgt1">
                    <circle r={78} />
                  </clipPath>
                  <g clipPath="url(#lgt1)">
                    <LipSkin w={170} h={170} id="lg1" />
                    <g transform="scale(0.27)">
                      <BigLips id="lg1" t={t} dry={0.6} lick={0.45 + Math.sin(t * 6) * 0.1} wet={0.5} />
                    </g>
                  </g>
                  <NoSign p={spr(t, EV.jilat2 - 0.05, 8, 280)} r={84} />
                  <Tag x={0} y={118} text="JILAT" bg={BB.blue} s={spr(t, EV.jilat2, 9, 260)} size={24} />
                </g>
                <g transform={`translate(810 ${PY + 200})`}>
                  <circle r={84} fill="#fff" stroke={INK} strokeWidth={5} />
                  <g transform={`rotate(-120) scale(1.4) translate(${-20 + Math.sin(t * 8) * 3} 0)`}>
                    <Hand pose="pinch" />
                  </g>
                  <NoSign p={spr(t, EV.kupas2 - 0.05, 8, 280)} r={84} />
                  <Tag x={0} y={118} text="KUPAS" bg={BB.coral} s={spr(t, EV.kupas2, 9, 260)} size={24} />
                </g>
                <clipPath id="lgc1">
                  <rect x={PX} y={PY} width={PW} height={PH} />
                </clipPath>
                <g transform={`translate(510 ${PY + 300}) scale(0.62) rotate(${t > EV.berhenti - 0.1 && t < EV.berhenti + 0.9 ? Math.sin(t * 16) * 6 : 0})`}>
                  <Girl l={LOOK.s1} ex={{ t, wind: 0.6, eyes: "closed", brow: "angry", mouth: "flat" }} L={{ to: [80, 168], pose: "flat", hr: -50 }} R={{ to: [-80, 168], pose: "flat", hr: 50 }} />
                </g>
                {(() => {
                  const p = spr(t, EV.berhenti - 0.05, 8, 300);
                  return p > 0.01 ? (
                    <g transform={`translate(510 ${PY + 62}) scale(${p}) rotate(${(1 - p) * 30 - 6})`}>
                      <path d="M-34 -60 L34 -60 L78 -24 L78 24 L34 60 L-34 60 L-78 24 L-78 -24 Z" transform="scale(0.72)" fill={K.red} stroke={INK} strokeWidth={7} strokeLinejoin="round" />
                      <text y={13} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={34} fill="#fff">
                        STOP
                      </text>
                    </g>
                  ) : null;
                })()}
              </g>
            ) : null}

            {/* --- 2a: pot lip balm, tutup meletup, bahan muncul */}
            {w2a > 0.01 ? (
              <g opacity={w2a}>
                {(() => {
                  const lid = ip(t, [EV.pakai2 - 0.05, EV.pakai2 + 0.45], [0, 1], E.back);
                  const la = Math.max(0, t - EV.pakai2 - 0.1);
                  const sq = t > EV.pakai2 + 0.1 ? Math.sin(la * 20) * 0.08 * Math.exp(-la * 5) : 0;
                  return (
                    <g transform={`translate(510 ${PY + 300 + Math.sin(t * 2.4) * 6}) scale(${(0.95 + sq) * spr(t, o2 + 0.05, 10, 200)}, ${(0.95 - sq) * spr(t, o2 + 0.05, 10, 200)})`}>
                      <BalmPot t={t} lid={lid} s={1} scoop={ip(t, [EV.oles - 0.5, EV.oles - 0.2], [0, 1])} />
                    </g>
                  );
                })()}
                <Burst t={t} t0={EV.pakai2 + 0.1} x={510} y={PY + 260} n={12} r={200} c={K.yellow} />
                {[
                  { x: 250, y: PY + 90, txt: "PETROLATUM", t0: EV.petro, c: BB.coral },
                  { x: 770, y: PY + 90, txt: "CERAMIDE", t0: EV.ceramide, c: K.teal },
                ].map((g, i) => {
                  const p = spr(t, g.t0 - 0.05, 9, 260);
                  if (p < 0.01) return null;
                  return (
                    <g key={i} transform={`translate(${g.x} ${g.y + Math.sin(t * 3 + i) * 5})`}>
                      <Tag x={0} y={0} text={g.txt} bg={g.c} s={p} size={28} rot={i ? 3 : -3} />
                      <g transform={`translate(${i ? 90 : -90} -58) scale(${p})`}>
                        <Drop s={0.8} c={i ? "#7FE0C9" : "#FFC2B5"} />
                      </g>
                    </g>
                  );
                })}
              </g>
            ) : null}

            {/* --- 2b: oles tebal sebelum tidur (piyama, bantal, bulan) */}
            {w2b > 0.01 ? (
              <g opacity={w2b}>
                <g transform={`translate(${PX + 470} ${PY + 330})`}>
                  {/* kasur + bantal */}
                  <rect x={-420} y={30} width={840} height={140} rx={30} fill="#E7E3FF" stroke={INK} strokeWidth={5} />
                  <rect x={-330} y={-40} width={240} height={110} rx={50} fill="#fff" stroke={INK} strokeWidth={5} />
                  <path d="M-310 -20 Q-210 -36 -110 -20" fill="none" stroke="#D9D3F5" strokeWidth={6} strokeLinecap="round" />
                  <g transform={`translate(-170 ${10 + Math.sin(t * 2) * 3}) rotate(-90) scale(0.5)`}>
                    <Girl l={LOOK.s2} ex={{ t, eyes: "closed", mouth: "smile", gloss: ip(t, [EV.oles - 0.1, EV.oles + 0.4], [0, 1]), blush: 0.4 }} />
                  </g>
                  {/* selimut */}
                  <path d="M-80 -60 Q120 -90 400 -60 L410 170 L-80 170 Z" fill="#FFB7C9" stroke={INK} strokeWidth={6} strokeLinejoin="round" />
                  <path d="M-80 -60 Q120 -90 400 -60 L404 -20 Q120 -50 -78 -20 Z" fill="#fff" stroke={INK} strokeWidth={5} strokeLinejoin="round" />
                  {[[40, 30], [180, 60], [320, 20], [100, 110], [260, 120]].map(([x, y], i) => (
                    <circle key={i} cx={x} cy={y} r={10} fill="#fff" opacity={0.7} />
                  ))}
                </g>
                <Zzz t={t} x={PX + 380} y={PY + 200} />
                <g transform={`translate(${PX + 700} ${PY + 120})`}>
                  <circle r={98} fill={INK} transform="translate(0 6)" />
                  <circle r={98} fill="#fff" stroke={INK} strokeWidth={5} />
                  <clipPath id="lgt2">
                    <circle r={90} />
                  </clipPath>
                  <g clipPath="url(#lgt2)">
                    <LipSkin w={200} h={200} id="lg2" />
                    <g transform="translate(0 8) scale(0.32)">
                      <BigLips id="lg2" t={t} dry={ip(t, [EV.oles - 0.1, EV.oles + 0.4], [0.7, 0])} gloss={ip(t, [EV.oles - 0.1, EV.oles + 0.4], [0, 1])} />
                    </g>
                    {/* jari mengoles */}
                    <g transform={`translate(${ip(t, [EV.oles - 0.2, EV.oles + 0.5], [-120, 140])} 30) rotate(-10)`}>
                      <rect x={-80} y={-16} width={90} height={34} rx={17} fill={BB.skin} stroke={INK} strokeWidth={4} />
                      <ellipse cx={2} cy={-12} rx={14} ry={7} fill="#fff" opacity={0.9} />
                    </g>
                  </g>
                </g>
                <Tag x={PX + 700} y={PY + 250} text="TEBAL!" bg={BB.navy2} s={spr(t, EV.tebal - 0.05, 9, 260)} rot={-4} size={26} />
              </g>
            ) : null}

            {/* --- 3a: lip balm SPF + perisai memantulkan sinar */}
            {w3a > 0.01 || w3b > 0.01 ? (
              <g>
                <g transform={`translate(${PX + 700} ${PY + 105})`}>
                  <Sun t={t} s={0.62} mood={t > EV.spf ? "smile" : "hot"} />
                </g>
                {(() => {
                  const sh = spr(t, EV.spf - 0.05, 9, 220);
                  const SX = PX + 700, SY = PY + 105;
                  const LX = w3b > 0.5 ? 0 : PX + 520, LY = PY + 300;
                  if (w3b > 0.5) return null;
                  return (
                    <g opacity={w3a}>
                      {[-1, 0, 1].map((k) => {
                        const tx = LX + k * 70, ty = LY - 70 - Math.abs(k) * 6;
                        const dash = -t * 160;
                        return (
                          <g key={k}>
                            <path d={`M${SX - 40} ${SY + 40} L${tx} ${ty}`} stroke="#FFB020" strokeWidth={8} strokeDasharray="22 16" strokeDashoffset={dash} strokeLinecap="round" />
                            {sh > 0.5 ? (
                              <path d={`M${tx} ${ty} L${tx - 160 + k * 60} ${ty - 120 - k * 20}`} stroke="#FFD25A" strokeWidth={7} strokeDasharray="18 14" strokeDashoffset={dash} strokeLinecap="round" opacity={0.9} />
                            ) : null}
                            {sh > 0.5 ? (
                              <g transform={`translate(${tx} ${ty}) rotate(${t * 300 + k * 40})`}>
                                <Spark s={0.9} c="#fff" />
                              </g>
                            ) : null}
                          </g>
                        );
                      })}
                      <g transform={`translate(${LX} ${LY})`}>
                        <circle r={0} />
                        <g transform="scale(0.42)">
                          <BigLips id="lg3" t={t} dry={0.2} gloss={0.5} irr={ip(t, [EV.balm3, EV.spf], [0.2, 0]) * (sh < 0.5 ? 1 : 0)} />
                        </g>
                        {sh > 0.01 ? (
                          <g transform={`scale(${sh})`}>
                            <ellipse rx={160} ry={100} fill="#BFE6FF" opacity={0.28} />
                            <ellipse rx={160} ry={100} fill="none" stroke="#fff" strokeWidth={10} opacity={0.9} />
                            <ellipse rx={160} ry={100} fill="none" stroke={BB.blue} strokeWidth={4} />
                            <path d="M-120 -50 Q-60 -94 20 -96" fill="none" stroke="#fff" strokeWidth={9} strokeLinecap="round" opacity={0.8} />
                            <g transform={`translate(0 -${100 + Math.sin(t * 5) * 4})`}>
                              <path d="M0 -30 L26 -20 L24 8 Q20 24 0 34 Q-20 24 -24 8 L-26 -20 Z" fill={BB.blue} stroke={INK} strokeWidth={4} strokeLinejoin="round" />
                              <text y={10} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={16} fill="#fff">
                                SPF
                              </text>
                            </g>
                          </g>
                        ) : null}
                      </g>
                      <g transform={`translate(${PX + 170} ${PY + 250}) rotate(${-8 + Math.sin(t * 3) * 3})`}>
                        <BalmStick t={t} cap={ip(t, [EV.balm3 - 0.1, EV.balm3 + 0.35], [0, 1], E.back)} up={ip(t, [EV.balm3 + 0.25, EV.balm3 + 0.8], [0, 1], E.io)} glow={ip(t, [EV.spf - 0.1, EV.spf + 0.2], [0, 1])} s={0.82} />
                      </g>
                      <Burst t={t} t0={EV.spf} x={PX + 170} y={PY + 280} n={10} r={150} c={K.yellow} />
                      <Tag x={PX + 520} y={PY + 435} text="SIANG HARI" bg="#F29A2E" s={spr(t, EV.siang - 0.05, 9, 260)} size={24} rot={-3} />
                    </g>
                  );
                })()}
                {/* 3b: karakter topi jerami, pegang lip balm SPF */}
                {w3b > 0.01 ? (
                  <g opacity={w3b}>
                    {[-1, 0, 1].map((k) => (
                      <path key={k} d={`M${PX + 660} ${PY + 145} L${PX + 380 + k * 50} ${PY + 290}`} stroke="#FFB020" strokeWidth={7} strokeDasharray="20 14" strokeDashoffset={-t * 160} strokeLinecap="round" opacity={0.85} />
                    ))}
                    <g transform={`translate(${PX + 330} ${PY + 300}) scale(0.6) rotate(${Math.sin(t * 2) * 2})`}>
                      <Girl
                        l={LOOK.s3}
                        ex={{ t, wind: 1, eyes: "happy", mouth: "grin", gloss: 1, brow: "up" }}
                        R={{ to: [205, 150], pose: "fist", hr: -90, holdBack: true, hold: <g transform="translate(26 -40) rotate(0) scale(0.42)"><BalmStick t={t} cap={1} up={1} s={1} /></g> }}
                        L={{ to: [-205, 150], pose: "thumb", hr: 90 }}
                      />
                    </g>
                    <g transform={`translate(${PX + 388} ${PY + 368})`}>
                      {[0, 1, 2].map((i) => (
                        <g key={i} transform={`translate(${Math.cos(t * 3 + i * 2) * 40} ${Math.sin(t * 3 + i * 2) * 14}) rotate(${t * 200})`}>
                          <Spark s={0.6} c="#fff" />
                        </g>
                      ))}
                    </g>
                    <Tag x={PX + 640} y={PY + 330} text="KENA MATAHARI" bg="#F29A2E" s={spr(t, EV.matahari - 0.1, 9, 260)} size={24} rot={4} />
                  </g>
                ) : null}
              </g>
            ) : null}
          </g>
          <rect x={PX} y={PY} width={PW} height={PH} rx={40} fill="none" stroke={INK} strokeWidth={5} />
        </g>
        <CommentSticker t={t} t0={o3 + 0.9} t1={EV.bibir3 + 0.4} x={560} y={1190} text="Tebakanmu bener?" word="BENER" color={BB.coral} rot={-2} />
      </Stage2>
      <Title2 t={t} t0={s0 - 0.05} kicker="SOLUSINYA" lines={[["3 langkah"], [{ i: "bibir lembap" }]]} color={BB.coral} hl={BB.coral2} />
    </AbsoluteFill>
  );
};

// ================================================================== 8. PUNCHLINE: bibirmu bukan es krim
export const EsKrim: React.FC<P> = ({ t }) => {
  const s0 = ST.eskrim;
  const a = spr(t, EV.bibirmu - 0.05, 9, 240), ne = spr(t, EV.bukan - 0.05, 8, 300), ic = spr(t, EV.es - 0.05, 9, 240);
  const no = t > EV.jangan - 0.1;
  const wag = no ? Math.sin(t * 14) * 18 : 0;
  return (
    <AbsoluteFill>
      <Stage2>
        <Outdoor t={t} wind={0.8} hill="#D8F3E8" hill2="#ECFAF4" leaf="#FF8FB0" />
        <Bubble x={250} y={760} r={120} s={a} id="esl" ring="#FFE3EE">
          <LipSkin w={260} h={260} id="esl" />
          <g transform="translate(0 6) scale(0.4)">
            <BigLips id="esl" t={t} dry={0.1} gloss={0.9} />
          </g>
        </Bubble>
        {ne > 0.01 ? (
          <g transform={`translate(540 760) scale(${ne}) rotate(${(1 - ne) * 90})`}>
            <circle r={62} fill={K.yellow} stroke={INK} strokeWidth={6} />
            <path d="M-30 -14 L30 -14 M-30 14 L30 14" stroke={INK} strokeWidth={10} strokeLinecap="round" />
            <path d="M18 -38 L-18 38" stroke={K.red} strokeWidth={10} strokeLinecap="round" />
          </g>
        ) : null}
        <Bubble x={810} y={760} r={120} s={ic} id="esi" ring="#FFF3D1">
          <rect x={-140} y={-140} width={280} height={280} fill="#FFF6E0" />
          <g transform={`translate(0 ${-10 + Math.sin(t * 4) * 6}) rotate(${Math.sin(t * 3) * 6}) scale(0.62)`}>
            <IceCream t={t} sweat={no} />
          </g>
        </Bubble>
        <Tag x={250} y={905} text="BIBIRMU" bg={BB.coral} s={a} size={24} rot={-3} />
        <Tag x={810} y={905} text="ES KRIM" bg="#FF8FB0" s={ic} size={24} rot={3} />
        <clipPath id="eschar">
          <rect x={0} y={930} width={1080} height={300} />
        </clipPath>
        <g clipPath="url(#eschar)">
          <g transform={`translate(540 ${1090 + Math.abs(Math.sin(t * 7)) * (no ? 0 : 8)}) scale(0.56) rotate(${no ? -3 : Math.sin(t * 7) * 3})`}>
            <Girl
              l={LOOK.es}
              ex={no ? { t, wind: 0.8, eyes: "half", brow: "up", mouth: "smirk", gloss: 0.8 } : { t, wind: 0.8, eyes: "happy", mouth: "laugh", blush: 0.5, gloss: 0.8 }}
              R={no ? { to: [150, -20], pose: "point", hr: -70 + wag } : { to: [120, 200], pose: "fist" }}
              L={no ? { to: [-160, 250], pose: "fist" } : { to: [-120, 200], pose: "fist" }}
            />
          </g>
        </g>
        {(() => {
          const p = spr(t, EV.jangan - 0.03, 8, 320);
          if (p < 0.01) return null;
          return (
            <g transform={`translate(540 1180) rotate(-4) scale(${2 - p})`} opacity={Math.min(1, p * 2)}>
              <rect x={-320} y={-42} width={640} height={84} rx={42} fill={INK} transform="translate(0 7)" />
              <rect x={-320} y={-42} width={640} height={84} rx={42} fill={K.red} stroke={INK} strokeWidth={6} />
              <text y={16} textAnchor="middle" fontFamily={SANS} fontWeight={900} fontSize={44} fill="#fff" letterSpacing={1}>
                JANGAN DIJILAT!
              </text>
            </g>
          );
        })()}
        <Burst t={t} t0={EV.jangan} x={540} y={1180} n={12} r={260} c={K.yellow} />
      </Stage2>
      <Title2 t={t} t0={s0 - 0.05} kicker="INGAT YA!" lines={[["Bibirmu bukan"], [{ i: "es krim!" }]]} color={BB.coral} hl="#FFE3EE" />
    </AbsoluteFill>
  );
};

// ================================================================== 9. CTA: tim jilat vs tim kupas
export const Cta: React.FC<P> = ({ t }) => (
  <AbsoluteFill>
    <Stage2>
      <Outdoor t={t} wind={0.6} clouds={false} />
      <Poll
        t={t}
        kamu={EV.kamu_tim}
        atau={EV.atau}
        komen={EV.komen}
        color={BB.coral}
        a={{
          name: "JILAT", c: BB.blue, bg: BB.blue2, t0: EV.jilat_t,
          art: (tt) => {
            const ph = (tt * 0.8) % 1.5;
            return (
              <g>
                <circle r={130} fill="#fff" stroke={INK} strokeWidth={5} />
                <clipPath id="ctaj">
                  <circle r={124} />
                </clipPath>
                <g clipPath="url(#ctaj)">
                  <LipSkin w={260} h={260} id="ctaj" />
                  <g transform="translate(0 6) scale(0.44)">
                    <BigLips id="ctaj" t={tt} dry={0.5} lick={ph < 1 ? ph : -1} wet={0.6} />
                  </g>
                </g>
              </g>
            );
          },
        }}
        b={{
          name: "KUPAS", c: BB.coral, bg: BB.coral2, t0: EV.kupas_t,
          art: (tt) => {
            const ph = ((tt * 0.7) % 1.4) / 1.4;
            return (
              <g>
                <circle r={130} fill="#fff" stroke={INK} strokeWidth={5} />
                <clipPath id="ctak">
                  <circle r={124} />
                </clipPath>
                <g clipPath="url(#ctak)">
                  <LipSkin w={260} h={260} id="ctak" />
                  <g transform="translate(-10 6) scale(0.44)">
                    <BigLips id="ctak" t={tt} dry={1} crack={0.8} flake={0.7} peel={Math.min(1, ph * 1.6)} />
                  </g>
                  <g transform={`translate(${20 + Math.min(1, ph * 1.6) * 40} ${10 - Math.min(1, ph * 1.6) * 66}) rotate(-120) scale(1.1)`}>
                    <Hand pose="pinch" />
                  </g>
                </g>
              </g>
            );
          },
        }}
      />
    </Stage2>
    <Title2 t={t} t0={ST.cta - 0.05} kicker="KAMU TIM?" lines={[["Tim", { i: "jilat" }], ["atau", { i: "kupas?" }]]} color={BB.coral} hl={BB.coral2} />
  </AbsoluteFill>
);

export const _unused = { EN };
