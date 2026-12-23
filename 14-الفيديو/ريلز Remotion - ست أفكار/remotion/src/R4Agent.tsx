// Reel 4 — the general agent: gold particles form our symbol, then the Iraqi Airways bird; light rays, flares, kinetic type.
import React from "react";
import { AbsoluteFill, Img } from "remotion";
import { FONT } from "./fonts";
import { Closing, Flash, G, GL, GOLD, GOLD_GRAD, Grain, Lockup, Music, back, eio, eo, img, lerp, rise, rng, seg, useT } from "./common";
import PTS from "./particles.json";

const B = 0.4876;
const FORM1 = 4.0;            // drop: symbol formed
const BURST = FORM1 + 8 * B;  // particles explode
const FORM2 = BURST + 4 * B;  // bird formed
const KIN = FORM2 + 8 * B;    // kinetic statements
const CLOSE = KIN + 12 * B;
export const R4_TOTAL = CLOSE + 5.8;
const N = 1100;
const CX = 540, CY = 860;

const P = (() => {
  const r = rng(42);
  return Array.from({ length: N }, (_, i) => ({
    a: r() * Math.PI * 2, rad: 120 + r() * 620, sp: 0.25 + r() * 0.6, z: r(),
    s: PTS.sym[i % PTS.sym.length], b: PTS.bird[i % PTS.bird.length],
    ex: (r() - 0.5) * 2, ey: (r() - 0.5) * 2, size: 1.6 + r() * 3.4, tw: r() * 6.28, delay: r() * 0.6,
  }));
})();

const Particles: React.FC<{ t: number }> = ({ t }) => (
  <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
    <defs>
      <radialGradient id="pg"><stop offset="0" stopColor="#FFF6D6" /><stop offset=".45" stopColor={GL} /><stop offset="1" stopColor={GOLD} stopOpacity="0" /></radialGradient>
    </defs>
    {P.map((p, i) => {
      // swirl position
      const ang = p.a + t * p.sp * 1.4;
      const sr = p.rad * (1 - 0.35 * seg(t, 1.5, FORM1));
      const sx = CX + Math.cos(ang) * sr, sy = CY + Math.sin(ang) * sr * 0.62 + (p.z - 0.5) * 200;
      const symX = CX + p.s[0] * 600, symY = CY + p.s[1] * 600;
      const birdX = CX + p.b[0] * 860, birdY = CY - 20 + p.b[1] * 860;
      const f1 = eio(seg(t, FORM1 - 1.6 + p.delay * 0.8, FORM1 - 0.05));
      const bu = seg(t, BURST, BURST + 0.9);
      const f2 = eio(seg(t, BURST + 0.5 + p.delay * 0.6, FORM2 - 0.05));
      const out = seg(t, KIN - 0.3, KIN + 1.2);
      let x = lerp(sx, symX, f1), y = lerp(sy, symY, f1);
      if (t >= BURST) {
        const e = 1 - Math.exp(-bu * 3.5);
        const bx = symX + p.ex * 520 * e, by = symY + p.ey * 700 * e;
        x = lerp(bx, birdX, f2); y = lerp(by, birdY, f2);
      }
      if (t >= KIN - 0.3) {
        const e = eio(out);
        x = lerp(x, CX + Math.cos(p.a) * (700 + p.rad), e); y = lerp(y, CY + Math.sin(p.a) * (1100 + p.rad), e);
      }
      const settle = (t > FORM1 && t < BURST) || (t > FORM2 && t < KIN);
      const jitter = settle ? Math.sin(t * 3 + p.tw) * 1.5 : 0;
      const tw = 0.55 + 0.45 * Math.sin(t * 5 + p.tw);
      const sz = p.size * (settle ? 0.9 : 1.2) * (1 + 0.6 * (1 - Math.abs(1 - 2 * seg(t, BURST, BURST + 0.6))) * (t > BURST && t < BURST + 0.6 ? 1 : 0));
      return <circle key={i} cx={x + jitter} cy={y} r={sz * 2.2} fill="url(#pg)" opacity={tw * (1 - seg(t, KIN + 0.6, KIN + 1.4) * 0.85)} />;
    })}
  </svg>
);

const Rays: React.FC<{ t: number; o: number }> = ({ t, o }) => (
  <AbsoluteFill style={{ opacity: o, mixBlendMode: "screen" }}>
    <div style={{ position: "absolute", left: CX - 1100, top: CY - 1100, width: 2200, height: 2200, borderRadius: "50%",
      background: `repeating-conic-gradient(from ${t * 9}deg, rgba(242,220,152,.16) 0deg 4deg, transparent 4deg 13deg)`,
      WebkitMaskImage: "radial-gradient(closest-side,#000 10%,transparent 75%)" }} />
    <div style={{ position: "absolute", left: CX - 500, top: CY - 500, width: 1000, height: 1000, borderRadius: "50%", background: "radial-gradient(closest-side,rgba(242,220,152,.35),transparent)" }} />
  </AbsoluteFill>
);

const Flare: React.FC<{ t: number; at: number }> = ({ t, at }) => {
  const x = seg(t, at - 0.1, at + 1.0);
  if (x <= 0 || x >= 1) return null;
  const px = lerp(-200, 1280, eio(x));
  const o = Math.sin(x * Math.PI);
  return (
    <AbsoluteFill style={{ mixBlendMode: "screen", opacity: o }}>
      <div style={{ position: "absolute", left: px - 900, top: CY - 6, width: 1800, height: 12, background: "linear-gradient(90deg,transparent,rgba(255,240,200,.95),transparent)", filter: "blur(2px)" }} />
      <div style={{ position: "absolute", left: px - 90, top: CY - 90, width: 180, height: 180, borderRadius: "50%", background: "radial-gradient(closest-side,#fff,rgba(242,220,152,.6) 40%,transparent)" }} />
      {[0.35, 0.6, 1.25].map((k, i) => {
        const fx = CX + (CX - px) * k, fy = CY + (i - 1) * 40;
        return <div key={i} style={{ position: "absolute", left: fx - 40 - i * 20, top: fy - 40 - i * 20, width: 80 + i * 40, height: 80 + i * 40, borderRadius: "50%", border: "2px solid rgba(242,220,152,.5)", background: "rgba(201,164,76,.12)" }} />;
      })}
    </AbsoluteFill>
  );
};

const Kinetic: React.FC<{ t: number; at: number; text: string; sub: string; i: number }> = ({ t, at, text, sub, i }) => {
  const lt = t - at, d = 4 * B;
  if (lt < 0 || lt > d) return null;
  const inn = eo(seg(lt, 0, 0.35)), outp = seg(lt, d - 0.25, d);
  const dir = i % 2 ? 1 : -1;
  return (
    <div style={{ position: "absolute", left: 0, right: 0, top: 700, textAlign: "center", opacity: 1 - outp }}>
      <div style={{ fontWeight: 800, fontSize: 132, lineHeight: 1.1, background: GOLD_GRAD, WebkitBackgroundClip: "text", color: "transparent",
        transform: `translateX(${(1 - inn) * 600 * dir + outp * -400 * dir}px) skewX(${(1 - inn) * 18 * dir}deg) scale(${1 + lt * 0.04})`, filter: `blur(${(1 - inn) * 14 + outp * 10}px) drop-shadow(0 10px 30px rgba(0,0,0,.45))` }}>{text}</div>
      <div style={{ marginTop: 14, color: "#fff", fontWeight: 700, fontSize: 44, ...rise(lt, 0.25, 0.4, 30) }}>{sub}</div>
      <div style={{ position: "absolute", left: 140, right: 140, top: -40, height: 3, background: `linear-gradient(90deg,transparent,${GOLD},transparent)`, transform: `scaleX(${eo(seg(lt, 0.1, 0.6))})` }} />
    </div>
  );
};

export const Agent: React.FC = () => {
  const t = useT();
  const symIn = eo(seg(t, FORM1 - 0.1, FORM1 + 0.6)) * (1 - seg(t, BURST - 0.2, BURST + 0.1));
  const birdIn = eo(seg(t, FORM2 - 0.1, FORM2 + 0.6)) * (1 - seg(t, KIN - 0.4, KIN));
  const rays = Math.max(symIn, birdIn);
  const punch = (a: number) => (t > a && t < a + 0.5 ? 1 + 0.06 * Math.exp(-(t - a) * 8) : 1);
  return (
    <AbsoluteFill style={{ fontFamily: FONT, direction: "rtl", overflow: "hidden", background: `radial-gradient(1200px 1000px at 50% 45%,#165E37 0%,${G} 40%,#020E07 100%)` }}>
      {/* deep starfield */}
      <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
        {Array.from({ length: 140 }).map((_, k) => { const r = rng(5000 + k); return <circle key={k} cx={r() * 1080} cy={((r() * 1920 - t * 14 * (0.3 + r())) % 1920 + 1920) % 1920} r={0.6 + r() * 1.4} fill="#fff" opacity={0.15 + r() * 0.35} />; })}
      </svg>
      <Rays t={t} o={rays} />
      <Particles t={t} />
      {/* crisp logos over the particle cloud */}
      <div style={{ position: "absolute", left: CX - 330, top: CY - 270, width: 660, display: "flex", justifyContent: "center", opacity: symIn, transform: `scale(${punch(FORM1) * lerp(0.92, 1, symIn)})`, filter: "drop-shadow(0 0 30px rgba(242,220,152,.55))" }}>
        <Img src={img("sym-gold.svg")} style={{ height: 520 }} />
      </div>
      <div style={{ position: "absolute", left: 0, right: 0, top: CY - 190, display: "flex", justifyContent: "center", opacity: birdIn, transform: `scale(${punch(FORM2) * lerp(0.92, 1, birdIn)})`, filter: "drop-shadow(0 0 30px rgba(242,220,152,.55))" }}>
        <Img src={img("ia-gold.png")} style={{ width: 820 }} />
      </div>
      {/* intro hook text (visible from frame 0) */}
      <div style={{ position: "absolute", top: 230, left: 0, right: 0, textAlign: "center", opacity: 1 - seg(t, FORM1 - 0.6, FORM1 - 0.2) }}>
        <div style={{ color: "#fff", fontWeight: 700, fontSize: 50 }}>تذكرتك من</div>
        <div style={{ fontWeight: 800, fontSize: 120, lineHeight: 1.1, background: GOLD_GRAD, WebkitBackgroundClip: "text", color: "transparent" }}>الوكيل العام</div>
        <div style={{ color: "#fff", fontWeight: 700, fontSize: 50, ...rise(t, 1.2, 0.5) }}>للخطوط الجوية العراقية</div>
      </div>
      {/* after symbol forms */}
      <div style={{ position: "absolute", top: 1240, left: 0, right: 0, textAlign: "center", opacity: symIn }}>
        <div style={{ color: "#fff", fontWeight: 800, fontSize: 110, ...rise(t, FORM1 + 0.15, 0.5, 40) }}>سماء ديالى</div>
        <div style={{ color: GL, fontWeight: 700, fontSize: 44, lineHeight: 1.35, ...rise(t, FORM1 + 0.5, 0.5, 30) }}>الوكيل العام للخطوط الجوية العراقية<br />في محافظة ديالى</div>
      </div>
      <div style={{ position: "absolute", top: 1240, left: 0, right: 0, textAlign: "center", opacity: birdIn }}>
        <div style={{ color: "#fff", fontWeight: 800, fontSize: 84, ...rise(t, FORM2 + 0.15, 0.5, 40) }}>الخطوط الجوية العراقية</div>
        <div style={{ color: GL, fontWeight: 700, fontSize: 46, ...rise(t, FORM2 + 0.5, 0.5, 30) }}>تذكرتك من المصدر مباشرةً</div>
      </div>
      <Kinetic t={t} at={KIN} i={0} text="كل الوجهات" sub="على رحلات الخطوط الجوية العراقية" />
      <Kinetic t={t} at={KIN + 4 * B} i={1} text="إصدار فوري" sub="تذكرتك جاهزة خلال دقيقة" />
      <Kinetic t={t} at={KIN + 8 * B} i={2} text="من أي محافظة" sub="وتصلك تذكرتك على الواتساب" />
      <Flare t={t} at={FORM1} />
      <Flare t={t} at={FORM2} />
      <Flash at={FORM1} d={0.45} o={0.6} c={GL} />
      <Flash at={BURST} d={0.3} o={0.35} c={GL} />
      <Flash at={FORM2} d={0.45} o={0.6} c={GL} />
      <Closing t0={CLOSE} cta="احجز من الوكيل العام" sub="الأرقام المعتمدة لسماء ديالى" />
      <Grain o={0.06} />
      <Music k="r4" total={R4_TOTAL} />
    </AbsoluteFill>
  );
};
void back; void Lockup;
