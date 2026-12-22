import "@fontsource/montserrat/700.css";
import "@fontsource/montserrat/800.css";
import "@fontsource/playfair-display/700-italic.css";
import React, { useEffect, useLayoutEffect, useRef, useState } from "react";
import { AbsoluteFill, Audio, Easing, cancelRender, continueRender, delayRender, interpolate, random, staticFile, useCurrentFrame } from "remotion";
import { ss } from "../glow/world";
import { A, FPS, bell, createWorld } from "./world";
import data from "./data.json";

const PLUM = "#5A2447", ROSE = "#D83A73", TEAL = "#17876F", SANS = "Montserrat, Arial, sans-serif";
const cl = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const out = (t: number, a: number, d = 0.5) => interpolate(t, [a, a + d], [0, 1], { ...cl, easing: Easing.out(Easing.poly(4)) });
const pop = (t: number, a: number, b = 99) => interpolate(t, [a, a + 0.38], [0, 1], { ...cl, easing: Easing.out(Easing.back(1.8)) }) * (1 - ss(t, b - 0.18, b));

const JUDUL: [number, string, string, string?][] = [
  [A.mahal, "Skincare", "Harus mahal?!"], [A.tenang, "Tenang,", "Bisa hemat"], [A.kerja, "Seharian", "Sibuk banget?"], [A.cukup, "Cukup", "3 produk dasar"],
  [A.wash, "Facial wash", "Bersihkan lembut", "1"], [A.moist, "Pelembap", "Jaga kelembapan", "2"], [A.spf, "Sunscreen", "Tangkal sinar UV", "3"], [A.malam, "Rutinitas malam", "Bersihkan dulu"],
  [A.lembap2, "Setelah bersih", "Pakai pelembap"], [A.lain, "Toner, serum, masker", "Wajib juga?"], [A.opsi, "Produk tambahan", "Opsional, kok"], [A.kunci, "Kuncinya?", "Konsisten"], [A.glow, "Wajah glowing,", "Dompet dehidrasi?!"], [A.ngeh, "Kok baru", "Ngeh, kan?"],
];
const Judul: React.FC<{ t: number; night: number }> = ({ t, night }) => {
  let i = JUDUL.length - 1; while (i > 0 && t < JUDUL[i][0]) i--; const [s, a, b, no] = JUDUL[i]; const e = JUDUL[i + 1]?.[0] ?? 99; const o = 1 - ss(t, e - 0.12, e); const k = (d: number) => (i ? out(t, s + d) : 1); const n = night > 0.5;
  const rise = (d: number, x: React.ReactNode) => <div style={{ opacity: k(d), transform: `translateY(${(1 - k(d)) * 40}px)` }}>{x}</div>; const glow = n ? "0 4px 30px rgba(50,30,90,.75)" : "0 0 24px rgba(255,255,255,.95), 0 0 60px rgba(255,255,255,.85)";
  return <div style={{ position: "absolute", top: 138, width: "100%", textAlign: "center", opacity: o, textShadow: glow }}>
    {rise(0, <div style={{ font: `700 50px/1.25 ${SANS}`, color: n ? "#fff" : PLUM, display: "flex", justifyContent: "center", alignItems: "center", gap: 18 }}>{no && <span style={{ width: 66, height: 66, borderRadius: 40, background: ROSE, color: "#fff", display: "grid", placeItems: "center", font: `800 40px/1 ${SANS}`, textShadow: "none" }}>{no}</span>}{a}</div>)}
    {rise(0.08, <div style={{ font: `italic 700 ${b.length > 16 ? 104 : 118}px/1.16 'Playfair Display', serif`, color: n ? "#FFC2D6" : ROSE, letterSpacing: -2 }}>{b}</div>)}
  </div>;
};
const Teks: React.FC<{ t: number }> = ({ t }) => {
  const w = data.words; let i = w.findIndex((x) => t < x.e); if (i < 0) i = w.length - 1; const l = w.filter((x) => x.l === w[i].l); const k = out(t, l[0].s - 0.02, 0.22);
  const len = l.reduce((a, x) => a + x.w.length + 1, 0); let n = 0; const rows = len > 27 ? [l.filter((x) => (n += x.w.length + 1) <= len / 2 + 5)] : [l]; if (len > 27) rows.push(l.slice(rows[0].length));
  return <div style={{ position: "absolute", left: 60, right: 60, top: 1490, display: "flex", justifyContent: "center" }}>
    <div style={{ background: "rgba(255,255,255,.93)", borderRadius: 40, padding: "18px 26px", boxShadow: "0 14px 44px rgba(140,60,100,.22)", textAlign: "center", font: `800 49px/1.42 ${SANS}`, letterSpacing: -0.5, maxWidth: 900, transform: `scale(${0.94 + 0.06 * k})`, opacity: 0.4 + 0.6 * k }}>
      {rows.map((q, i) => <div key={i} style={{ whiteSpace: "nowrap" }}>{q.map((x, j) => { const on = t >= x.s && t < x.e; return <span key={j} style={{ display: "inline-block", padding: "0 11px", borderRadius: 18, color: on ? "#fff" : t >= x.e ? ROSE : PLUM, background: on ? ROSE : "transparent" }}>{x.w}</span>; })}</div>)}
    </div></div>;
};
const Pil: React.FC<{ x: number; y: number; k: number; c?: string; s?: number; children: React.ReactNode }> = ({ x, y, k, c = PLUM, s = 40, children }) => k <= 0.01 ? null : <div style={{ position: "absolute", left: x, top: y, transform: `translate(-50%,-50%) scale(${k})`, background: c, color: "#fff", font: `800 ${s}px/1 ${SANS}`, padding: `${s * 0.55}px ${s * 0.85}px`, borderRadius: 99, border: "5px solid #fff", whiteSpace: "nowrap", boxShadow: "0 12px 30px rgba(100,30,70,.25)" }}>{children}</div>;

// kartu penampang kulit: kiri = tanpa, kanan = dengan
const Kulit: React.FC<{ t: number; a: number; b: number; m: "wash" | "moist" | "spf"; l: string; r: string }> = ({ t, a, b, m, l, r }) => {
  if (t < a || t > b) return null; const k = out(t, a, 0.5) * (1 - ss(t, b - 0.22, b)), q = t - a, W = 440, id = m; const pr = ss(q, 0.45, 1.35);
  const cells = (s: number) => Array.from({ length: 4 }, (_, y) => Array.from({ length: 8 }, (_, x) => { const cx = x * 64 - (y % 2) * 32 + 4, cy = 172 + y * 40; const dry = m === "moist" && s === 0 ? pr : 0; return <g key={`${y}${x}`}><rect x={cx} y={cy + 5} width={60} height={36} rx={16} fill="#C96A6E" opacity=".45" /><rect x={cx + dry * 3} y={cy + dry * 2} width={60 - dry * 6} height={36 - dry * 4} rx={16} fill={`url(#k${y}${dry > 0.5 ? "d" : ""})`} /><rect x={cx + 9} y={cy + 6} width={26} height={7} rx={4} fill="#fff" opacity=".4" /><ellipse cx={cx + 31} cy={cy + 21} rx={7} ry={5} fill="#C24C6C" opacity=".65" /></g>; }));
  const half = (s: number) => <g>
    <rect width={W + 8} height="340" fill={m === "spf" ? "#EFE6FF" : "#EAF6FF"} />
    {m === "spf" && Array.from({ length: 6 }, (_, i) => { const u = (q * 1.3 + i * 0.29) % 1, x = 45 + i * 70; if (s === 0) { const y = -40 + u * 330; return <g key={i} opacity={1 - ss(u, 0.85, 1)}><rect x={x} y={y - 60} width="11" height="90" rx="6" fill="#9B6BFF" /><circle cx={x + 5.5} cy={y + 32} r="11" fill="#7A45EB" /></g>; } const h = 0.5, y = u < h ? -60 + (u / h) * 195 : 135 - ((u - h) / h) * 170; return <rect key={i} x={x} y={y - 60} width="11" height="80" rx="6" fill="#9B6BFF" opacity={1 - ss(u, 0.85, 1)} transform={u < h ? undefined : `rotate(${i % 2 ? 32 : -32} ${x + 5} ${y + 20})`} />; })}
    {cells(s)}
    {m === "spf" && s === 0 && <rect y="172" width={W} height="170" fill="#E8323C" opacity={0.12 + 0.1 * Math.sin(q * 8)} />}
    {m === "spf" && s === 1 && <g><rect x="-10" y="142" width={(W + 20) * pr} height="28" rx="14" fill="#FFD25E" /><rect x="6" y="147" width={Math.max(0, W * pr - 24)} height="7" rx="4" fill="#fff" opacity=".7" /></g>}
    {m === "wash" && Array.from({ length: 17 }, (_, i) => { const x = 18 + i * 25 + random(`q${i}`) * 8, y = 163 - (i % 3) * 13, go = s ? ss(pr * 1.4, x / W, x / W + 0.3) : 0; return <g key={i} opacity={1 - go} transform={`translate(${x + go * 90} ${y - go * 60}) rotate(${i * 40 + go * 200})`}><ellipse rx="13" ry="10" fill={i % 3 ? "#8A5A42" : "#D9A94F"} /><ellipse cx="-4" cy="-3" rx="4" ry="3" fill="#fff" opacity=".4" /></g>; })}
    {m === "wash" && s === 1 && Array.from({ length: 26 }, (_, i) => { const x = pr * (W + 180) - 90 - random(`w${i}`) * 150, y = 160 - random(`v${i}`) * 66; return <circle key={i} cx={x} cy={y + Math.sin(q * 9 + i) * 4} r={12 + random(`z${i}`) * 17} fill="#fff" stroke="#A8DDF5" strokeWidth="3" />; })}
    {m === "moist" && Array.from({ length: 13 }, (_, i) => { const x = 24 + i * 32, u = (q * 0.7 + random(`m${i}`)) % 1; const y = s ? 195 + (i % 4) * 36 + Math.sin(q * 3 + i) * 5 : 170 - u * 150; return <path key={i} d="M0 -17 Q15 3 0 13 Q-15 3 0 -17Z" fill="#3FA9F0" stroke="#fff" strokeWidth="3" transform={`translate(${x} ${y}) scale(${s ? 0.95 : 1.05})`} opacity={s ? 1 : (1 - u) * 0.95} />; })}
    {m === "moist" && s === 1 && <g><rect x="-10" y="140" width={(W + 20) * pr} height="30" rx="15" fill="#FFB9CC" /><rect x="6" y="146" width={Math.max(0, W * pr - 24)} height="7" rx="4" fill="#fff" opacity=".75" /></g>}
  </g>;
  return <div style={{ position: "absolute", left: 90, top: 1128, width: 900, height: 332, opacity: Math.min(1, k * 1.5), transform: `perspective(1400px) translateY(${(1 - k) * 160}px) rotateX(${10 - 6 * k + Math.sin(t * 1.6) * 1.5}deg) rotateY(${Math.sin(t * 1.1) * 3}deg)`, borderRadius: 44, overflow: "hidden", border: "9px solid #fff", boxShadow: "0 26px 60px rgba(120,40,80,.35)" }}>
    <svg width="900" height="332" viewBox="0 0 900 332" style={{ position: "absolute", left: -9, top: 0 }}><defs>{["#FFD0BA", "#FFB9A6", "#FB9F97", "#F08A8B"].map((c, i) => <React.Fragment key={i}><linearGradient id={`k${i}`} x2="0" y2="1"><stop offset="0" stopColor="#FFE3D3" /><stop offset=".5" stopColor={c} /></linearGradient><linearGradient id={`k${i}d`} x2="0" y2="1"><stop offset="0" stopColor="#F3DCC8" /><stop offset=".6" stopColor="#DDB59C" /></linearGradient></React.Fragment>)}<clipPath id={`c${id}`}><rect width={W + 6} height="340" /></clipPath></defs>
      <g clipPath={`url(#c${id})`}>{half(0)}</g><g transform="translate(456 0)" clipPath={`url(#c${id})`}>{half(1)}</g><rect x="444" width="12" height="340" fill="#fff" /></svg>
    {[l, r].map((x, i) => <div key={i} style={{ position: "absolute", top: 14, left: i ? 462 : 16, background: i ? TEAL : PLUM, color: "#fff", font: `800 29px/1 ${SANS}`, padding: "13px 22px", borderRadius: 40 }}>{x}</div>)}
  </div>;
};

const LANGIT: Record<string, string> = { jalan: "linear-gradient(180deg,#A9D8FB,#DDEBFF 45%,#FFE9DC)", taman: "linear-gradient(180deg,#BFDDFB 0%,#E4DBFA 34%,#FFDCE6 62%,#FFEBD2 100%)" };
export const Skincare: React.FC = () => {
  const f = useCurrentFrame(), t = f / FPS; const ch = useRef<HTMLCanvasElement>(null), a = useRef<HTMLCanvasElement>(null), b = useRef<HTMLCanvasElement>(null), bl = useRef<HTMLCanvasElement>(null), wa = useRef<HTMLDivElement>(null), wb = useRef<HTMLDivElement>(null);
  const [w, setW] = useState<Awaited<ReturnType<typeof createWorld>> | null>(null); const [h] = useState(() => delayRender("memuat karakter", { timeoutInMilliseconds: 170000 }));
  useEffect(() => { Promise.all(["700 30px Montserrat", "800 30px Montserrat", "italic 700 60px 'Playfair Display'"].map((x) => document.fonts.load(x))).then(() => createWorld({ ch: ch.current!, a: a.current!, b: b.current! })).then(setW).catch(cancelRender); }, []);
  useLayoutEffect(() => { if (!w) return; const r = w.draw(f); const g = bl.current!.getContext("2d")!; g.clearRect(0, 0, 216, 384); g.drawImage(ch.current!, 0, 0, 216, 384);
    wa.current!.style.display = r.wipe < 1 ? "block" : "none"; wa.current!.style.background = LANGIT[r.prev] ?? "#fff"; wb.current!.style.background = LANGIT[r.set] ?? "#fff"; const p = ss(r.wipe, 0, 1) * 130; const m = r.wipe < 1 ? `linear-gradient(105deg, #000 ${p - 30}%, transparent ${p}%)` : "none"; wb.current!.style.maskImage = m; wb.current!.style.webkitMaskImage = m; continueRender(h); }, [w, f, h]);
  const full: React.CSSProperties = { position: "absolute", width: 1080, height: 1920 }; const bgc: React.CSSProperties = { ...full, filter: "blur(3.5px)", transform: "scale(1.015)" };
  const night = bell(t, A.malam - 0.25, A.lain + 0.25, 0.5); const day = 1 - night; const hot = bell(t, A.jalan, A.cukup, 0.4);
  return <AbsoluteFill style={{ background: "#FFE3EA" }}>
    <Audio src={staticFile("skincare_audio.wav")} />
    <div ref={wa} style={full}><canvas ref={a} width={405} height={720} style={bgc} /></div><div ref={wb} style={full}><canvas ref={b} width={405} height={720} style={bgc} /></div>
    <div style={{ ...full, background: `radial-gradient(circle at 82% 17%, rgba(255,247,215,${0.55 * day + 0.45 * hot}), rgba(255,226,180,${0.22 * day + 0.3 * hot}) 25%, transparent 55%)` }} />
    <div style={{ ...full, background: "linear-gradient(180deg, rgba(255,255,255,.5), rgba(255,255,255,.18) 18%, transparent 30%)", opacity: day }} />
    <svg style={full} viewBox="0 0 1080 1920">{Array.from({ length: 12 }, (_, i) => { const x = (i * 137.5) % 1080, y = (((i * 311) % 1920) - t * (22 + (i % 5) * 9) + 7680) % 1920; return <circle key={i} cx={x + Math.sin(t + i) * 22} cy={y} r={16 + ((i * 29) % 46)} fill={["#fff", "#FFE7B8", "#FFCFE0"][i % 3]} opacity={0.12 + 0.08 * Math.sin(t * 1.6 + i * 2)} />; })}</svg>
    <canvas ref={ch} style={{ ...full, filter: "saturate(1.16) contrast(1.05)" }} />
    <canvas ref={bl} width={216} height={384} style={{ ...full, filter: "blur(16px)", mixBlendMode: "screen", opacity: 0.14 }} />
    <Kulit t={t} a={A.wash + 0.15} b={A.moist} m="wash" l="Kotoran" r="Dibilas" /><Kulit t={t} a={A.moist + 0.02} b={A.spf} m="moist" l="Tanpa pelembap" r="Lembap" /><Kulit t={t} a={A.spf + 0.02} b={A.malam} m="spf" l="Tanpa sunscreen" r="Pakai sunscreen" />
    <Pil x={800} y={560} k={pop(t, A.tapi + 0.1, 4.45)} c={ROSE} s={36}>Saldo Rp153.000</Pil>
    <Pil x={215} y={600} k={pop(t, 9.1, 9.9)} c={ROSE}>Antar anak</Pil><Pil x={215} y={600} k={pop(t, 10.0, 10.5)} c={TEAL}>Belanja</Pil><Pil x={215} y={640} k={pop(t, 10.95, 12.15)} c="#D9720A">Panas!</Pil><Pil x={215} y={620} k={pop(t, 8.05, 8.9)} c={PLUM}>Rapat 09.00</Pil>
    {[["Facial wash", 13.05], ["Pelembap", 13.5], ["Sunscreen", 14.0]].map(([x, s], i) => <Pil key={i} x={[230, 540, 850][i]} y={1425} k={pop(t, s as number, A.wash - 0.05) * 0.9} c={[TEAL, ROSE, "#C97A08"][i]} s={34}>{x}</Pil>)}
    {([["Toner", 29.25, 160, 530], ["Serum", 29.8, 925, 500], ["Essence", 30.55, 165, 1275], ["Masker", 32.0, 915, 1262]] as [string, number, number, number][]).map(([x, s, px, py]) => <Pil key={x} x={px} y={py} k={pop(t, s + 0.1, A.opsi) * 0.9} s={34}>{x}</Pil>)}
    <Pil x={540} y={432} k={pop(t, 33.7, 36.9)} c={PLUM} s={36}>Sesuai kebutuhan & anggaran</Pil><Pil x={540} y={1180} k={pop(t, 34.9, 36.9)} c={TEAL} s={34}>3 dasar</Pil>
    <Pil x={540} y={1395} k={pop(t, 42.3, 43.3)} c={ROSE} s={38}>Dompet kering...</Pil>
    <Pil x={300} y={1405} k={pop(t, 45.0) * (1 + 0.05 * Math.sin(t * 9))} c={ROSE} s={46}>+ Follow</Pil><Pil x={775} y={1405} k={pop(t, 45.52) * (1 + 0.05 * Math.sin(t * 9 + 1.5))} c={PLUM} s={46}>Share ↗</Pil>
    <Judul t={t} night={night} /><Teks t={t} />
    <div style={{ position: "absolute", left: 140, right: 140, top: 104, height: 9, borderRadius: 9, background: "rgba(255,255,255,.65)" }}><div style={{ width: `${(t / A.end) * 100}%`, height: 9, borderRadius: 9, background: ROSE }} /></div>
  </AbsoluteFill>;
};
export const skincareMeta = { durationInFrames: data.frames, fps: FPS };
