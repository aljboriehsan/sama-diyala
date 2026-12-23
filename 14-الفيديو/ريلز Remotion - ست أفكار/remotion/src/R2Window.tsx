// Reel 2 — through the plane window: shade opens, destinations pass outside, price written in the fog on the glass.
import React from "react";
import { AbsoluteFill, Img } from "remotion";
import { FONT } from "./fonts";
import { Closing, DG, Flash, G, GOLD, GOLD_GRAD, Grain, Lockup, M, Music, back, eio, eo, fmt, img, lerp, rise, rng, seg, useT } from "./common";

const B = 0.5573;
const T0 = 1.0, D = 6 * B; // destination i starts at T0 + i*D
const DEST = [
  { k: "ankara", n: "أنقرة", o: 538000, p: 525000, fy: 0.5 },
  { k: "amman", n: "عمّان", o: 596000, p: 580000, fy: 0.5 },
  { k: "moscow", n: "موسكو", o: 943000, p: 915000, fy: 0.0 },
  { k: "delhi", n: "دلهي", o: 0, p: 975000, fy: 0.5, tag: "محددة العودة" },
];
const SHADE_DOWN = T0 + 4 * D;
const CLOSE = SHADE_DOWN + 0.75;
export const R2_TOTAL = CLOSE + 5.6;

const WX = 220, WY = 400, WW = 640, WH = 930; // window opening
const PILL = `inset(0 round ${WW / 2}px)`;

const clouds = (() => {
  const r = rng(11);
  return Array.from({ length: 16 }, () => ({ y: r() * 1.1 - 0.05, s: 0.6 + r() * 1.3, sp: 0.45 + r() * 0.8, ph: r(), o: 0.35 + r() * 0.5 }));
})();

const Outside: React.FC<{ t: number; tilt: number }> = ({ t, tilt }) => {
  const i = Math.max(0, Math.min(3, Math.floor((t - T0) / D)));
  return (
    <div style={{ position: "absolute", inset: 0, overflow: "hidden", background: "linear-gradient(180deg,#8FB8D8,#E8D6B8)" }}>
      {DEST.map((d, j) => {
        const a = T0 + j * D;
        const show = j === i || (j === i + 1 && t > a - 0.5);
        if (!show) return null;
        const lt = t - a;
        const z = 1.18 - 0.1 * seg(lt, -0.4, D);
        return (
          <Img key={d.k} src={img(d.k + ".jpg")} style={{ position: "absolute", left: -260 + tilt * 3.2 - lt * 18, top: -330, width: 1160, height: 2060, objectFit: "cover", objectPosition: `50% ${d.fy * 100}%`,
            opacity: j === 0 ? 1 : eo(seg(t, a - 0.25, a + 0.05)), transform: `scale(${z})` }} />
        );
      })}
      {/* drifting clouds (parallax, faster than the city) */}
      {clouds.map((c, k) => {
        const x = ((c.ph - t * c.sp * 0.22) % 1 + 1) % 1;
        return <div key={k} style={{ position: "absolute", left: lerp(WW + 300, -700, x) + tilt * 6, top: c.y * WH - 120, width: 520 * c.s, height: 200 * c.s, borderRadius: "50%",
          background: "radial-gradient(closest-side,rgba(255,255,255,.95),rgba(255,255,255,.55) 55%,transparent)", filter: "blur(18px)", opacity: c.o * 0.55 }} />;
      })}
      {/* cloud wipe between destinations */}
      {DEST.map((_, j) => {
        if (j === 0) return null;
        const a = T0 + j * D, x = seg(t, a - 0.65, a + 0.55);
        if (x <= 0 || x >= 1) return null;
        return <div key={"w" + j} style={{ position: "absolute", left: lerp(WW + 100, -WW * 2.4, eio(x)), top: -200, width: WW * 2.2, height: WH + 400,
          background: "radial-gradient(closest-side,#fff 40%,rgba(255,255,255,.85) 65%,transparent)", filter: "blur(30px)" }} />;
      })}
      {/* sun glare */}
      <div style={{ position: "absolute", left: 380 + tilt * 4, top: 60, width: 420, height: 420, borderRadius: "50%", background: "radial-gradient(closest-side,rgba(255,240,200,.75),transparent)", mixBlendMode: "screen" }} />
    </div>
  );
};

const FogPrice: React.FC<{ t: number }> = ({ t }) => {
  const i = Math.max(0, Math.min(3, Math.floor((t - T0) / D)));
  const d = DEST[i], lt = t - (T0 + i * D);
  const fog = eo(seg(lt, 0.25, 0.85)) * (1 - seg(lt, D - 0.55, D - 0.2));
  const write = seg(lt, 0.55, 1.45);
  const count = d.o ? Math.round(lerp(d.o, d.p, eio(seg(lt, 1.2, 2.0))) / 1000) * 1000 : d.p;
  return (
    <div style={{ position: "absolute", left: 0, right: 0, top: 500, height: 360, opacity: fog }}>
      <div style={{ position: "absolute", left: 30, right: 30, top: 0, bottom: 0, borderRadius: "50%", background: "radial-gradient(closest-side,rgba(240,246,244,.78),rgba(235,242,240,.55) 60%,transparent)", filter: "blur(14px)" }} />
      <div style={{ position: "absolute", left: 0, right: 0, top: 70, textAlign: "center", direction: "ltr",
        WebkitMaskImage: `linear-gradient(90deg,#000 ${write * 100 - 8}%,transparent ${write * 100 + 4}%)` }}>
        {d.o ? <div style={{ fontWeight: 700, fontSize: 44, color: "rgba(14,77,44,.55)", position: "relative", display: "inline-block" }}>{fmt(d.o)}
          <span style={{ position: "absolute", left: -6, right: -6, top: "54%", height: 4, background: "#D32F2F", transform: `rotate(-8deg) scaleX(${eo(seg(lt, 1.1, 1.4))})`, transformOrigin: "left" }} /></div>
          : <div style={{ display: "inline-block", fontWeight: 800, fontSize: 32, color: "#fff", background: M, borderRadius: 30, padding: "4px 22px 8px" }}>{d.tag}</div>}
        <div style={{ fontWeight: 800, fontSize: 126, lineHeight: 1.05, color: G, textShadow: "0 0 18px rgba(255,255,255,.9)", filter: "blur(.4px)" }}>
          {fmt(count)}<span style={{ fontSize: 44, marginLeft: 10 }}>د.ع</span>
        </div>
      </div>
      {/* condensation droplets */}
      {Array.from({ length: 26 }).map((_, k) => { const r = rng(300 + k + i * 40); return (
        <div key={k} style={{ position: "absolute", left: 90 + r() * 460, top: 30 + r() * 300, width: 6 + r() * 10, height: 6 + r() * 12, borderRadius: "50%", background: "radial-gradient(circle at 35% 30%,#fff,rgba(255,255,255,.2))", opacity: 0.7 }} />); })}
    </div>
  );
};

export const Window: React.FC = () => {
  const t = useT();
  const tilt = Math.sin(t * 0.9) * 6 + Math.sin(t * 2.3) * 1.5; // gentle cabin sway (deg)
  const shadeUp = eo(seg(t, T0 - 0.05, T0 + 0.6)) * (1 - eio(seg(t, SHADE_DOWN, SHADE_DOWN + 0.6)));
  const i = Math.max(0, Math.min(3, Math.floor((t - T0) / D)));
  const d = DEST[i], lt = t - (T0 + i * D);
  const endFade = 1 - seg(t, CLOSE, CLOSE + 0.35);
  const bump = t > T0 && t < T0 + 0.4 ? Math.sin((t - T0) * 40) * (1 - (t - T0) / 0.4) * 6 : 0;
  return (
    <AbsoluteFill style={{ fontFamily: FONT, direction: "rtl", overflow: "hidden", background: "linear-gradient(180deg,#F6F5EF 0%,#E9ECE4 55%,#D9DFD5 100%)" }}>
      {/* cabin wall panel lines */}
      <svg width={1080} height={1920} style={{ position: "absolute", inset: 0, opacity: 0.6 }}>
        <path d="M60 0 C 40 600, 40 1300, 60 1920" stroke="#C9CFC4" strokeWidth={3} fill="none" />
        <path d="M1020 0 C 1040 600, 1040 1300, 1020 1920" stroke="#C9CFC4" strokeWidth={3} fill="none" />
        <rect x={0} y={1830} width={1080} height={6} fill={GOLD} opacity={0.5} />
      </svg>
      <div style={{ position: "absolute", inset: 0, opacity: endFade, transform: `translateY(${bump}px)` }}>
        <div style={{ position: "absolute", top: 70, left: 0, right: 0, display: "flex", justifyContent: "center" }}><Lockup scale={0.9} /></div>
        {/* window assembly with 3D sway */}
        <div style={{ position: "absolute", left: 0, top: 0, width: 1080, height: 1920, perspective: 1800 }}>
          <div style={{ position: "absolute", left: WX - 90, top: WY - 100, width: WW + 180, height: WH + 200, transform: `rotateY(${tilt}deg) rotateX(${-tilt * 0.25}deg)`, transformStyle: "preserve-3d" }}>
            {/* bezel */}
            <div style={{ position: "absolute", inset: 0, borderRadius: (WW + 180) / 2, background: "linear-gradient(160deg,#FFFFFF,#E4E7E0 45%,#C9CEC4)", boxShadow: "0 40px 80px rgba(0,0,0,.18), inset 0 6px 10px rgba(255,255,255,.9), inset 0 -10px 24px rgba(0,0,0,.12)" }} />
            <div style={{ position: "absolute", inset: 40, borderRadius: (WW + 100) / 2, background: "linear-gradient(200deg,#D8DCD3,#F4F5F0)", boxShadow: "inset 0 14px 30px rgba(0,0,0,.25)" }} />
            {/* opening */}
            <div style={{ position: "absolute", left: 90, top: 100, width: WW, height: WH, clipPath: PILL, overflow: "hidden" }}>
              <Outside t={t} tilt={tilt} />
              {/* glass reflections */}
              <div style={{ position: "absolute", inset: 0, background: `linear-gradient(${120 + tilt * 3}deg,transparent 30%,rgba(255,255,255,.28) 40%,transparent 52%,transparent 70%,rgba(255,255,255,.12) 78%,transparent 86%)` }} />
              <FogPrice t={t} />
              {/* shade */}
              <div style={{ position: "absolute", left: 0, right: 0, top: -WH * shadeUp, height: WH, background: `linear-gradient(180deg,#F7F8F4,#E6EAE2 70%,#D6DCD1)`, boxShadow: "0 8px 20px rgba(0,0,0,.25)" }}>
                <div style={{ position: "absolute", left: 0, right: 0, top: 300, display: "flex", flexDirection: "column", alignItems: "center", gap: 18 }}>
                  <Img src={img("sym-green.svg")} style={{ height: 230 }} />
                  <div style={{ fontWeight: 800, fontSize: 64, color: G }}>رحلتك تبدأ هنا</div>
                </div>
                <div style={{ position: "absolute", left: WW / 2 - 70, bottom: 26, width: 140, height: 26, borderRadius: 14, background: "linear-gradient(180deg,#C9CEC4,#AEB5A9)" }} />
              </div>
            </div>
            <div style={{ position: "absolute", left: 90, top: 100, width: WW, height: WH, borderRadius: WW / 2, boxShadow: "inset 0 0 0 6px rgba(255,255,255,.6), inset 0 18px 40px rgba(0,0,0,.35)" }} />
          </div>
        </div>
        {/* captions under the window */}
        <div style={{ position: "absolute", top: 1468, left: 0, right: 0, textAlign: "center" }}>
          {t < T0 + 0.2 ? (
            <div style={{ fontWeight: 800, fontSize: 70, color: G, lineHeight: 1.2 }}>افتح النافذة<div style={{ fontSize: 40, color: DG, fontWeight: 700 }}>على أسعار العراقية الجديدة</div></div>
          ) : (
            <div key={d.k}>
              <div style={{ fontWeight: 700, fontSize: 40, color: DG, ...rise(lt, 0.05, 0.4, 20) }}>من بغداد إلى</div>
              <div style={{ fontWeight: 800, fontSize: 128, color: G, lineHeight: 1.1, opacity: eo(seg(lt, 0.1, 0.45)), transform: `scale(${lerp(0.7, 1, back(seg(lt, 0.1, 0.55)))})` }}>{d.n}</div>
              <div style={{ marginTop: 6, ...rise(lt, 0.35, 0.4, 20) }}>
                <span style={{ display: "inline-block", padding: "8px 28px 12px", borderRadius: 40, background: GOLD_GRAD, color: G, fontWeight: 800, fontSize: 34 }}>ذهاب وإياب · الخطوط الجوية العراقية</span>
              </div>
            </div>
          )}
        </div>
      </div>
      <Flash at={T0} d={0.35} o={0.35} />
      <Closing t0={CLOSE} cta="احجز مقعدك بجانب النافذة" sub="أسعار جديدة على رحلات الخطوط الجوية العراقية" light />
      <Grain o={0.045} />
      <Music k="r2" total={R2_TOTAL} />
    </AbsoluteFill>
  );
};
