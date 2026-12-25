import React from "react";
import { AbsoluteFill, Easing, Img, interpolate, random, staticFile, useCurrentFrame } from "remotion";
import "@fontsource/montserrat/900.css";
import "@fontsource/anton/400.css";
import waktu from "./waktu.json";

export const jepit = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const pop = (f: number, d = 8) => interpolate(f, [0, d * 0.55, d], [0, 1.14, 1], jepit);
const garis = (w: number): React.CSSProperties => ({ WebkitTextStroke: `${w}px #111318`, paintOrder: "stroke fill" }) as React.CSSProperties;
const NAVY = "#173A85", PINK = "#D81E6B";

/** Papan skor kecil di atas; angka yang baru berubah membesar sebentar. */
export const PapanSkor: React.FC = () => {
  const f = useCurrentFrame() / 2;
  const i = waktu.skor.reduce((a, s, k) => (f >= s.mulai ? k : a), 0);
  const s = waktu.skor[i], lama = waktu.skor[Math.max(0, i - 1)], u = f - s.mulai;
  const besar = (n: "sales" | "emak") => (i > 0 && s[n] !== lama[n] ? interpolate(u, [0, 5, 14, 26], [1, 1.9, 1.5, 1], jepit) : 1);
  const kotak = (teks: string, n: "sales" | "emak", c: string) => (
    <div style={{ background: c, width: 344, height: 104, display: "flex", alignItems: "center", justifyContent: "space-between", flexDirection: n === "sales" ? "row" : "row-reverse", padding: "0 14px 0 26px", ...(n === "emak" ? { padding: "0 26px 0 14px" } : {}) }}>
      <span style={{ fontFamily: "Montserrat", fontWeight: 900, fontSize: n === "sales" ? 48 : 33, color: "#fff", whiteSpace: "nowrap" }}>{teks}</span>
      <span style={{ background: "#fff", color: "#111318", borderRadius: 16, width: 78, height: 78, lineHeight: "78px", textAlign: "center", fontFamily: "Anton", fontSize: 60, transform: `scale(${besar(n)})`, boxShadow: besar(n) > 1 ? "0 0 0 8px #FFD52E" : "none", zIndex: 2, position: "relative" }}>{s[n]}</span>
    </div>
  );
  return (
    <div style={{ position: "absolute", top: 196, left: 0, right: 60, display: "flex", justifyContent: "center" }}>
      <div style={{ display: "flex", borderRadius: 26, border: "7px solid #fff", boxShadow: "0 10px 24px rgba(0,0,0,.35)" }}>
        <div style={{ borderRadius: "18px 0 0 18px", overflow: "visible", display: "flex" }}>{kotak("SALES", "sales", NAVY)}</div>
        {kotak("EMAK-EMAK", "emak", PINK)}
      </div>
    </div>
  );
};

/** Papan judul ronde di tengah layar. */
export const JudulRonde: React.FC<{ no: number; judul: string; f: number; lama: number }> = ({ no, judul, f, lama }) => {
  const u = interpolate(f, [lama - 15, lama], [1, 0], jepit), k = u * u * (3 - 2 * u), masuk = pop(f, 9);
  return (
    <AbsoluteFill style={{ background: `rgba(10,12,24,${0.55 * Math.min(1, f / 12)})`, opacity: k }}>
      <div style={{ position: "absolute", top: 400, left: 50, right: 90, textAlign: "center", transform: `scale(${masuk}) rotate(-3deg)` }}>
        <div style={{ display: "inline-block", background: "#D3122E", color: "#fff", fontFamily: "Anton", fontSize: 124, lineHeight: 1.1, padding: "8px 54px 14px", borderRadius: 22, border: "9px solid #fff" }}>RONDE {no}</div>
        <div style={{ marginTop: 26, fontFamily: "Anton", fontSize: judul.length > 14 ? 132 : 164, lineHeight: 1.08, color: "#FFD52E", ...garis(24), filter: "drop-shadow(0 10px 10px rgba(0,0,0,.5))" }}>{judul}</div>
      </div>
    </AbsoluteFill>
  );
};

export const Pembuka: React.FC<{ f: number }> = ({ f }) => (
  <div style={{ position: "absolute", top: 210, left: 30, right: 80, whiteSpace: "nowrap", textAlign: "center", fontFamily: "Anton", lineHeight: 1.02 }}>
    <div style={{ fontSize: 156, color: "#fff", ...garis(26), transform: `scale(${f < 1 ? 1 : pop(f + 5, 8)})` }}>1000 <span style={{ color: "#7DB4FF" }}>SALES</span></div>
    <div style={{ fontSize: 84, color: "#FFD52E", ...garis(20), margin: "6px 0" }}>LAWAN</div>
    <div style={{ fontSize: 132, color: "#fff", ...garis(26), transform: `scale(${f < 1 ? 1 : pop(f - 4, 9)})`, opacity: f < 1 || f > 4 ? 1 : 0 }}>1000 <span style={{ color: "#FF8DBB" }}>EMAK-EMAK</span></div>
  </div>
);

export const Debu: React.FC<{ f: number; n?: number; y?: number; kuat?: number; tengah?: boolean; benih?: string }> = ({ f, n = 34, y = 1330, kuat = 1, tengah, benih = "d" }) => (
  <AbsoluteFill>
    {Array.from({ length: n }, (_, i) => {
      const r = (k: string) => random(`${benih}${i}${k}`), hidup = 26 + 20 * r("h"), u = ((f + r("m") * hidup) % hidup) / hidup;
      const x = tengah ? 540 + (r("x") - 0.5) * 520 : r("x") * 1080, d = 90 + 190 * r("d");
      return <div key={i} style={{ position: "absolute", left: x - d + (r("g") - 0.5) * 180 * u, top: y + (r("y") - 0.5) * 420 - 170 * u - d, width: 2 * d, height: 2 * d, borderRadius: "50%", transform: `scale(${0.35 + 0.9 * u})`, opacity: kuat * 0.55 * Math.sin(Math.PI * u), background: "radial-gradient(circle, rgba(238,206,160,.95) 0%, rgba(226,186,134,.55) 45%, rgba(226,186,134,0) 70%)" }} />;
    })}
  </AbsoluteFill>
);

export const Petir: React.FC<{ f: number }> = ({ f }) => {
  const t = Math.floor(f / 4), nyala = Math.floor(f / 12) % 2 === 0 || f % 12 < 9;
  const jalur = (s: string, y0: number, y1: number, a: number) => Array.from({ length: 13 }, (_, i) => `${i ? "L" : "M"} ${540 + (random(`${s}${t}${i}`) - 0.5) * a * (i === 0 || i === 12 ? 0.3 : 1)} ${y0 + ((y1 - y0) * i) / 12}`).join(" ");
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ background: "rgba(12,16,50,.30)" }} />
      {nyala ? (
        <svg width={1080} height={1920} style={{ position: "absolute", filter: "drop-shadow(0 0 26px #79C6FF) drop-shadow(0 0 60px #4F8DFF)" }}>
          {[0, 1, 2].map((k) => (<path key={k} d={jalur(`p${k}`, 330 + 60 * k, 1500 - 60 * k, 110 + 50 * k)} fill="none" stroke={k ? "#BFE6FF" : "#fff"} strokeWidth={k ? 9 : 24} strokeLinejoin="round" strokeLinecap="round" />))}
        </svg>
      ) : null}
    </AbsoluteFill>
  );
};

/** Siang-malam: tiga putaran pelan dari detik 18,3 sampai 22,3. */
export const SiangMalam: React.FC<{ t: number }> = ({ t }) => {
  const v = interpolate(t, [18.3, 22.3], [0, 3], jepit), u = v % 1, malam = v >= 3 ? 0 : Math.max(0, Math.sin(2 * Math.PI * (u - 0.5)));
  const lintas = (w: number, isi: React.ReactNode) => (w > 0 && w < 1 && v < 3 ? <div style={{ position: "absolute", left: -160 + 1360 * w, top: 760 - 190 * Math.sin(Math.PI * w), opacity: Math.min(1, 5 * Math.sin(Math.PI * w)) }}>{isi}</div> : null);
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ background: "#1B2A70", mixBlendMode: "multiply", opacity: 0.72 * malam }} />
      {lintas(u * 2, <div style={{ width: 130, height: 130, borderRadius: 99, background: "radial-gradient(circle,#FFF6C2 30%,#FFD23F 60%)", boxShadow: "0 0 80px 34px rgba(255,214,80,.6)" }} />)}
      {lintas(u * 2 - 1, <div style={{ width: 116, height: 116, borderRadius: 99, boxShadow: "inset -30px -10px 0 0 #FFF7D8, 0 0 50px rgba(255,247,216,.35)" }} />)}
    </AbsoluteFill>
  );
};

const GAMBAR: Record<string, React.ReactNode> = {
  MESIN: (<g stroke="#14213D" strokeWidth={9} strokeLinejoin="round"><path d="M34 84h26V64h30V44h44v20h34v22h20V70h22v78h-22v-16h-16v30H70l-18-22H34z" fill="#C9D2DE" /><path d="M76 24h60v20H76z" fill="#D3122E" /><path d="M82 92h64M82 114h64" /></g>),
  JOK: (<g stroke="#14213D" strokeWidth={9} strokeLinejoin="round"><rect x={62} y={12} width={62} height={34} rx={14} fill="#5B6B86" /><path d="M54 52h78l10 78H46z" fill="#3F5C96" /><path d="M36 132h118q14 0 14 16t-14 16H44q-16 0-14-16z" fill="#5B7FC4" /><path d="M64 166v22M136 166v22" /></g>),
  BAUT: (<g stroke="#14213D" strokeWidth={9} strokeLinejoin="round"><path d="M58 14h76l22 34-22 32H58L36 48z" fill="#E3B341" /><path d="M72 80h48v96l-24 16-24-16z" fill="#C9D2DE" /><path d="M72 104l48-12M72 128l48-12M72 152l48-12" /></g>),
};
export const Bagian: React.FC<{ nama: string; f: number }> = ({ nama, f }) => (
  <div style={{ position: "absolute", left: 375, top: 575, width: 330, transformOrigin: "50% 0", transform: `scale(${0.8 * pop(f)}) rotate(${interpolate(f, [0, 8], [-14, -4], jepit)}deg)`, background: "#fff", borderRadius: 40, padding: "22px 0 16px", textAlign: "center", border: "9px solid #FFD52E", boxShadow: "0 18px 34px rgba(0,0,0,.35)" }}>
    <svg width={190} height={196} viewBox="0 0 200 200">{GAMBAR[nama]}</svg>
    <div style={{ fontFamily: "Anton", fontSize: 72, lineHeight: 1.1, color: "#14213D" }}>{nama}</div>
  </div>
);

export const Kilau: React.FC<{ f: number; titik: [number, number][]; warna?: string }> = ({ f, titik, warna = "#FFE45C" }) => (
  <svg width={1080} height={1920} style={{ position: "absolute" }}>
    {titik.map(([x, y], i) => { const s = Math.abs(Math.sin((f + i * 5) / 5)) * (0.7 + 0.5 * random(`k${i}`)); return <path key={i} transform={`translate(${x} ${y}) scale(${s}) rotate(${f * 3})`} d="M0-52Q7-7 52 0 7 7 0 52-7 7-52 0-7-7 0-52Z" fill={warna} stroke="#fff" strokeWidth={5} />; })}
  </svg>
);

const Chat: React.FC<{ isi: string }> = ({ isi }) => (
  <div style={{ background: "#fff", border: "5px solid #2A5FC4", borderRadius: "26px 26px 26px 6px", padding: "12px 24px 14px", whiteSpace: "nowrap", boxShadow: "0 10px 18px rgba(0,0,0,.28)", fontFamily: "Montserrat", fontWeight: 900, fontSize: 32, color: "#14213D" }}>
    <span style={{ background: "#D3122E", color: "#fff", borderRadius: 10, padding: "2px 14px", marginRight: 12 }}>PROMO</span>{isi}
  </div>
);
export const PromoTerbang: React.FC<{ f: number }> = ({ f }) => (
  <AbsoluteFill>
    {Array.from({ length: 26 }, (_, i) => {
      const m = i * 1.9, u = (f - m) / 34; if (u < 0 || u > 1) return null;
      const r = random(`c${i}`), q = random(`q${i}`), x = 130 + 470 * u + 60 * (q - 0.5), y = 1130 - (300 + 200 * r) * Math.sin(Math.PI * u) - 120 * u;
      return <div key={i} style={{ position: "absolute", left: x, top: y, transform: `scale(${interpolate(u, [0, 0.2, 0.85, 1], [0.3, 1, 1, 0.5], jepit)}) rotate(${-10 + 20 * q}deg)`, opacity: interpolate(u, [0.88, 1], [1, 0], jepit) }}><Chat isi={["Bu!", "DP ringan", "Hari ini!", "Diskon, Bu", "Ready!"][i % 5]} /></div>;
    })}
  </AbsoluteFill>
);

export const HujanStiker: React.FC<{ f: number }> = ({ f }) => (
  <AbsoluteFill>
    {Array.from({ length: 80 }, (_, i) => {
      const u = (f + 6 - i * 0.95) / 19; if (u < 0 || u > 1) return null;
      const r = random(`s${i}`), s = 170 + 130 * random(`z${i}`);
      return <Img key={i} src={staticFile(`sales-vs-emak/stiker/stiker${(i % 4) + 1}.png`)} style={{ position: "absolute", width: s, left: r * 1040 - s / 2 + 20, top: -320 + 1420 * u * u + 250 * u, transform: `rotate(${(random(`r${i}`) - 0.5) * 80 + 60 * u}deg)`, opacity: interpolate(u, [0.86, 1], [1, 0], jepit) }} />;
    })}
  </AbsoluteFill>
);

export const Ledakan: React.FC<{ f: number; x: number; y: number; s?: number }> = ({ f, x, y, s = 1 }) => {
  if (f < 0 || f > 26) return null;
  const u = f / 26, k = Easing.out(Easing.cubic)(Math.min(1, f / 7)), duri = (n: number, a: number, b: number, g: string) => Array.from({ length: n * 2 }, (_, i) => { const t = (Math.PI * i) / n, r = (i % 2 ? b : a) * (0.86 + 0.28 * random(`${g}${i}`)); return `${i ? "L" : "M"}${Math.cos(t) * r} ${Math.sin(t) * r}`; }).join("") + "Z";
  return (
    <AbsoluteFill>
      <svg width={1080} height={1920} style={{ position: "absolute", opacity: interpolate(u, [0.55, 1], [1, 0], jepit) }}>
        <g transform={`translate(${x} ${y}) scale(${s * k * (1 + 0.25 * u)})`}>
          <path d={duri(13, 400, 235, "a")} fill="#E8301E" stroke="#111318" strokeWidth={12} /><path d={duri(12, 300, 180, "b")} fill="#FF9B1F" /><path d={duri(11, 200, 120, "c")} fill="#FFE45C" />
          <text textAnchor="middle" y={56} fontFamily="Anton" fontSize={176} fill="#fff" stroke="#111318" strokeWidth={26} style={{ paintOrder: "stroke" }} transform="rotate(-8)">DUAR!</text>
        </g>
        {Array.from({ length: 22 }, (_, i) => { const t = random(`t${i}`) * 6.28, v = 260 + 620 * random(`v${i}`), q = Easing.out(Easing.quad)(u); return <rect key={i} x={-16} y={-16} width={18 + 34 * random(`w${i}`)} height={16 + 22 * random(`h${i}`)} rx={5} fill={["#1B1E26", "#2A5FC4", "#8C98AB", "#DCEBF7"][i % 4]} transform={`translate(${x + Math.cos(t) * v * q} ${y + Math.sin(t) * v * q + 420 * u * u}) rotate(${u * 900 * (random(`o${i}`) - 0.5)})`} />; })}
      </svg>
    </AbsoluteFill>
  );
};

/** Kalender sobek: tujuh hari lewat. */
export const Kalender: React.FC<{ f: number }> = ({ f }) => {
  const H = ["SENIN", "SELASA", "RABU", "KAMIS", "JUMAT", "SABTU", "MINGGU"], i = Math.max(0, Math.min(6, Math.floor(f / 4))), u = (f / 4) % 1;
  const muka = (k: number) => (<><div style={{ background: "#D3122E", color: "#fff", fontSize: 56, padding: "12px 0 16px", borderRadius: "20px 20px 0 0" }}>{H[k]}</div><div style={{ fontSize: 210, lineHeight: 1.12, color: "#14213D" }}>{k + 1}</div></>);
  const kotak: React.CSSProperties = { position: "absolute", inset: 0, background: "#fff", borderRadius: 24, textAlign: "center", fontFamily: "Anton", boxShadow: "0 16px 30px rgba(0,0,0,.3)" };
  return (
    <div style={{ position: "absolute", left: 560, top: 640, width: 330, height: 352, transform: `scale(${0.95 * pop(f, 7)}) rotate(5deg)` }}>
      <div style={{ ...kotak, top: 16, left: 12, background: "#D9DDE6" }} /><div style={kotak}>{muka(Math.min(6, i + (f / 4 < 6 ? 1 : 0)))}</div>
      {f / 4 < 6 ? <div style={{ ...kotak, transform: `translate(${190 * u * u}px, ${-240 * u}px) rotate(${50 * u}deg)`, opacity: 1 - u * 0.8 }}>{muka(i)}</div> : null}
    </div>
  );
};

export const Hitungan: React.FC<{ n: number }> = ({ n }) => (
  <div style={{ position: "absolute", top: 590, left: 60, right: 60, textAlign: "center", fontFamily: "Anton", lineHeight: 1 }}>
    <div style={{ fontSize: 60, color: "#fff", ...garis(16) }}>DITOLAK</div><div style={{ fontSize: 150, color: "#FF4B3E", ...garis(28) }}>{n}<span style={{ fontSize: 80 }}>x</span></div>
  </div>
);

export const KembangApi: React.FC<{ f: number }> = ({ f }) => (
  <svg width={1080} height={1920} style={{ position: "absolute" }}>
    {([[230, 620, 6, "#FFD52E"], [820, 540, 14, "#FF6FA8"], [540, 470, 24, "#6FD0F0"], [180, 860, 30, "#8CF07A"], [860, 880, 36, "#FF9B1F"]] as [number, number, number, string][]).map(([x, y, m, c], k) => {
      const u = (f - m) / 24; if (u < -0.3 || u > 1) return null; if (u < 0) return <circle key={k} cx={x} cy={y - u * 2200} r={9} fill={c} />;
      const r = 250 * Easing.out(Easing.cubic)(u);
      return <g key={k} opacity={1 - u * u} transform={`translate(${x} ${y + 70 * u * u})`}>{Array.from({ length: 18 }, (_, i) => { const t = (6.283 * i) / 18, d = i % 2 ? 0.66 : 1; return <g key={i}><line x1={Math.cos(t) * r * d * 0.6} y1={Math.sin(t) * r * d * 0.6} x2={Math.cos(t) * r * d} y2={Math.sin(t) * r * d} stroke={c} strokeWidth={9} strokeLinecap="round" /><circle cx={Math.cos(t) * r * d} cy={Math.sin(t) * r * d} r={11} fill="#fff" /></g>; })}</g>;
    })}
  </svg>
);
export const Konfeti: React.FC<{ f: number; n?: number }> = ({ f, n = 70 }) => (
  <svg width={1080} height={1920} style={{ position: "absolute" }}>
    {Array.from({ length: n }, (_, i) => { const r = (k: string) => random(`f${i}${k}`), y = ((r("y") * 2000 + f * (11 + 9 * r("v"))) % 2100) - 100; return <rect key={i} width={20} height={32} rx={4} fill={["#FFD52E", "#FF6FA8", "#6FD0F0", "#8CF07A", "#fff", "#D3122E"][i % 6]} transform={`translate(${r("x") * 1080 + 30 * Math.sin(f / 9 + i)} ${y}) rotate(${f * 8 * (r("p") - 0.5) + 360 * r("q")}) scale(${Math.abs(Math.cos(f / 6 + i)) + 0.15} 1)`} />; })}
  </svg>
);

export const Penutup: React.FC<{ f: number }> = ({ f }) => (
  <AbsoluteFill style={{ background: `rgba(10,12,24,${interpolate(f, [0, 6], [0, 0.72], jepit)})` }}>
    <div style={{ position: "absolute", top: 560, left: 70, right: 130, textAlign: "center", fontFamily: "Anton", lineHeight: 1.12 }}>
      <div style={{ fontSize: 96, color: "#fff", ...garis(20), opacity: Math.min(1, f / 4) }}>Berikutnya,</div>
      {[["1000 APA", 7, "#7DB4FF"], ["lawan", 14, "#fff"], ["1000 APA?", 20, "#FF8DBB"]].map(([t, m, c], i) => (<div key={i} style={{ fontSize: i === 1 ? 96 : 208, color: c as string, ...garis(i === 1 ? 20 : 30), transform: `scale(${pop(f - (m as number), 9)})` }}>{t}</div>))}
    </div>
  </AbsoluteFill>
);

/** Subtitle di ruang kosong di atas kepala tokoh. Kata di antara *bintang* berwarna kuning. */
export const Subtitle: React.FC<{ teks: string; skala?: number; bawah?: boolean }> = ({ teks, skala = 1, bawah }) => (
  <div style={{ position: "absolute", left: 70, right: 130, top: bawah ? 1470 : 335, height: 230, display: "flex", alignItems: "center", justifyContent: "center" }}>
    <div style={{ fontFamily: "Montserrat", fontWeight: 900, fontSize: 82, lineHeight: 1.08, textAlign: "center", color: "#fff", letterSpacing: -1, ...garis(18), filter: "drop-shadow(0 8px 10px rgba(0,0,0,.45))", transform: `scale(${skala})` }}>
      {teks.split("*").map((x, i) => (<span key={i} style={{ color: i % 2 ? "#FFD52E" : "#fff" }}>{x}</span>))}
    </div>
  </div>
);

/** Jawaban dari balik pintu. */
export const Tolak: React.FC<{ f: number }> = ({ f }) => (
  <div style={{ position: "absolute", left: 560, top: 700, transform: `scale(${pop(f)}) rotate(4deg)`, transformOrigin: "80% 100%", background: "#fff", border: "8px solid #14213D", borderRadius: "40px 40px 6px 40px", padding: "14px 40px 20px", fontFamily: "Anton", fontSize: 92, color: "#D3122E" }}>NGGAK!</div>
);
