const SH = "/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell";
import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition } from "@remotion/renderer";
import path from "path";
const [,, id, out, ...times] = process.argv;
const root = process.cwd();
const serveUrl = await bundle({ entryPoint: path.join(root, "src/index.ts") });
const comp = await selectComposition({ serveUrl, id, browserExecutable: SH });
for (const tt of times) {
  const frame = Math.min(comp.durationInFrames - 1, Math.round(parseFloat(tt) * comp.fps));
  await renderStill({ composition: comp, serveUrl, frame, output: `${out}/f_${tt}.jpg`, imageFormat: "jpeg", scale: 0.5, browserExecutable: SH });
  console.log("ok", tt);
}
