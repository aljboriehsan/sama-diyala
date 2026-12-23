// Reel 8 — the lit street board, second cut (Ihsan, 23 Dec 2026): his new photos (pan / zoom) and clips,
// framed so the outdoor generators and the neighbour shop never show (neighbour blurred in the photo bases).
// Same captions, effects and closing as Reel 7.
// No caption plates: glossy outlined text (dark edge + gold/white gloss + glow) readable on any shot,
// word-by-word blur reveal, shine sweep, light leaks on cuts, bokeh, push-in on every shot, grain.
import React from "react";
import { AbsoluteFill, Audio, Easing, Img, OffthreadVideo, Sequence, interpolate, staticFile, useVideoConfig } from "remotion";
import { FONT } from "./fonts";
import { G, GOLD, GL, Grain, Lockup, NUMBERS, PH, PIN, SOC, WA, clamp, eo, img, rng, seg, useT } from "./common";

const B = 0.50485, DROP = 16.219;                   // the_mountain-travel-487023: beat and drop (file time)
type ShotDef = { v?: string; i?: string; iw?: number; ih?: number; from?: number[]; to?: number[]; b: number; rate?: number };
// photo shots: crop rect [x, y, w] in photo pixels (h = w * 16/9), eased from -> to
const SHOTS: ShotDef[] = [
  { i: "board2/p5994.jpg", iw: 1512, ih: 2016, from: [0, 10, 810], to: [259, 10, 810], b: 6 },
  { v: "board2/v5975.mp4", b: 4 },
  { i: "board2/p5991.jpg", iw: 1512, ih: 2016, from: [420, 90, 580], to: [350, 0, 714], b: 5 },
  { v: "board2/v5990.mp4", b: 4 },
  { i: "board2/p5981.jpg", iw: 1449, ih: 2576, from: [150, 0, 1159], to: [180, 60, 860], b: 5 },
  { v: "board/c6.mp4", b: 6 },
];
const CL_BEATS = 11;
const starts: number[] = []; { let s = 0; for (const { b } of SHOTS) { starts.push(s); s += b * B; } starts.push(s); }
const CL = starts[SHOTS.length];
export const R8_TOTAL = +(CL + CL_BEATS * B).toFixed(3);
const M_START = DROP - starts[1];

const GOLD_FILL = "linear-gradient(180deg,#FFF3C9 0%,#F6DE97 28%,#C9A44C 62%,#8E6B22 100%)";
const WHITE_FILL = "linear-gradient(180deg,#FFFFFF 0%,#FFFFFF 55%,#DDEBDF 100%)";

// glossy outlined text: stroke layer underneath, gradient fill + moving shine on top, soft glow behind
const Gloss: React.FC<{ text: string; size: number; gold?: boolean; a: number; b: number; d?: number }> = ({ text, size, gold, a, b, d = 0 }) => {
  const t = useT();
  const words = text.split(" ");
  const out = clamp((b - t) / 0.2);
  const shine = seg(t, a + d + 0.35, a + d + 1.25);
  const word = (w: string, i: number, layer: number) => {
    const x = a <= 0.001 ? 1 : eo(seg(t, a + d + i * 0.09, a + d + i * 0.09 + 0.45));
    const common: React.CSSProperties = { display: "inline-block", opacity: x * out, transform: `translateY(${(1 - x) * 46}px) scale(${1 + (1 - x) * 0.18})`, filter: `blur(${(1 - x) * 12 + (1 - out) * 10}px)`, margin: `0 ${size * 0.12}px` };
    if (layer === 0) return <span key={i} style={{ ...common, color: "#04200F", WebkitTextStroke: `${size * 0.12}px #04200F` }}>{w}</span>;
    if (layer === 1) return <span key={i} style={{ ...common, color: gold ? GOLD : "#fff", filter: `${common.filter} blur(18px)`, opacity: x * out * 0.55 }}>{w}</span>;
    return (
      <span key={i} style={{ ...common, color: "transparent", WebkitBackgroundClip: "text", backgroundClip: "text",
        backgroundImage: `linear-gradient(105deg, transparent ${-30 + shine * 160}%, rgba(255,255,255,.95) ${-18 + shine * 160}%, transparent ${-6 + shine * 160}%), ${gold ? GOLD_FILL : WHITE_FILL}` }}>{w}</span>
    );
  };
  const line = (layer: number) => (
    <div style={{ position: layer === 2 ? "relative" : "absolute", inset: 0, whiteSpace: "nowrap", textAlign: "center",
      filter: layer === 0 ? "drop-shadow(0 8px 22px rgba(0,0,0,.65))" : undefined }}>{words.map((w, i) => word(w, i, layer))}</div>
  );
  return (
    <div style={{ position: "relative", fontFamily: FONT, fontWeight: 800, fontSize: size, lineHeight: 1.25, direction: "rtl" }}>
      {line(0)}{line(1)}{line(2)}
    </div>
  );
};

// thin anamorphic gold streak passing through the title as it lands
const Streak: React.FC<{ at: number; y: number }> = ({ at, y }) => {
  const t = useT(); const x = seg(t, at, at + 0.7);
  if (x <= 0 || x >= 1) return null;
  return <div style={{ position: "absolute", left: 0, right: 0, top: y, height: 4, background: `linear-gradient(90deg,transparent,${GL},#fff,${GL},transparent)`,
    transform: `scaleX(${eo(x) * 1.2})`, opacity: Math.sin(x * Math.PI), filter: "blur(1px) drop-shadow(0 0 14px #F6DE97)", mixBlendMode: "screen" }} />;
};

// warm light leak sweeping across on a cut
const Leak: React.FC<{ at: number }> = ({ at }) => {
  const t = useT(); const x = seg(t, at - 0.08, at + 0.55);
  if (x <= 0 || x >= 1) return null;
  return <AbsoluteFill style={{ mixBlendMode: "screen", opacity: Math.sin(x * Math.PI) * 0.85,
    background: `radial-gradient(700px 1100px at ${-20 + x * 140}% 40%, rgba(255,214,140,.85), rgba(201,164,76,.35) 40%, transparent 70%)` }} />;
};

const Bokeh: React.FC = () => {
  const t = useT(); const r = rng(77);
  return (
    <AbsoluteFill style={{ mixBlendMode: "screen", pointerEvents: "none" }}>
      {Array.from({ length: 22 }, (_, i) => {
        const x = r() * 1080, s = 20 + r() * 70, sp = 30 + r() * 60, ph = r() * 1920, o = 0.10 + r() * 0.22;
        const y = 1920 - ((ph + t * sp) % 2100);
        return <div key={i} style={{ position: "absolute", left: x + Math.sin(t * 0.7 + i) * 20, top: y, width: s, height: s, borderRadius: "50%",
          background: "radial-gradient(circle, rgba(255,226,160,.9), rgba(201,164,76,.25) 55%, transparent 70%)", opacity: o, filter: "blur(2px)" }} />;
      })}
    </AbsoluteFill>
  );
};

const Shot: React.FC<{ s: ShotDef; dur: number; blur?: number }> = ({ s, dur, blur = 0 }) => {
  const t = useT();   // local inside Sequence
  const filter = blur ? `blur(${blur}px) brightness(.62) saturate(1.1)` : undefined;
  if (s.v) {
    const z = interpolate(t, [0, dur], [1.04, 1.12]);
    return (
      <AbsoluteFill style={{ overflow: "hidden", background: "#000" }}>
        <OffthreadVideo src={staticFile(s.v)} muted playbackRate={s.rate ?? 1}
          style={{ width: "100%", height: "100%", objectFit: "cover", transform: `scale(${z})`, filter }} />
      </AbsoluteFill>
    );
  }
  const p = Easing.inOut(Easing.cubic)(clamp(t / dur));
  const [x, y, w] = s.from!.map((v, k) => v + (s.to![k] - v) * p);
  const sc = 1080 / w;
  return (
    <AbsoluteFill style={{ overflow: "hidden", background: "#000" }}>
      <Img src={staticFile(s.i!)} style={{ position: "absolute", left: -x * sc, top: -y * sc, width: s.iw! * sc, height: s.ih! * sc, maxWidth: "none", filter }} />
    </AbsoluteFill>
  );
};

// small mark at the top on every shot: our symbol + name, gold hairline, Iraqi Airways bird (smaller)
const Mark: React.FC = () => {
  const t = useT(); const o = 1 - seg(t, CL - 0.3, CL);
  return (
    <div style={{ position: "absolute", top: 140, left: 0, right: 0, display: "flex", justifyContent: "center", alignItems: "center", gap: 22, opacity: o,
      filter: "drop-shadow(0 3px 10px rgba(0,0,0,.75)) drop-shadow(0 0 2px rgba(0,0,0,.9))", direction: "rtl", fontFamily: FONT }}>
      <Img src={img("sym-white.svg")} style={{ height: 66 }} />
      <div style={{ color: "#fff", fontWeight: 800, fontSize: 46, lineHeight: 1, paddingBottom: 6 }}>سماء ديالى</div>
      <div style={{ width: 2, height: 54, background: GOLD }} />
      <Img src={img("ia-bird-white.png")} style={{ height: 50 }} />
    </div>
  );
};

const Closing: React.FC = () => {
  const t = useT() - CL;
  if (t < -0.01) return null;
  const edge = "drop-shadow(0 4px 12px rgba(0,0,0,.6))";
  const r = (a: number, dy = 40) => { const x = eo(seg(t, a, a + 0.5)); return { opacity: x, transform: `translateY(${(1 - x) * dy}px)`, filter: `blur(${(1 - x) * 8}px) ${edge}` }; };
  return (
    <AbsoluteFill style={{ fontFamily: FONT, direction: "rtl" }}>
      <AbsoluteFill style={{ opacity: eo(seg(t, 0, 0.5)), background: `linear-gradient(180deg, rgba(4,32,16,.55) 0%, rgba(4,32,16,.25) 35%, rgba(4,32,16,.55) 70%, rgba(4,32,16,.85) 100%)` }} />
      <div style={{ position: "absolute", top: 300, left: 0, right: 0, display: "flex", justifyContent: "center", alignItems: "center", gap: 34, ...r(0.1) }}>
        <Lockup light scale={1.12} />
        <div style={{ width: 3, height: 190, background: `linear-gradient(180deg,transparent,${GOLD},transparent)` }} />
        <Img src={img("ia-bird-white.png")} style={{ height: 78 }} />
      </div>
      <div style={{ position: "absolute", top: 690, left: 0, right: 0 }}><Gloss text="احجز تذكرتك الآن" size={86} gold a={CL + 0.45} b={CL + 99} /></div>
      <div style={{ position: "absolute", top: 860, left: 0, right: 0, display: "flex", flexDirection: "column", alignItems: "center", gap: 34 }}>
        {NUMBERS.map((n, i) => {
          const p = i === 0 && t > 1.6 ? 1 + 0.03 * Math.max(0, Math.sin((t - 1.6) * Math.PI / B / 2)) : 1;
          const st = r(0.8 + i * 0.12, 50);
          return (
            <div key={n} style={{ display: "flex", alignItems: "center", gap: 26, ...st, transform: `${st.transform} scale(${p})`, filter: st.filter }}>
              <div style={{ display: "flex", gap: 12 }}><WA c={GL} s={58} /><PH c={GL} s={50} /></div>
              <div style={{ direction: "ltr", fontWeight: 800, fontSize: 76, letterSpacing: 1, wordSpacing: -10, color: "#fff", WebkitTextStroke: "2px rgba(4,32,16,.6)" }}>{n}</div>
            </div>
          );
        })}
      </div>
      <div style={{ position: "absolute", top: 1300, left: 0, right: 0, display: "flex", justifyContent: "center", alignItems: "center", gap: 12, color: "#fff", fontWeight: 700, fontSize: 44, ...r(1.3) }}>
        <PIN c={GOLD} s={46} /> بعقوبة – قرب كراج البحيرة
      </div>
      <div style={{ position: "absolute", top: 1390, left: 0, right: 0, display: "flex", justifyContent: "center", alignItems: "center", gap: 20, ...r(1.45) }}>
        <SOC c={GL} s={46} /><div style={{ direction: "ltr", color: "#fff", fontWeight: 800, fontSize: 42 }}>@SamaaDiyala</div>
      </div>
      <div style={{ position: "absolute", left: -100, right: -100, top: 1640, transform: `rotate(-4deg) translateX(${(1 - eo(seg(t, 0.2, 0.9))) * -1300}px)` }}>
        <div style={{ height: 10, background: GOLD }} /><div style={{ height: 16, marginTop: 6, background: G }} />
      </div>
    </AbsoluteFill>
  );
};

// captions per shot: [shot index, lines (text, size, gold)]
const CAPS: [number, [string, number, boolean][], number][] = [   // shot, lines, top y; shots where the board fills the frame carry no caption
  [0, [["الوكيل العام", 128, true], ["للخطوط الجوية العراقية", 66, false]], 1470],
  [1, [["في محافظة ديالى", 96, false]], 1440],
  [5, [["تذكرتك على متن", 70, false], ["الخطوط الجوية العراقية", 86, true]], 1150],
];

export const Board8: React.FC = () => {
  const { fps } = useVideoConfig();
  const F = (s: number) => Math.round(s * fps);
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      {SHOTS.map((sh, i) => (
        <Sequence key={i} from={F(starts[i])} durationInFrames={F(starts[i + 1]) - F(starts[i])}>
          <Shot s={sh} dur={sh.b * B} />
        </Sequence>
      ))}
      <Sequence from={F(CL)}><Shot s={{ i: "board2/p5994.jpg", iw: 1512, ih: 2016, from: [150, 0, 860], to: [230, 40, 780], b: CL_BEATS }} dur={CL_BEATS * B} blur={12} /></Sequence>
      <AbsoluteFill style={{ background: "radial-gradient(1300px 1700px at 50% 45%, transparent 55%, rgba(0,0,0,.55) 100%)" }} />
      <Bokeh />
      {CAPS.map(([s, lines, top], k) => {
        const a = starts[s], b = starts[s + 1];
        return (
          <div key={k} style={{ position: "absolute", left: 0, right: 0, top, display: "flex", flexDirection: "column", alignItems: "center", gap: 4 }}>
            {lines.map(([txt, size, gold], j) => <Gloss key={j} text={txt} size={size} gold={gold} a={a} b={b} d={j * 0.18} />)}
            <Streak at={a + 0.25} y={lines[0][1] * 0.6} />
          </div>
        );
      })}
      {starts.slice(1).map((s, i) => <Leak key={i} at={s} />)}
      <Mark />
      <Closing />
      <Grain o={0.06} />
      <Audio src={staticFile("music/the_mountain-travel-487023.mp3")} trimBefore={Math.round(M_START * fps)}
        volume={(f) => interpolate(f / fps, [0, 0.05, R8_TOTAL - 1.6, R8_TOTAL], [0, 0.9, 0.9, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })} />
    </AbsoluteFill>
  );
};


// Plain version (Ihsan, 23 Dec 2026): the same shots only (photos keep their pan/zoom), no music,
// no captions, no effects, no closing; just our logo with the Iraqi Airways bird at the top.
export const R8_PLAIN_TOTAL = +CL.toFixed(3);
export const Board8Plain: React.FC = () => {
  const { fps } = useVideoConfig();
  const F = (s: number) => Math.round(s * fps);
  return (
    <AbsoluteFill style={{ background: "#000" }}>
      {SHOTS.map((sh, i) => (
        <Sequence key={i} from={F(starts[i])} durationInFrames={F(starts[i + 1]) - F(starts[i])}>
          {sh.v ? <AbsoluteFill><OffthreadVideo src={staticFile(sh.v)} muted style={{ width: "100%", height: "100%", objectFit: "cover" }} /></AbsoluteFill>
                : <Shot s={sh} dur={sh.b * B} />}
        </Sequence>
      ))}
      <div style={{ position: "absolute", top: 140, left: 0, right: 0, display: "flex", justifyContent: "center", alignItems: "center", gap: 22,
        filter: "drop-shadow(0 3px 10px rgba(0,0,0,.75)) drop-shadow(0 0 2px rgba(0,0,0,.9))", direction: "rtl", fontFamily: FONT }}>
        <Img src={img("sym-white.svg")} style={{ height: 66 }} />
        <div style={{ color: "#fff", fontWeight: 800, fontSize: 46, lineHeight: 1, paddingBottom: 6 }}>سماء ديالى</div>
        <div style={{ width: 2, height: 54, background: GOLD }} />
        <Img src={img("ia-bird-white.png")} style={{ height: 50 }} />
      </div>
    </AbsoluteFill>
  );
};
