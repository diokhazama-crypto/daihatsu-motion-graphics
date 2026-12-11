// Procedural textures + shared materials (no image files needed).
// All textures are drawn on <canvas> with a seeded RNG so every frame renders identically.
import * as THREE from "three";

const cache = new Map<string, unknown>();
const memo = <T>(key: string, make: () => T): T => {
  if (!cache.has(key)) cache.set(key, make());
  return cache.get(key) as T;
};

const rng = (seed: number) => () => {
  seed = (seed * 16807) % 2147483647;
  return (seed - 1) / 2147483646;
};

const canvasTex = (key: string, size: number, draw: (g: CanvasRenderingContext2D, s: number, r: () => number) => void, repeat: [number, number] = [1, 1]) =>
  memo("tex:" + key + repeat.join("x"), () => {
    const c = document.createElement("canvas");
    c.width = c.height = size;
    const g = c.getContext("2d")!;
    draw(g, size, rng(key.length * 7919 + size));
    const t = new THREE.CanvasTexture(c);
    t.wrapS = t.wrapT = THREE.RepeatWrapping;
    t.repeat.set(repeat[0], repeat[1]);
    t.colorSpace = THREE.SRGBColorSpace;
    t.anisotropy = 8;
    return t;
  });

const canvasTexWH = (key: string, w: number, h: number, draw: (g: CanvasRenderingContext2D, w: number, h: number, r: () => number) => void, repeat: [number, number] = [1, 1]) =>
  memo("texwh:" + key + repeat.join("x"), () => {
    const c = document.createElement("canvas");
    c.width = w;
    c.height = h;
    const g = c.getContext("2d")!;
    draw(g, w, h, rng(key.length * 104729 + w + h));
    const t = new THREE.CanvasTexture(c);
    t.wrapS = t.wrapT = THREE.RepeatWrapping;
    t.repeat.set(repeat[0], repeat[1]);
    t.colorSpace = THREE.SRGBColorSpace;
    t.anisotropy = 8;
    return t;
  });

const speckle = (g: CanvasRenderingContext2D, s: number, r: () => number, n: number, colors: string[], min = 1, max = 3) => {
  for (let i = 0; i < n; i++) {
    g.fillStyle = colors[Math.floor(r() * colors.length)];
    const w = min + r() * (max - min);
    g.globalAlpha = 0.25 + r() * 0.5;
    g.fillRect(r() * s, r() * s, w, w);
  }
  g.globalAlpha = 1;
};

// ------------------------------------------------------------- textures
export const tex = {
  grass: (rep: [number, number] = [60, 60]) =>
    canvasTex("grass", 256, (g, s, r) => {
      g.fillStyle = "#7cc653";
      g.fillRect(0, 0, s, s);
      // soft patches
      for (let i = 0; i < 30; i++) {
        const x = r() * s, y = r() * s, rad = 20 + r() * 50;
        const gr = g.createRadialGradient(x, y, 0, x, y, rad);
        gr.addColorStop(0, r() > 0.5 ? "rgba(70,150,50,0.35)" : "rgba(160,215,95,0.35)");
        gr.addColorStop(1, "rgba(0,0,0,0)");
        g.fillStyle = gr;
        g.fillRect(0, 0, s, s);
      }
      // blades
      for (let i = 0; i < 1400; i++) {
        const x = r() * s, y = r() * s;
        g.strokeStyle = ["#5aa83c", "#8fd960", "#4c9433", "#a6e070"][Math.floor(r() * 4)];
        g.globalAlpha = 0.6;
        g.beginPath();
        g.moveTo(x, y);
        g.lineTo(x + (r() - 0.5) * 3, y - 3 - r() * 4);
        g.stroke();
      }
      g.globalAlpha = 1;
    }, rep),
  asphalt: (rep: [number, number] = [30, 2]) =>
    canvasTex("asphalt", 256, (g, s, r) => {
      g.fillStyle = "#7e848c";
      g.fillRect(0, 0, s, s);
      speckle(g, s, r, 5000, ["#6a7078", "#949aa2", "#5c6168", "#a8adb3"], 1, 2.5);
      g.strokeStyle = "rgba(50,52,58,0.35)";
      for (let i = 0; i < 6; i++) {
        g.beginPath();
        let x = r() * s, y = r() * s;
        g.moveTo(x, y);
        for (let k = 0; k < 6; k++) {
          x += (r() - 0.5) * 30;
          y += (r() - 0.5) * 30;
          g.lineTo(x, y);
        }
        g.stroke();
      }
    }, rep),
  paving: (rep: [number, number] = [2, 16]) =>
    canvasTex("paving", 256, (g, s, r) => {
      g.fillStyle = "#b9b4aa";
      g.fillRect(0, 0, s, s);
      const n = 4;
      for (let y = 0; y < n * 2; y++)
        for (let x = 0; x < n; x++) {
          const off = y % 2 ? s / n / 2 : 0;
          const v = 175 + Math.floor(r() * 30);
          g.fillStyle = `rgb(${v},${v - 4},${v - 12})`;
          g.fillRect(x * (s / n) + off + 2, y * (s / n / 2) + 2, s / n - 4, s / n / 2 - 4);
        }
      speckle(g, s, r, 1500, ["#8e8a80", "#d8d3c8"], 1, 2);
    }, rep),
  plaster: (color: string, rep: [number, number] = [1, 1]) =>
    canvasTex("plaster" + color, 256, (g, s, r) => {
      g.fillStyle = color;
      g.fillRect(0, 0, s, s);
      speckle(g, s, r, 2500, ["rgba(0,0,0,0.08)", "rgba(255,255,255,0.18)"], 1, 3);
      // stains
      for (let i = 0; i < 6; i++) {
        const x = r() * s, y = r() * s, rad = 15 + r() * 40;
        const gr = g.createRadialGradient(x, y, 0, x, y, rad);
        gr.addColorStop(0, "rgba(90,80,60,0.08)");
        gr.addColorStop(1, "rgba(0,0,0,0)");
        g.fillStyle = gr;
        g.fillRect(0, 0, s, s);
      }
      // dirt band at bottom (texture v=0 is bottom of wall)
      const gr = g.createLinearGradient(0, s, 0, s * 0.72);
      gr.addColorStop(0, "rgba(80,70,55,0.45)");
      gr.addColorStop(1, "rgba(80,70,55,0)");
      g.fillStyle = gr;
      g.fillRect(0, 0, s, s);
    }, rep),
  roof: (rep: [number, number] = [4, 3]) =>
    canvasTex("roof", 256, (g, s, r) => {
      g.fillStyle = "#b9482f";
      g.fillRect(0, 0, s, s);
      const rows = 4, cols = 4;
      for (let y = 0; y < rows; y++)
        for (let x = 0; x < cols; x++) {
          const cx = x * (s / cols) + (y % 2 ? s / cols / 2 : 0);
          const gr = g.createLinearGradient(cx, 0, cx + s / cols, 0);
          const v = r() * 25;
          gr.addColorStop(0, `rgb(${150 + v},${55 + v / 2},${35})`);
          gr.addColorStop(0.5, `rgb(${215 + v},${95 + v / 2},${62})`);
          gr.addColorStop(1, `rgb(${150 + v},${55 + v / 2},${35})`);
          g.fillStyle = gr;
          g.fillRect(cx, y * (s / rows), s / cols - 2, s / rows - 4);
          g.fillStyle = "rgba(60,20,10,0.5)";
          g.fillRect(cx, (y + 1) * (s / rows) - 5, s / cols, 3);
        }
    }, rep),
  wood: () =>
    canvasTex("wood", 128, (g, s, r) => {
      g.fillStyle = "#8a5a35";
      g.fillRect(0, 0, s, s);
      for (let x = 0; x < s; x += 2) {
        g.fillStyle = `rgba(${60 + r() * 40},${35 + r() * 20},${15},${0.15 + r() * 0.25})`;
        g.fillRect(x, 0, 1 + r() * 2, s);
      }
      g.fillStyle = "rgba(40,22,10,0.6)";
      for (let x = 0; x < s; x += s / 4) g.fillRect(x, 0, 2, s);
    }),
  fabric: (color: string) =>
    canvasTex("fabric" + color, 128, (g, s, r) => {
      g.fillStyle = color;
      g.fillRect(0, 0, s, s);
      for (let i = 0; i < s; i += 2) {
        g.fillStyle = "rgba(255,255,255,0.05)";
        g.fillRect(0, i, s, 1);
        g.fillStyle = "rgba(0,0,0,0.05)";
        g.fillRect(i, 0, 1, s);
      }
      speckle(g, s, r, 400, ["rgba(0,0,0,0.12)", "rgba(255,255,255,0.12)"], 1, 1.5);
    }, [3, 3]),
  bark: () =>
    canvasTex("bark", 128, (g, s, r) => {
      g.fillStyle = "#6b4526";
      g.fillRect(0, 0, s, s);
      for (let i = 0; i < 60; i++) {
        g.fillStyle = `rgba(${40 + r() * 30},${25 + r() * 15},10,0.5)`;
        g.fillRect(r() * s, 0, 1 + r() * 3, s);
      }
    }, [1, 2]),
  leaves: (tone: number) =>
    canvasTex("leaves" + tone, 128, (g, s, r) => {
      const base = ["#3f9a3c", "#358a35", "#4fae45", "#2f7d34"][tone % 4];
      g.fillStyle = base;
      g.fillRect(0, 0, s, s);
      for (let i = 0; i < 500; i++) {
        g.fillStyle = r() > 0.5 ? "rgba(140,220,100,0.35)" : "rgba(20,70,25,0.35)";
        g.beginPath();
        g.ellipse(r() * s, r() * s, 2 + r() * 3, 1 + r() * 2, r() * 3, 0, 7);
        g.fill();
      }
    }, [2, 2]),
  tread: () =>
    canvasTex("tread", 128, (g, s) => {
      g.fillStyle = "#26262a";
      g.fillRect(0, 0, s, s);
      g.fillStyle = "#121214";
      for (let i = 0; i < 16; i++) {
        g.save();
        g.translate((i * s) / 16, s / 2);
        g.rotate(0.5);
        g.fillRect(-2, -s / 3, 4, s / 3);
        g.rotate(-1.0);
        g.fillRect(-2, 0, 4, s / 3);
        g.restore();
      }
    }, [6, 1]),

  brick: (rep: [number, number] = [2, 1]) =>
    canvasTex("brick", 256, (g, s, r) => {
      g.fillStyle = "#d9d2c4";
      g.fillRect(0, 0, s, s);
      const rows = 8, cols = 4;
      for (let y = 0; y < rows; y++)
        for (let x = -1; x < cols; x++) {
          const off = y % 2 ? s / cols / 2 : 0;
          const v = r() * 40 - 20;
          g.fillStyle = `rgb(${178 + v},${88 + v * 0.6},${62 + v * 0.4})`;
          g.fillRect(x * (s / cols) + off + 3, y * (s / rows) + 3, s / cols - 6, s / rows - 6);
        }
      speckle(g, s, r, 1800, ["rgba(60,20,10,0.25)", "rgba(255,220,200,0.2)"], 1, 2);
    }, rep),
  stone: (rep: [number, number] = [2, 1]) =>
    canvasTex("stone", 256, (g, s, r) => {
      g.fillStyle = "#5d5a55";
      g.fillRect(0, 0, s, s);
      let y = 0;
      while (y < s) {
        const hh = 22 + r() * 26;
        let x = -r() * 30;
        while (x < s) {
          const ww = 30 + r() * 50;
          const v = r() * 50;
          g.fillStyle = `rgb(${120 + v},${112 + v},${100 + v * 0.8})`;
          g.beginPath();
          g.roundRect(x + 2, y + 2, ww - 4, hh - 4, 6);
          g.fill();
          x += ww;
        }
        y += hh;
      }
      speckle(g, s, r, 2000, ["rgba(0,0,0,0.2)", "rgba(255,255,255,0.15)"], 1, 2);
    }, rep),
  tile: (color = "#eef0f0", rep: [number, number] = [4, 2]) =>
    canvasTex("tile" + color, 128, (g, s, r) => {
      g.fillStyle = "#b9bcbf";
      g.fillRect(0, 0, s, s);
      const n = 4;
      for (let y = 0; y < n; y++)
        for (let x = 0; x < n; x++) {
          g.fillStyle = color;
          g.fillRect(x * (s / n) + 1.5, y * (s / n) + 1.5, s / n - 3, s / n - 3);
          g.fillStyle = "rgba(255,255,255,0.35)";
          g.fillRect(x * (s / n) + 3, y * (s / n) + 3, s / n / 3, 2);
        }
      speckle(g, s, r, 120, ["rgba(0,0,0,0.06)"], 1, 3);
    }, rep),
  metalRoof: (color: string, rep: [number, number] = [6, 1]) =>
    canvasTex("metal" + color, 128, (g, s, r) => {
      const c = new THREE.Color(color);
      for (let x = 0; x < s; x++) {
        const k = 0.72 + 0.28 * Math.cos((x / s) * Math.PI * 2 * 4);
        g.fillStyle = `rgb(${Math.round(c.r * 255 * k)},${Math.round(c.g * 255 * k)},${Math.round(c.b * 255 * k)})`;
        g.fillRect(x, 0, 1, s);
      }
      for (let i = 0; i < 25; i++) {
        g.fillStyle = `rgba(120,70,30,${0.05 + r() * 0.12})`;
        g.fillRect(r() * s, r() * s, 2 + r() * 6, 8 + r() * 30);
      }
    }, rep),
  concreteRoof: (rep: [number, number] = [4, 3]) =>
    canvasTex("concRoof", 256, (g, s, r) => {
      g.fillStyle = "#6f7378";
      g.fillRect(0, 0, s, s);
      const rows = 5;
      for (let y = 0; y < rows; y++)
        for (let x = 0; x < 5; x++) {
          const v = r() * 20;
          const gr = g.createLinearGradient(0, y * (s / rows), 0, (y + 1) * (s / rows));
          gr.addColorStop(0, `rgb(${120 + v},${124 + v},${130 + v})`);
          gr.addColorStop(1, `rgb(${80 + v},${84 + v},${90 + v})`);
          g.fillStyle = gr;
          g.fillRect(x * (s / 5) + (y % 2 ? s / 10 : 0), y * (s / rows), s / 5 - 2, s / rows - 3);
        }
      speckle(g, s, r, 800, ["rgba(40,60,30,0.3)", "rgba(255,255,255,0.15)"], 1, 3);
    }, rep),
  shutter: () =>
    canvasTex("shutter", 128, (g, s) => {
      for (let y = 0; y < s; y += 8) {
        const gr = g.createLinearGradient(0, y, 0, y + 8);
        gr.addColorStop(0, "#c9cdd2");
        gr.addColorStop(0.5, "#9aa0a7");
        gr.addColorStop(1, "#6d737a");
        g.fillStyle = gr;
        g.fillRect(0, y, s, 8);
      }
    }, [1, 3]),
  roster: () =>
    canvasTex("roster", 128, (g, s) => {
      g.fillStyle = "#e9e5dc";
      g.fillRect(0, 0, s, s);
      g.fillStyle = "#2c2a28";
      const n = 4;
      for (let y = 0; y < n; y++)
        for (let x = 0; x < n; x++) {
          g.beginPath();
          g.arc(x * (s / n) + s / n / 2, y * (s / n) + s / n / 2, s / n / 3, 0, 7);
          g.fill();
        }
    }, [4, 1]),
  stripes: (a: string, b: string) =>
    canvasTex("stripes" + a + b, 128, (g, s) => {
      for (let x = 0; x < s; x += 16) {
        g.fillStyle = (x / 16) % 2 ? a : b;
        g.fillRect(x, 0, 16, s);
      }
    }, [3, 1]),
  sign: (text: string, bg: string, fg = "#ffffff") =>
    canvasTexWH("sign" + text + bg, 1024, 256, (g, w, h) => {
      const gr = g.createLinearGradient(0, 0, 0, h);
      gr.addColorStop(0, bg);
      gr.addColorStop(1, "#" + new THREE.Color(bg).multiplyScalar(0.7).getHexString());
      g.fillStyle = gr;
      g.fillRect(0, 0, w, h);
      g.strokeStyle = fg;
      g.lineWidth = 10;
      g.strokeRect(14, 14, w - 28, h - 28);
      g.fillStyle = fg;
      let fs = 150;
      g.font = `900 ${fs}px Montserrat, Arial`;
      const tw = g.measureText(text).width;
      fs = Math.min(fs, (fs * (w - 90)) / tw);
      g.font = `900 ${fs}px Montserrat, Arial`;
      g.textAlign = "center";
      g.textBaseline = "middle";
      g.fillText(text, w / 2, h / 2 + 6);
    }),
  clothes: (seed: number) =>
    canvasTex("clothes" + seed, 64, (g, s, r) => {
      const c = ["#e8433a", "#2f8be0", "#f2c230", "#ffffff", "#3cb34a", "#9b59b6"][seed % 6];
      g.fillStyle = c;
      g.fillRect(0, 0, s, s);
      g.fillStyle = "rgba(255,255,255,0.25)";
      for (let i = 0; i < s; i += 8) g.fillRect(0, i, s, 3);
      speckle(g, s, r, 60, ["rgba(0,0,0,0.1)"], 1, 2);
    }),
  plate: (text: string) =>
    canvasTex("plate" + text, 256, (g, s) => {
      g.fillStyle = "#111";
      g.fillRect(0, 0, s, s);
      g.fillStyle = "#f4f4f4";
      g.font = "bold 92px Montserrat, Arial";
      g.textAlign = "center";
      g.textBaseline = "middle";
      g.fillText(text, s / 2, s / 2 + 4);
      g.strokeStyle = "#f4f4f4";
      g.lineWidth = 8;
      g.strokeRect(8, s / 2 - 70, s - 16, 140);
    }),
  logo: (text: string, bg: string, fg = "#ffffff") =>
    canvasTex("logo" + text + bg, 256, (g, s) => {
      g.fillStyle = bg;
      g.beginPath();
      g.arc(s / 2, s / 2, s / 2 - 4, 0, 7);
      g.fill();
      g.strokeStyle = fg;
      g.lineWidth = 12;
      g.beginPath();
      g.arc(s / 2, s / 2, s / 2 - 22, 0, 7);
      g.stroke();
      g.fillStyle = fg;
      g.font = `900 ${text.length > 2 ? 70 : 130}px Montserrat, Arial`;
      g.textAlign = "center";
      g.textBaseline = "middle";
      g.fillText(text, s / 2, s / 2 + 6);
    }),
  sideText: (text: string, color: string) =>
    canvasTex("side" + text + color, 512, (g, s) => {
      g.clearRect(0, 0, s, s);
      g.fillStyle = color;
      g.font = "900 120px Montserrat, Arial";
      const w = g.measureText(text).width;
      const fs = Math.min(120, (120 * s * 0.92) / Math.max(1, w));
      g.font = `900 ${fs}px Montserrat, Arial`;
      g.textAlign = "center";
      g.textBaseline = "middle";
      g.fillText(text, s / 2, s / 2);
    }),
};

// ------------------------------------------------------------- materials
type MatOpts = { rough?: number; metal?: number; map?: THREE.Texture; clearcoat?: number; emissive?: string; emissiveIntensity?: number; transparent?: boolean; opacity?: number; env?: number };

export const std = (color: string, o: MatOpts = {}) =>
  memo(`std:${color}:${JSON.stringify({ ...o, map: o.map?.uuid })}`, () => {
    const p = {
      color,
      roughness: o.rough ?? 0.65,
      metalness: o.metal ?? 0,
      map: o.map ?? null,
      emissive: o.emissive ?? "#000000",
      emissiveIntensity: o.emissiveIntensity ?? 1,
      transparent: o.transparent ?? false,
      opacity: o.opacity ?? 1,
      envMapIntensity: o.env ?? 0.6,
    };
    if (o.clearcoat) return new THREE.MeshPhysicalMaterial({ ...p, clearcoat: o.clearcoat, clearcoatRoughness: 0.12 });
    return new THREE.MeshStandardMaterial(p);
  });

export const M = {
  paint: (c: string) => std(c, { rough: 0.32, clearcoat: 1, env: 1 }),
  glass: () => std("#22324a", { rough: 0.05, metal: 0.2, clearcoat: 1, env: 1.6 }),
  chrome: () => std("#e8ecf0", { rough: 0.12, metal: 1, env: 1.4 }),
  plastic: (c = "#2a2b2f") => std(c, { rough: 0.7 }),
  rubber: () => std("#2b2b2f", { rough: 0.9, map: tex.tread() }),
  light: (c = "#fff6d0") => std(c, { rough: 0.2, emissive: c, emissiveIntensity: 0.9 }),
  skin: () => std("#f7f2ea", { rough: 0.55 }),
  ink: () => memo("ink", () => new THREE.MeshBasicMaterial({ color: "#16161c", side: THREE.DoubleSide })),
  white: () => memo("whiteBasic", () => new THREE.MeshBasicMaterial({ color: "#ffffff", side: THREE.DoubleSide })),
  outline: () => memo("outline", () => new THREE.MeshBasicMaterial({ color: "#141418", side: THREE.BackSide })),
};
