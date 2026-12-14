import React from "react";
import { AbsoluteFill, Img, staticFile, useCurrentFrame } from "remotion";
import { FONT } from "./fonts";
import { FPS, T, easeOut, seg } from "./geo";

const GOLD = "#C9A44C";
const GREEN = "#0E4D2C";
const WA = "M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6c-2 0-4-.5-5.7-1.6l-.4-.2-3.9 1 1-3.8-.3-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1-.3-.1-.5-.2-.7.2l-1 1.2c-.2.2-.4.2-.7.1a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5 1-1.7.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.2 1.1-1.2 2.8s1.2 3.2 1.4 3.5c.2.2 2.4 3.6 5.8 5 2.1.9 3 1 4 .8.7-.1 1.900-.8 2.200-1.600.3-.8.3-1.400.2-1.600-.1-.1-.3-.2-.6-.3z";
const PH = "M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z";
const FB = "M13.5 21v-7.6h2.6l.4-3h-3V8.5c0-.9.3-1.5 1.5-1.5h1.6V4.3c-.3 0-1.2-.1-2.3-.1-2.3 0-3.9 1.4-3.9 4v2.2H7.8v3h2.6V21z";
const IG = "M12 7.3A4.7 4.7 0 1 0 16.7 12 4.7 4.7 0 0 0 12 7.3zm0 7.7a3 3 0 1 1 3-3 3 3 0 0 1-3 3zm4.9-8.9a1.1 1.1 0 1 0 1.1 1.1 1.1 1.1 0 0 0-1.1-1.1zM12 4.6c2.4 0 2.7 0 3.6.1 2.4.1 3.5 1.2 3.6 3.6.1.9.1 1.2.1 3.6s0 2.7-.1 3.6c-.1 2.4-1.2 3.5-3.6 3.6-.9.1-1.2.1-3.6.1s-2.7 0-3.6-.1c-2.4-.1-3.5-1.2-3.6-3.6-.1-.9-.1-1.2-.1-3.6s0-2.7.1-3.6C4.9 5.9 6 4.8 8.4 4.7c.9-.1 1.2-.1 3.6-.1zM12 3c-2.4 0-2.8 0-3.7.1C5 3.2 3.2 5 3.1 8.3 3 9.2 3 9.6 3 12s0 2.8.1 3.7c.1 3.3 1.9 5.1 5.2 5.2.9.1 1.3.1 3.7.1s2.8 0 3.7-.1c3.3-.1 5.1-1.9 5.2-5.2.1-.9.1-1.3.1-3.7s0-2.8-.1-3.7c-.1-3.3-1.9-5.1-5.2-5.2C14.8 3 14.4 3 12 3z";
const TT = "M16.6 3h-3.1v12.1a2.7 2.7 0 1 1-2.7-2.7c.3 0 .5 0 .8.1V9.3a5.9 5.9 0 1 0 5 5.8V9a7.4 7.4 0 0 0 4.4 1.4V7.3A4.4 4.4 0 0 1 16.6 3z";

const NUMS = ["0774 1777 500", "077 0006 9900", "077 0756 4440"];

// ظهور بالصعود والتلاشي
const rise = (t: number, at: number, d = 0.55, dy = 34): React.CSSProperties => {
  const p = easeOut((t - at) / d);
  return { opacity: p, transform: `translateY(${(1 - p) * dy}px)` };
};

const base: React.CSSProperties = { fontFamily: FONT, direction: "rtl", color: "#fff", textAlign: "center", position: "absolute", left: 0, right: 0 };

export const Texts: React.FC = () => {
  const t = useCurrentFrame() / FPS;
  const topOp = (1 - seg(t, T.endStart - 0.2, T.endStart + 0.4));
  const titleOp = 1 - seg(t, T.endStart - 0.3, T.endStart + 0.3);
  // الختام: يبدأ على "سماء ديالى" (18.46 ث)
  const E = 18.4;
  const C = 25.7; // "تواصل معنا"
  const pulse = (k: number) => (t > C + 2.6 ? 1 + 0.02 * Math.max(0, Math.sin((t - C - 2.6 - k * 0.2) * Math.PI * 1.2)) : 1);
  return (
    <AbsoluteFill>
      {/* الرمز الصغير من أول إطار */}
      <div style={{ ...base, top: 150, display: "flex", justifyContent: "center", alignItems: "center", gap: 14, opacity: topOp }}>
        <Img src={staticFile("sd-white.svg")} style={{ height: 70, filter: "drop-shadow(0 4px 14px rgba(0,0,0,.45))" }} />
        <b style={{ fontWeight: 800, fontSize: 52, transform: "translateY(5px)", textShadow: "0 4px 14px rgba(0,0,0,.45)" }}>سماء ديالى</b>
      </div>

      {/* عنوان المشهد الثالث */}
      <div style={{ ...base, top: 330, opacity: titleOp }}>
        <div style={{ ...rise(t, 12.25), fontWeight: 700, fontSize: 58, textShadow: "0 4px 18px rgba(0,0,0,.6)" }}>من بغداد</div>
        <div style={{ ...rise(t, 12.55), fontWeight: 800, fontSize: 112, lineHeight: 1.15, color: GOLD, textShadow: "0 6px 24px rgba(0,0,0,.6)" }}>إلى العالم</div>
      </div>

      {/* الختام */}
      <div style={{ ...base, top: 360 }}>
        <div style={{ ...rise(t, E), display: "flex", justifyContent: "center", alignItems: "center", gap: 30 }}>
          <div style={{ display: "flex", alignItems: "center", gap: 18 }}>
            <Img src={staticFile("sd-white.svg")} style={{ height: 118 }} />
            <b style={{ fontWeight: 800, fontSize: 92, transform: "translateY(6px)" }}>سماء ديالى</b>
          </div>
          <div style={{ width: 3, height: 92, background: `linear-gradient(180deg, transparent, ${GOLD}, transparent)` }} />
          <Img src={staticFile("ia-bird-white.png")} style={{ height: 50, opacity: 0.95 }} />
        </div>
        {/* سطر الوكيل المعتمد: الأول بعرض حبر الرمز والاسم بالضبط (583 بكسل، مقاس) */}
        <div style={{ ...rise(t, 19.7), marginTop: 26, fontWeight: 500, fontSize: 41.3, lineHeight: 1.25 }}>
          {/* تحت الرمز والاسم لا تحت الصف كله: إزاحة بنصف عرض الفاصل وطائر العراقية (30+3+30+130.5)/2 */}
          <div style={{ transform: "translateX(96.75px)" }}>
            <div style={{ transform: "translateX(4.5px)" }}>الوكيل العام للخطوط الجوية العراقية</div>
            <div style={{ marginTop: 2, transform: "translateX(3.5px)" }}>في محافظة ديالى</div>
          </div>
        </div>
        <div style={{ ...rise(t, 22.7, 0.7), marginTop: 34, fontWeight: 800, fontSize: 76, color: GOLD }}>العالم أقرب إليك</div>

        <div style={{ ...rise(t, C), marginTop: 70, fontWeight: 700, fontSize: 50 }}>تواصل معنا</div>
        <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: 22, marginTop: 26 }}>
          {NUMS.map((n, i) => (
            <div key={n} style={{ ...rise(t, C + 0.35 + i * 0.22, 0.4, 40), width: 800 }}>
              <div
                style={{
                  display: "flex", alignItems: "center", justifyContent: "center", gap: 26, direction: "ltr", padding: "16px 30px", borderRadius: 999,
                  background: "linear-gradient(180deg,#F2DC98,#C9A44C 60%,#B28F3C)", color: GREEN,
                  boxShadow: "0 10px 26px rgba(0,0,0,.35), inset 0 2px 0 rgba(255,255,255,.6)", transform: `scale(${pulse(i)})`,
                }}
              >
                <svg viewBox="0 0 32 32" width={52} height={52}><path d={WA} fill={GREEN} /></svg>
                <svg viewBox="0 0 24 24" width={44} height={44}><path d={PH} fill={GREEN} /></svg>
                <b style={{ fontWeight: 800, fontSize: 64, letterSpacing: 1, wordSpacing: -8 }}>{n}</b>
              </div>
            </div>
          ))}
        </div>
        <div style={{ ...rise(t, 30.2), marginTop: 40, display: "flex", justifyContent: "center", alignItems: "center", gap: 18 }}>
          {[FB, IG, TT].map((d, i) => (
            <div key={i} style={{ width: 64, height: 64, borderRadius: 99, border: `2.5px solid ${GOLD}`, display: "grid", placeItems: "center" }}>
              <svg viewBox="0 0 24 24" width={36} height={36}><path d={d} fill={GOLD} /></svg>
            </div>
          ))}
          <b style={{ direction: "ltr", fontWeight: 700, fontSize: 46, marginInlineStart: 10 }}>@SamaaDiyala</b>
        </div>
      </div>
    </AbsoluteFill>
  );
};
