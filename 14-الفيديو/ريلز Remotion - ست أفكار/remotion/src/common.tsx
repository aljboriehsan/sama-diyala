import React, { useLayoutEffect, useRef, useState } from "react";
import { AbsoluteFill, Audio, Img, continueRender, delayRender, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { FONT, fontsLoaded } from "./fonts";
import BEATS from "./beats.json";

export const G = "#0E4D2C", M = "#2F7A41", GOLD = "#C9A44C", DG = "#A8862F", LG = "#E9F2EA", GL = "#F2DC98";
export const GOLD_GRAD = `linear-gradient(180deg,#FBEBB8 0%,${GL} 22%,${GOLD} 58%,#9C7A2C 100%)`;
export const W = 1080, H = 1920, FPS = 30;
export const clamp = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const seg = (t: number, a: number, b: number) => clamp((t - a) / (b - a));
export const eo = (x: number) => 1 - Math.pow(1 - clamp(x), 3);
export const eo5 = (x: number) => 1 - Math.pow(1 - clamp(x), 5);
export const eio = (x: number) => { x = clamp(x); return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
export const back = (x: number, s = 1.70158) => { x = clamp(x); const c3 = s + 1; return 1 + c3 * Math.pow(x - 1, 3) + s * Math.pow(x - 1, 2); };
export const lerp = (a: number, b: number, x: number) => a + (b - a) * x;
export const rng = (seed: number) => {
  let s = Math.floor(Math.abs(Math.sin(seed * 12.9898 + 78.233) * 43758.5453) * 1e6) % 2147483647; if (s <= 0) s += 2147483646;
  const next = () => { s = (s * 16807) % 2147483647; return (s - 1) / 2147483646; };
  next(); next(); next();
  return next;
};
export const useT = () => { const f = useCurrentFrame(); const { fps } = useVideoConfig(); return f / fps; };
export const fmt = (n: number) => Math.round(n).toLocaleString("en-US");
export const img = (n: string) => staticFile("img/" + n);
// appearance helper: rise + fade + unblur
export const rise = (t: number, a: number, d = 0.5, dy = 40) => {
  const p = eo(seg(t, a, a + d));
  return { opacity: p, transform: `translateY(${(1 - p) * dy}px)`, filter: p < 1 ? `blur(${(1 - p) * 10}px)` : undefined } as React.CSSProperties;
};
export type BeatKey = keyof typeof BEATS;
export const beats = (k: BeatKey) => BEATS[k];

export const Music: React.FC<{ k: BeatKey; total: number }> = ({ k, total }) => {
  const b = BEATS[k];
  const { fps } = useVideoConfig();
  return (
    <Audio
      src={staticFile("music/" + b.file)}
      trimBefore={Math.round(b.start * fps)}
      volume={(f) => interpolate(f / fps, [0, 0.15, total - 1.6, total], [0, 0.9, 0.9, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" })}
    />
  );
};

const WA_P = "M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6c-2 0-4-.5-5.7-1.6l-.4-.2-3.9 1 1-3.8-.3-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1-.3-.1-.5-.2-.7.2l-1 1.2c-.2.2-.4.2-.7.1a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5 1-1.7.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.2 1.1-1.2 2.8s1.2 3.2 1.4 3.5c.2.2 2.4 3.6 5.8 5 2.1.9 3 1 4 .8.7-.1 1.9-.8 2.2-1.6.3-.8.3-1.4.2-1.6-.1-.1-.3-.2-.6-.3z";
const PH_P = "M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z";
export const WA: React.FC<{ c: string; s: number }> = ({ c, s }) => <svg width={s} height={s} viewBox="0 0 32 32"><path d={WA_P} fill={c} /></svg>;
export const PH: React.FC<{ c: string; s: number }> = ({ c, s }) => <svg width={s} height={s} viewBox="0 0 24 24"><path d={PH_P} fill={c} /></svg>;
export const PIN: React.FC<{ c: string; s: number }> = ({ c, s }) => <svg width={s} height={s} viewBox="0 0 24 24"><path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.6A2.6 2.6 0 1 1 12 6.4a2.6 2.6 0 0 1 0 5.2z" fill={c} /></svg>;
export const SOC: React.FC<{ c: string; s: number }> = ({ c, s }) => (
  <div style={{ display: "flex", gap: s * 0.45, direction: "ltr" }}>
    <svg width={s} height={s} viewBox="0 0 24 24"><path fill={c} d="M14 8h3V4h-3c-2.8 0-4.2 1.8-4.2 4.3V10H7v4h2.8v8H14v-8h2.8l.7-4H14V8.6c0-.4.3-.6.6-.6z" /></svg>
    <svg width={s} height={s} viewBox="0 0 24 24"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke={c} strokeWidth="2" /><circle cx="12" cy="12" r="4.2" fill="none" stroke={c} strokeWidth="2" /><circle cx="17.3" cy="6.7" r="1.3" fill={c} /></svg>
    <svg width={s} height={s} viewBox="0 0 24 24"><path fill={c} d="M15.6 2.5c.3 2.3 1.9 4 4.4 4.2v3.3c-1.6 0-3.1-.5-4.4-1.4v6.6a6.2 6.2 0 1 1-6.2-6.2c.3 0 .6 0 .9.1v3.4a2.9 2.9 0 1 0 2 2.7V2.5z" /></svg>
  </div>
);
export const NUMBERS = ["0774 1777 500", "077 0006 9900", "077 0756 4440"];

// Logo lockup: symbol + "سماء ديالى", agent line on two lines; line 1 fitted exactly to the lockup width.
export const Lockup: React.FC<{ light?: boolean; sym?: string; scale?: number; style?: React.CSSProperties }> = ({ light, sym, scale = 1, style }) => {
  const col = light ? "#fff" : G;
  const lock = useRef<HTMLDivElement>(null), l1 = useRef<HTMLSpanElement>(null), l2 = useRef<HTMLSpanElement>(null);
  const [fit, setFit] = useState<{ fs: number; ws: number } | null>(null);
  const [handle] = useState(() => delayRender("lockup-fit"));
  useLayoutEffect(() => {
    let live = true;
    fontsLoaded.then(() => document.fonts.ready).then(() => {
      if (!live || !lock.current || !l1.current) return;
      const Wd = lock.current.offsetWidth; let fs = 40 * scale; const a = l1.current;
      a.style.fontSize = fs + "px"; a.style.wordSpacing = "0px";
      while (a.offsetWidth > Wd && fs > 8) { fs -= 0.25; a.style.fontSize = fs + "px"; }
      let ws = 0;
      for (let i = 0; i < 60; i++) { const d = Wd - a.offsetWidth; if (Math.abs(d) < 0.4) break; ws += (d / 4) * 0.9; a.style.wordSpacing = ws + "px"; }
      setFit({ fs, ws }); continueRender(handle);
    });
    return () => { live = false; };
  }, [handle, scale]);
  return (
    <div style={{ display: "flex", flexDirection: "column", alignItems: "center", direction: "rtl", fontFamily: FONT, color: col, ...style }}>
      <div ref={lock} style={{ display: "flex", alignItems: "center", gap: 16 * scale }}>
        <Img src={img(sym ?? (light ? "sym-white.svg" : "sym-green.svg"))} style={{ height: 92 * scale, display: "block" }} />
        <div style={{ fontWeight: 800, fontSize: 70 * scale, lineHeight: 1, whiteSpace: "nowrap", paddingBottom: 8 * scale }}>سماء ديالى</div>
      </div>
      <div style={{ marginTop: 12 * scale, fontWeight: 700, lineHeight: 1.25, textAlign: "center", whiteSpace: "nowrap" }}>
        <span ref={l1} style={{ display: "inline-block", fontSize: fit?.fs, wordSpacing: fit?.ws }}>الوكيل العام للخطوط الجوية العراقية</span>
        <br />
        <span ref={l2} style={{ display: "inline-block", fontSize: fit?.fs }}>في محافظة ديالى</span>
      </div>
    </div>
  );
};

// film grain + vignette, cheap
export const Grain: React.FC<{ o?: number }> = ({ o = 0.07 }) => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ pointerEvents: "none", mixBlendMode: "overlay", opacity: o }}>
      <svg width={W} height={H}><filter id="gr"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed={f % 12} /></filter><rect width={W} height={H} filter="url(#gr)" /></svg>
    </AbsoluteFill>
  );
};

// Closing: lockup, CTA, the three approved numbers (same size, WhatsApp + call), address, socials.
export const Closing: React.FC<{ t0: number; cta: string; sub?: string; light?: boolean; children?: React.ReactNode }> = ({ t0, cta, sub, light, children }) => {
  const t = useT() - t0;
  if (t < -0.01) return null;
  const tc = light ? G : "#fff";
  const bgIn = eo(seg(t, 0, 0.55));
  return (
    <AbsoluteFill style={{ fontFamily: FONT, direction: "rtl" }}>
      <AbsoluteFill style={{
        opacity: bgIn,
        background: light
          ? `radial-gradient(900px 700px at 50% 30%, #fff 0%, #F4F8F4 55%, ${LG} 100%)`
          : `radial-gradient(1100px 900px at 50% 28%, #1C6B40 0%, ${G} 50%, #062616 100%)`,
      }} />
      {/* diagonal brand stripes */}
      <div style={{ position: "absolute", left: -100, right: -100, top: 1700, height: 40, transform: `rotate(-4deg) translateX(${(1 - eo(seg(t, 0.1, 0.8))) * -1300}px)` }}>
        <div style={{ height: 11, background: GOLD }} /><div style={{ height: 18, marginTop: 7, background: light ? M : "#fff", opacity: light ? 1 : 0.9 }} />
      </div>
      {children}
      <div style={{ position: "absolute", top: 330, left: 0, right: 0, display: "flex", justifyContent: "center", ...rise(t, 0.15, 0.6, 50) }}>
        <Lockup light={!light} scale={1.22} />
      </div>
      <div style={{ position: "absolute", top: 720, left: 80, right: 80, height: 3, background: `linear-gradient(90deg,transparent,${GOLD},transparent)`, transform: `scaleX(${eo(seg(t, 0.45, 1.1))})` }} />
      <div style={{ position: "absolute", top: 770, left: 0, right: 0, textAlign: "center", color: tc, fontWeight: 800, fontSize: 70, lineHeight: 1.15, ...rise(t, 0.55, 0.5) }}>{cta}</div>
      {sub && <div style={{ position: "absolute", top: 870, left: 0, right: 0, textAlign: "center", color: light ? DG : GL, fontWeight: 700, fontSize: 38, ...rise(t, 0.7, 0.5) }}>{sub}</div>}
      <div style={{ position: "absolute", top: 970, left: 0, right: 0, display: "flex", flexDirection: "column", alignItems: "center", gap: 26 }}>
        {NUMBERS.map((n, i) => {
          const pulse = i === 0 ? 1 + 0.025 * Math.max(0, Math.sin((t - 1.6) * 5.2)) * (t > 1.6 ? 1 : 0) : 1;
          return (
            <div key={n} style={{
              width: 780, height: 112, borderRadius: 60, display: "flex", alignItems: "center", justifyContent: "space-between", padding: "0 18px 0 40px",
              background: light ? `linear-gradient(180deg,#1F7246,${G})` : GOLD_GRAD,
              boxShadow: light ? "0 10px 30px rgba(14,77,44,.25), inset 0 2px 0 rgba(255,255,255,.25)" : "0 12px 34px rgba(0,0,0,.35), inset 0 2px 0 rgba(255,255,255,.6)",
              ...rise(t, 0.85 + i * 0.12, 0.5, 60), transform: `${rise(t, 0.85 + i * 0.12, 0.5, 60).transform} scale(${pulse})`,
            }}>
              <div style={{ display: "flex", gap: 14 }}>
                {[0, 1].map((k) => (
                  <div key={k} style={{ width: 76, height: 76, borderRadius: 40, background: light ? GOLD : G, display: "flex", alignItems: "center", justifyContent: "center" }}>
                    {k === 0 ? <WA c={light ? G : GL} s={44} /> : <PH c={light ? G : GL} s={38} />}
                  </div>
                ))}
              </div>
              <div style={{ direction: "ltr", fontWeight: 800, fontSize: 58, letterSpacing: 1, wordSpacing: -4, color: light ? "#fff" : G }}>{n}</div>
            </div>
          );
        })}
      </div>
      <div style={{ position: "absolute", top: 1420, left: 0, right: 0, display: "flex", justifyContent: "center", alignItems: "center", gap: 12, color: tc, fontWeight: 700, fontSize: 38, ...rise(t, 1.3, 0.5) }}>
        <PIN c={GOLD} s={40} /> بعقوبة – قرب كراج البحيرة
      </div>
      <div style={{ position: "absolute", top: 1500, left: 0, right: 0, display: "flex", justifyContent: "center", alignItems: "center", gap: 20, ...rise(t, 1.45, 0.5) }}>
        <SOC c={light ? G : GL} s={40} />
        <div style={{ direction: "ltr", color: tc, fontWeight: 700, fontSize: 36 }}>@SamaaDiyala</div>
      </div>
    </AbsoluteFill>
  );
};

export const Flash: React.FC<{ at: number; d?: number; o?: number; c?: string }> = ({ at, d = 0.35, o = 0.8, c = "#fff" }) => {
  const t = useT();
  const x = t - at;
  if (x < 0 || x > d) return null;
  return <AbsoluteFill style={{ background: c, opacity: o * (1 - x / d), mixBlendMode: "screen" }} />;
};
