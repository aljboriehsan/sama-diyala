// يرسم إطارات مختارة للمراجعة: node scripts/stills.mjs <مجلد الخرج> <ثوانٍ مفصولة بفواصل>
import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition } from "@remotion/renderer";
import path from "node:path";
const [out, list] = process.argv.slice(2);
const browserExecutable = "/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell";
const chromiumOptions = { gl: "swangle" };
const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts"), rspack: true });
const composition = await selectComposition({ serveUrl, id: "FromBaghdad", browserExecutable, chromiumOptions });
for (const s of list.split(",")) {
  const frame = Math.min(composition.durationInFrames - 1, Math.round(parseFloat(s) * composition.fps));
  await renderStill({ serveUrl, composition, frame, output: path.join(out, `t${s}.png`), browserExecutable, chromiumOptions });
  console.log("ok", s);
}
