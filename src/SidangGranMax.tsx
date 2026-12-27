import { AbsoluteFill, Audio, OffthreadVideo, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import "@fontsource/baloo-2/800.css";
import "@fontsource/anton/400.css";
import naskah from "../.claude/skills/iklan-stickman-3d/scripts/naskah.json";

// Lapisan 2D di atas render Blender: subtitel pop-in, bar muatan, kartu penutup.
// Gambar: public/sidang_raw.mp4 (sidang.py), suara: public/sidang.wav (suara.py).
export const SIDANG = { fps: 60, frames: 1830 };

const CTA = {
  brand: "DAIHATSU GRAN MAX",
  promo: ["Promo Akhir Tahun", "DP Ringan", "Angsuran Bersahabat"],
  name: "DIO DAIHATSU",
  phone: "0822-5699-6949",
  fine: "*Syarat & ketentuan berlaku",
};

const FONT = "'Baloo 2', sans-serif";
const outline = (w: number, c = "#15101a"): React.CSSProperties => ({ WebkitTextStroke: `${w}px ${c}`, paintOrder: "stroke fill" });

const usePop = (at: number, damping = 11) => {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();
  return spring({ frame: f - at * fps, fps, config: { damping, stiffness: 260, mass: 0.6 } });
};

const Caption: React.FC<{ a: number; text: string }> = ({ a, text }) => {
  const s = usePop(a);
  return (
    <div style={{ position: "absolute", top: "75.5%", left: 60, right: 60, textAlign: "center", transform: `scale(${0.6 + 0.4 * s}) rotate(${(1 - s) * -4}deg)`,
      fontFamily: FONT, fontWeight: 800, fontSize: text.length > 24 ? 84 : text.length < 9 ? 128 : 100, lineHeight: 1.02, color: "#fff", ...outline(22), filter: "drop-shadow(0 8px 0 rgba(0,0,0,.35))" }}>
      {text.split(" ").map((w, i) => (
        <span key={i} style={{ color: /^[A-Z]{3,}|^DIA/.test(w) ? "#ffd92e" : "#fff" }}>{w} </span>
      ))}
    </div>
  );
};

const LoadBar: React.FC<{ t: number }> = ({ t }) => {
  const s = usePop(13.55);
  const u = interpolate(t, [13.7, 15.45], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <div style={{ position: "absolute", top: "77%", left: 120, right: 120, padding: "24px 38px 32px", background: "#fff", border: "8px solid #15101a", borderRadius: 40, transform: `scale(${s})`,
      boxShadow: "0 12px 0 rgba(0,0,0,.3)", fontFamily: FONT, fontWeight: 800, fontSize: 60, color: "#15101a", lineHeight: 1.1 }}>
      <div style={{ display: "flex", justifyContent: "space-between" }}><span>{u < 1 ? "Muat dagangan…" : "Siap jalan!"}</span><span>{Math.round(u * 100)}%</span></div>
      <div style={{ height: 34, borderRadius: 20, background: "#e7e2ee", border: "5px solid #15101a", marginTop: 12, overflow: "hidden" }}>
        <div style={{ height: "100%", width: `${u * 100}%`, background: "linear-gradient(90deg,#ff7a1a,#ffd92e)" }} />
      </div>
    </div>
  );
};

const EndCard: React.FC = () => {
  const a = usePop(26.7), b = usePop(27.3, 22), c = usePop(27.9);
  return (
    <div style={{ position: "absolute", top: 120, left: 50, right: 50, textAlign: "center", fontFamily: FONT, fontWeight: 800 }}>
      <div style={{ fontFamily: "Anton", fontWeight: 400, fontSize: 118, lineHeight: 1.1, color: "#fff", ...outline(20), transform: `scale(${a}) rotate(-2deg)` }}>{CTA.brand}</div>
      <div style={{ display: "flex", justifyContent: "center", gap: 14, marginTop: 14, transform: `scale(${b})` }}>
        {CTA.promo.map((p, i) => (
          <span key={p} style={{ background: ["#ffd92e", "#fff", "#ffd92e"][i], border: "6px solid #15101a", borderRadius: 24, padding: "4px 16px 0", fontSize: 35, color: "#15101a", whiteSpace: "nowrap" }}>{p}</span>
        ))}
      </div>
      <div style={{ display: "inline-block", marginTop: 20, background: "#18b85a", color: "#fff", border: "7px solid #15101a", borderRadius: 36, padding: "8px 40px 2px", fontSize: 56, whiteSpace: "nowrap", lineHeight: 1.15, boxShadow: "0 10px 0 rgba(0,0,0,.3)", transform: `scale(${c})` }}>
        {CTA.name} · {CTA.phone}
      </div>
    </div>
  );
};

export const SidangGranMax: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / SIDANG.fps;
  const line = naskah.lines.find(([a], i) => t >= (a as number) && t < Math.min((naskah.lines[i][1] as number) + 0.15, (naskah.lines[i + 1]?.[0] as number) ?? 99));
  return (
    <AbsoluteFill style={{ background: "#1b93d8" }}>
      <OffthreadVideo src={staticFile("sidang_raw.mp4")} muted style={{ width: "100%", height: "100%", objectFit: "cover" }} />
      <Audio src={staticFile("sidang.wav")} />
      {line && <Caption key={line[0] as number} a={line[0] as number} text={line[4] as string} />}
      {t >= 13.5 && t < 15.7 && <LoadBar t={t} />}
      {t >= 26.7 && <EndCard />}
      {t >= 26.7 && <div style={{ position: "absolute", bottom: 150, width: "100%", textAlign: "center", fontFamily: FONT, fontSize: 30, color: "#fff", ...outline(7) }}>{CTA.fine}</div>}
      <AbsoluteFill style={{ background: "#000", opacity: interpolate(f, [SIDANG.frames - 15, SIDANG.frames - 1], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }) }} />
    </AbsoluteFill>
  );
};
