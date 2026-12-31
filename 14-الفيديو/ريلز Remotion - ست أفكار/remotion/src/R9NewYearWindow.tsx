// Reel 9 — New Year 2027 from the plane window (two Google Flow clips, no text in them).
// The seat clock rolls 23:59:57 → 00:00:00 exactly on the music hit when the first fireworks open,
// then "2027" in gold, a line on the closer shot, and the standard closing.
// Sound: lexin_music ambient (our library) + Openverse CC0 layer (cabin hum by Kinoton, distant fireworks by TRP).
import React from "react";
import { AbsoluteFill, Audio, OffthreadVideo, Sequence, interpolate, staticFile, useVideoConfig } from "remotion";
import { FONT } from "./fonts";
import { Closing, Flash, GOLD, GL, Grain, Lockup, clamp, eo, seg, useT } from "./common";
import { Gloss, Leak, Streak } from "./R7Board";

// music hits (lexin file time 6.351 / 12.759 / 19.551) placed on: first fireworks, the cut, the closing
const M_START = 2.901;
const T1 = 3.45, T2 = 9.858, T3 = 16.65;
export const R9_TOTAL = 23.0;
const A_LEN = 9.767, B_LEN = 6.667;           // pre-slowed, frame-interpolated clips in public/ny

const Clip: React.FC<{ src: string; rate: number; z0: number; z1: number; dur: number }> = ({ src, rate, z0, z1, dur }) => {
  const t = useT();
  const z = interpolate(t, [0, dur], [z0, z1], { extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ transform: `scale(${z})` }}>
      <OffthreadVideo src={staticFile("ny/" + src)} muted playbackRate={rate} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
    </AbsoluteFill>
  );
};

// seat clock: HH:MM:SS with each changed digit rolling up
const STEPS: [number, string][] = [[-99, "23:59:57"], [T1 - 2.3, "23:59:58"], [T1 - 1.15, "23:59:59"], [T1, "00:00:00"]];
const Clock: React.FC = () => {
  const t = useT();
  let k = 0; for (let i = 0; i < STEPS.length; i++) if (t >= STEPS[i][0]) k = i;
  const cur = STEPS[k][1], prev = k > 0 ? STEPS[k - 1][1] : cur, tc = STEPS[k][0];
  const p = k > 0 ? eo(seg(t, tc, tc + 0.3)) : 1;
  const hit = t >= T1;
  const bump = hit ? 1 + 0.14 * Math.sin(Math.PI * seg(t, T1, T1 + 0.5)) : 1;
  const out = eo(seg(t, T1 + 0.95, T1 + 1.5));
  if (out >= 1) return null;
  const glow = hit ? clamp(1 - seg(t, T1, T1 + 1.2)) : 0;
  return (
    <div style={{ position: "absolute", top: 560, left: 0, right: 0, display: "flex", justifyContent: "center",
      opacity: 1 - out, transform: `translateY(${-out * 80}px) scale(${(1 - out * 0.15) * bump})`, filter: out > 0 ? `blur(${out * 10}px)` : undefined }}>
      <div style={{ direction: "ltr", display: "flex", alignItems: "center", gap: 2, padding: "18px 44px 22px", borderRadius: 34,
        background: "linear-gradient(180deg,rgba(10,28,22,.62),rgba(4,16,12,.78))", border: `2px solid ${hit ? GOLD : "rgba(255,255,255,.28)"}`,
        boxShadow: `0 18px 50px rgba(0,0,0,.55), inset 0 2px 0 rgba(255,255,255,.12), 0 0 ${30 + glow * 90}px rgba(246,222,151,${0.15 + glow * 0.6})`,
        backdropFilter: "blur(8px)", fontFamily: FONT, fontWeight: 800, fontSize: 118, lineHeight: 1 }}>
        {cur.split("").map((c, i) => {
          const changed = c !== prev[i] && k > 0;
          const col = hit ? GL : "#fff";
          const st: React.CSSProperties = { position: "absolute", left: 0, right: 0, textAlign: "center", color: col,
            textShadow: hit ? `0 0 ${18 + glow * 30}px rgba(246,222,151,.9)` : "0 0 14px rgba(255,255,255,.35)" };
          return (
            <div key={i} style={{ position: "relative", width: c === ":" ? 34 : 70, height: 128, overflow: "hidden" }}>
              {changed && p < 1 && <div style={{ ...st, color: "#fff", textShadow: "none", transform: `translateY(${-p * 110}%)`, opacity: 1 - p }}>{prev[i]}</div>}
              <div style={{ ...st, transform: changed ? `translateY(${(1 - p) * 110}%)` : undefined, opacity: changed ? p : 1 }}>{c}</div>
            </div>
          );
        })}
      </div>
    </div>
  );
};

// expanding gold ring on the strike of midnight
const Ring: React.FC = () => {
  const t = useT(); const x = seg(t, T1, T1 + 1.1);
  if (x <= 0 || x >= 1) return null;
  const s = 0.4 + eo(x) * 2.2;
  return <div style={{ position: "absolute", left: 540 - 300, top: 624 - 300, width: 600, height: 600, borderRadius: "50%",
    border: `${6 * (1 - x) + 1}px solid ${GL}`, opacity: (1 - x) * 0.8, transform: `scale(${s})`, filter: "blur(1px) drop-shadow(0 0 20px #F6DE97)", mixBlendMode: "screen" }} />;
};

export const NewYearWindow: React.FC = () => {
  const t = useT();
  const { fps } = useVideoConfig();
  const lockOut = clamp(seg(t, T3 - 0.4, T3));
  return (
    <AbsoluteFill style={{ background: "#05080c", fontFamily: FONT }}>
      <Sequence durationInFrames={Math.round(T2 * fps) + 1}>
        <Clip src="a.mp4" rate={A_LEN / T2} z0={1} z1={1.05} dur={T2} />
      </Sequence>
      <Sequence from={Math.round(T2 * fps)} durationInFrames={Math.round((T3 + 0.7 - T2) * fps)}>
        <Clip src="b.mp4" rate={B_LEN / (T3 + 0.7 - T2)} z0={1.06} z1={1.0} dur={T3 + 0.7 - T2} />
      </Sequence>

      {/* readability: soft dark at the top for the logo, light vignette */}
      <AbsoluteFill style={{ background: "linear-gradient(180deg,rgba(0,0,0,.6) 0%,rgba(0,0,0,0) 22%,rgba(0,0,0,0) 78%,rgba(0,0,0,.35) 100%)" }} />

      <div style={{ position: "absolute", top: 96, left: 0, right: 0, display: "flex", justifyContent: "center", opacity: 1 - lockOut,
        filter: "drop-shadow(0 4px 14px rgba(0,0,0,.6))" }}>
        <Lockup light scale={0.56} />
      </div>

      {/* shot A: last seconds of 2026 → midnight → 2027 */}
      <div style={{ position: "absolute", top: 448, left: 0, right: 0 }}>
        <Gloss text="آخر ثوانٍ في 2026" size={62} a={0} b={T1 + 0.2} />
      </div>
      <Clock />
      <Ring />
      <Flash at={T1} d={0.5} o={0.2} c="#FFE7A8" />
      <div style={{ position: "absolute", top: 470, left: 0, right: 0 }}>
        <Gloss text="2027" size={250} gold a={T1 + 1.05} b={T2 - 0.1} />
      </div>
      <Streak at={T1 + 1.25} y={640} />
      <div style={{ position: "absolute", top: 820, left: 0, right: 0 }}>
        <Gloss text="عامٌ جديد… ووجهاتٌ جديدة" size={68} a={T1 + 3.0} b={T2 - 0.1} />
      </div>

      {/* shot B */}
      <Leak at={T2} />
      <div style={{ position: "absolute", top: 330, left: 0, right: 0 }}>
        <Gloss text="تذكرتك إلى كل العالم" size={80} a={T2 + 0.35} b={T3 - 0.05} />
      </div>
      <div style={{ position: "absolute", top: 470, left: 0, right: 0 }}>
        <Gloss text="من الوكيل العام" size={58} gold a={T2 + 1.7} b={T3 - 0.05} />
      </div>
      <div style={{ position: "absolute", top: 552, left: 0, right: 0 }}>
        <Gloss text="للخطوط الجوية العراقية" size={58} gold a={T2 + 2.0} b={T3 - 0.05} />
      </div>

      <Closing t0={T3} cta="رحلتك الأولى في 2027" sub="احجز تذكرتك الآن على الواتساب" />
      <Grain o={0.06} />

      <Audio src={staticFile("ny/music.mp3")} trimBefore={Math.round(M_START * fps)}
        volume={(f) => interpolate(f / fps, [0, 0.3, R9_TOTAL - 1.8, R9_TOTAL], [0.55, 0.85, 0.85, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })} />
      <Audio src={staticFile("ny/sfx.wav")}
        volume={(f) => interpolate(f / fps, [0, T3, T3 + 1.5, R9_TOTAL], [1, 1, 0.45, 0.2], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })} />
    </AbsoluteFill>
  );
};
