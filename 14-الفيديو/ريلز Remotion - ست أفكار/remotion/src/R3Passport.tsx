// Reel 3 — a green passport opens; gold/ink visa stamps slam onto the pages with dust and glow.
import React from "react";
import { AbsoluteFill, Img } from "remotion";
import { FONT } from "./fonts";
import { Closing, DG, Flash, G, GL, GOLD, GOLD_GRAD, Grain, Lockup, M, Music, back, eio, eo, fmt, img, lerp, rise, rng, seg, useT } from "./common";

const B = 0.6502;
const OPEN = 2.0;
const S0 = OPEN + 1.0, SP = 4 * B; // stamp k lands at S0 + k*SP
const VISAS = [
  { n: "الأردن", en: "JORDAN", p: 40000, from: true, ink: "#0E4D2C", shape: "circle", rot: -12 },
  { n: "مسقط", en: "OMAN", p: 40000, from: true, ink: "#7A1F2B", shape: "rect", rot: 8 },
  { n: "تايلند", en: "THAILAND", p: 90000, from: true, ink: "#1D4E7A", shape: "hex", rot: -6 },
  { n: "مصر", en: "EGYPT", p: 120000, from: false, ink: "#8A6A1E", shape: "circle", rot: 10 },
  { n: "دبي", en: "DUBAI", p: 135000, from: true, ink: "#2F7A41", shape: "rect", rot: -9 },
];
const CLOSE_BOOK = S0 + 5 * SP - 0.4;
const CLOSE = CLOSE_BOOK + 1.6;
export const R3_TOTAL = CLOSE + 5.6;
const PW = 640, PH = 880;

const Guilloche: React.FC<{ seed: number }> = ({ seed }) => (
  <svg width={PW} height={PH} style={{ position: "absolute", inset: 0 }}>
    {Array.from({ length: 22 }).map((_, k) => {
      const y0 = 60 + k * 38, a = 10 + (k % 3) * 4, f = 0.018 + ((k + seed) % 4) * 0.004;
      let d = `M0 ${y0}`; for (let x = 0; x <= PW; x += 16) d += ` L${x} ${(y0 + Math.sin(x * f + k + seed) * a).toFixed(1)}`;
      return <path key={k} d={d} stroke="#B9CDB9" strokeWidth={1.2} fill="none" opacity={0.55} />;
    })}
    <circle cx={PW / 2} cy={PH / 2} r={210} fill="none" stroke="#C7D7C3" strokeWidth={1} opacity={0.6} />
  </svg>
);

const Stamp: React.FC<{ v: (typeof VISAS)[number]; k: number }> = ({ v, k }) => {
  const id = "rough" + k;
  const ring = `${v.en} · VISA · ${v.en} · VISA · `;
  return (
    <svg width={460} height={460} viewBox="0 0 460 460" style={{ overflow: "visible" }}>
      <defs>
        <filter id={id}><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed={k + 3} result="n" />
          <feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -1.3 1.45" result="m" />
          <feComposite in="SourceGraphic" in2="m" operator="in" result="c" />
          <feTurbulence type="turbulence" baseFrequency="0.04" numOctaves="1" seed={k} result="w" />
          <feDisplacementMap in="c" in2="w" scale="5" />
        </filter>
        <path id={"ring" + k} d="M230 230 m -168 0 a 168 168 0 1 1 336 0 a 168 168 0 1 1 -336 0" />
      </defs>
      <g filter={`url(#${id})`} fill={v.ink} stroke={v.ink}>
        {v.shape === "circle" && <>
          <circle cx={230} cy={230} r={205} fill="none" strokeWidth={12} />
          <circle cx={230} cy={230} r={140} fill="none" strokeWidth={5} />
          <text fontFamily={FONT} fontWeight={800} fontSize={34} letterSpacing={4} stroke="none"><textPath href={"#ring" + k} startOffset="0">{ring}</textPath></text>
        </>}
        {v.shape === "rect" && <>
          <rect x={20} y={70} width={420} height={320} rx={26} fill="none" strokeWidth={12} />
          <rect x={44} y={94} width={372} height={272} rx={14} fill="none" strokeWidth={4} />
          <text x={230} y={142} textAnchor="middle" fontFamily={FONT} fontWeight={800} fontSize={40} letterSpacing={6} stroke="none">{v.en}</text>
        </>}
        {v.shape === "hex" && <>
          <polygon points="230,18 414,124 414,336 230,442 46,336 46,124" fill="none" strokeWidth={12} />
          <polygon points="230,58 380,144 380,316 230,402 80,316 80,144" fill="none" strokeWidth={4} />
          <text x={230} y={150} textAnchor="middle" fontFamily={FONT} fontWeight={800} fontSize={36} letterSpacing={5} stroke="none">{v.en}</text>
        </>}
        <text x={230} y={250} textAnchor="middle" fontFamily={FONT} fontWeight={800} fontSize={86} stroke="none" direction="rtl">{v.n}</text>
        <text x={230} y={318} textAnchor="middle" fontFamily={FONT} fontWeight={800} fontSize={44} letterSpacing={10} stroke="none">VISA</text>
      </g>
    </svg>
  );
};

const Page: React.FC<{ k: number; t: number }> = ({ k, t }) => {
  const v = VISAS[k], at = S0 + k * SP, lt = t - at;
  const land = seg(lt, -0.22, 0);
  const sc = lt < 0 ? lerp(2.6, 1, eio(land)) : 1 - 0.04 * Math.exp(-lt * 9) * Math.sin(lt * 40);
  return (
    <div style={{ position: "absolute", inset: 0, borderRadius: "10px 26px 26px 10px", overflow: "hidden", background: "linear-gradient(90deg,#E9E3D0 0%,#F8F4E8 8%,#FBF8EF 70%,#F1ECDD 100%)" }}>
      <Guilloche seed={k} />
      <div style={{ position: "absolute", top: 34, left: 40, right: 40, display: "flex", justifyContent: "space-between", color: "#8EA48C", fontWeight: 700, fontSize: 24, direction: "ltr" }}><span>VISAS</span><span>{String(k * 2 + 4).padStart(2, "0")}</span></div>
      {lt > -0.22 && (
        <div style={{ position: "absolute", left: PW / 2 - 230, top: 90, width: 460, height: 460, opacity: lt < 0 ? land * 0.9 : 0.92, transform: `rotate(${v.rot + (lt < 0 ? (1 - land) * 25 : 0)}deg) scale(${sc})`, mixBlendMode: "multiply" }}>
          <Stamp v={v} k={k} />
        </div>
      )}
      {lt > 0 && lt < 0.6 && <div style={{ position: "absolute", left: PW / 2 - 300, top: 20, width: 600, height: 600, borderRadius: "50%", background: `radial-gradient(closest-side,${GL}aa,transparent)`, opacity: 1 - lt / 0.6, mixBlendMode: "screen" }} />}
      <div style={{ position: "absolute", left: 0, right: 0, top: 600, textAlign: "center", direction: "rtl" }}>
        <div style={{ fontWeight: 800, fontSize: 52, color: G, ...rise(lt, 0.25, 0.4, 24) }}>تأشيرة {v.n}</div>
        <div style={{ ...rise(lt, 0.4, 0.45, 24) }}>
          {v.from && <div style={{ fontWeight: 700, fontSize: 30, color: DG }}>ابتداءً من</div>}
          <div style={{ direction: "ltr", fontWeight: 800, fontSize: 92, lineHeight: 1.05, color: G }}>{fmt(v.p)}<span style={{ fontSize: 38, marginLeft: 10 }}>د.ع</span></div>
        </div>
      </div>
    </div>
  );
};

const Dust: React.FC<{ t: number }> = ({ t }) => (
  <svg width={1080} height={1920} style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
    {VISAS.map((_, k) => {
      const lt = t - (S0 + k * SP);
      if (lt < 0 || lt > 1.2) return null;
      return Array.from({ length: 40 }).map((__, j) => {
        const r = rng(900 + k * 77 + j); const a = r() * Math.PI * 2, sp = 200 + r() * 520, e = 1 - Math.exp(-lt * 5);
        return <circle key={k + "-" + j} cx={540 + Math.cos(a) * sp * e} cy={860 + Math.sin(a) * sp * e * 0.7 - 60 * lt} r={1.5 + r() * 4} fill={j % 3 ? GL : "#fff"} opacity={(1 - lt / 1.2) * 0.9} />;
      });
    })}
  </svg>
);

export const Passport: React.FC = () => {
  const t = useT();
  const open = eio(seg(t, OPEN, OPEN + 0.9));
  const closeB = eio(seg(t, CLOSE_BOOK, CLOSE_BOOK + 0.8));
  const k = Math.max(0, Math.min(4, Math.floor((t - S0 + SP - 1.0) / SP)));
  // camera: idle float, shake on each stamp
  let shake = 0; for (let j = 0; j < 5; j++) { const lt = t - (S0 + j * SP); if (lt > 0 && lt < 0.35) shake += (1 - lt / 0.35) * 16; }
  const sx = Math.sin(t * 83) * shake, sy = Math.cos(t * 71) * shake;
  const tiltX = lerp(28, 8, open) + Math.sin(t * 0.8) * 2 + closeB * 14;
  const tiltY = Math.sin(t * 0.6) * 4 - 6 * (1 - open);
  const zoom = lerp(0.92, 1, open) * lerp(1, 0.62, closeB);
  const endFade = 1 - seg(t, CLOSE, CLOSE + 0.35);
  return (
    <AbsoluteFill style={{ fontFamily: FONT, direction: "rtl", overflow: "hidden", background: `radial-gradient(1100px 900px at 50% 45%,#1D6A40 0%,${G} 45%,#04180D 100%)` }}>
      <AbsoluteFill style={{ background: `conic-gradient(from ${t * 12}deg at 50% 42%,transparent 0deg,rgba(201,164,76,.12) 20deg,transparent 40deg,transparent 120deg,rgba(201,164,76,.1) 140deg,transparent 160deg,transparent 240deg,rgba(201,164,76,.12) 260deg,transparent 280deg)` }} />
      <div style={{ position: "absolute", inset: 0, opacity: endFade }}>
        <div style={{ position: "absolute", top: 110, left: 0, right: 0, display: "flex", justifyContent: "center" }}><Lockup light scale={0.92} /></div>
        <div style={{ position: "absolute", top: 380, left: 0, right: 0, textAlign: "center", color: "#fff", fontWeight: 800, fontSize: 62, ...rise(t, 0, 0.01) }}>
          {t < CLOSE_BOOK + 0.4 ? <>تأشيرتك <span style={{ background: GOLD_GRAD, WebkitBackgroundClip: "text", color: "transparent" }}>من عندنا</span></> :
            <div style={rise(t, CLOSE_BOOK + 0.4, 0.5)}>التأشيرة والتذكرة <span style={{ background: GOLD_GRAD, WebkitBackgroundClip: "text", color: "transparent" }}>في مكان واحد</span></div>}
        </div>
        <div style={{ position: "absolute", left: 0, top: 0, width: 1080, height: 1920, perspective: 2200, transform: `translate(${sx}px,${sy}px)` }}>
          <div style={{ position: "absolute", left: 540 - PW / 2, top: 500, width: PW, height: PH, transformStyle: "preserve-3d", transform: `rotateX(${tiltX}deg) rotateY(${tiltY}deg) scale(${zoom})` }}>
            {/* back cover + page block thickness */}
            <div style={{ position: "absolute", inset: -8, borderRadius: 30, background: "#0A3A20", transform: "translateZ(-26px)", boxShadow: "0 60px 90px rgba(0,0,0,.55)" }} />
            <div style={{ position: "absolute", inset: -2, borderRadius: 26, background: "repeating-linear-gradient(0deg,#EFE9D7 0 3px,#D9D2BC 3px 4px)", transform: "translateZ(-14px)" }} />
            {/* pages, top-most first */}
            {VISAS.map((_, j) => {
              const flip = j < VISAS.length - 1 ? eio(seg(t, S0 + j * SP + 1.75, S0 + j * SP + 2.35)) : 0;
              const visible = j >= k - 1;
              if (!visible) return null;
              return (
                <div key={j} style={{ position: "absolute", inset: 0, transformOrigin: "100% 50%", transform: `translateZ(${-j * 0.8}px) rotateY(${flip * 172}deg)`, backfaceVisibility: "hidden", zIndex: 10 - j }}>
                  <Page k={j} t={t} />
                  <div style={{ position: "absolute", inset: 0, background: `linear-gradient(90deg,rgba(0,0,0,${0.25 * Math.sin(flip * Math.PI)}),transparent 60%)`, borderRadius: "10px 26px 26px 10px" }} />
                </div>
              );
            })}
            {/* front cover: hinge on the right (Arabic passport opens leftward) */}
            <div style={{ position: "absolute", inset: -8, transformOrigin: "100% 50%", transform: `translateZ(6px) rotateY(${open * 176 - closeB * 176}deg)`, transformStyle: "preserve-3d", zIndex: 20, opacity: 1 - seg(open * 176 - closeB * 176, 95, 150) }}>
              <div style={{ position: "absolute", inset: 0, borderRadius: 30, backfaceVisibility: "hidden", background: `linear-gradient(150deg,#1C6A3E,${G} 45%,#083A20)`, boxShadow: "inset 0 2px 0 rgba(255,255,255,.15), inset 0 0 0 10px rgba(0,0,0,.08)" }}>
                <div style={{ position: "absolute", inset: 34, borderRadius: 18, border: `2px solid ${GOLD}`, opacity: 0.55 }} />
                <div style={{ position: "absolute", top: 130, left: 0, right: 0, textAlign: "center", fontWeight: 800, fontSize: 58, background: GOLD_GRAD, WebkitBackgroundClip: "text", color: "transparent" }}>جواز سفر</div>
                <div style={{ position: "absolute", top: 300, left: 0, right: 0, display: "flex", justifyContent: "center" }}>
                  <Img src={img("sym-gold.svg")} style={{ height: 260, filter: "drop-shadow(0 3px 0 rgba(0,0,0,.35)) drop-shadow(0 0 18px rgba(242,220,152,.35))" }} />
                </div>
                <div style={{ position: "absolute", top: 640, left: 0, right: 0, textAlign: "center", fontWeight: 800, fontSize: 48, letterSpacing: 10, background: GOLD_GRAD, WebkitBackgroundClip: "text", color: "transparent", direction: "ltr" }}>PASSPORT</div>
                <div style={{ position: "absolute", inset: 0, borderRadius: 30, background: `linear-gradient(${110 + t * 20}deg,transparent 35%,rgba(255,255,255,.16) 45%,transparent 55%)` }} />
              </div>
              <div style={{ position: "absolute", inset: 0, borderRadius: 30, transform: "rotateY(180deg)", backfaceVisibility: "hidden", background: "linear-gradient(90deg,#E6E0CC,#F6F2E6)" }}>
                <Img src={img("sym-green.svg")} style={{ position: "absolute", left: PW / 2 - 110, top: 300, height: 220, opacity: 0.12 }} />
              </div>
            </div>
          </div>
        </div>
        <Dust t={t} />
        {/* stamp counter */}
        <div style={{ position: "absolute", top: 1480, left: 0, right: 0, display: "flex", justifyContent: "center", gap: 16, opacity: eo(seg(t, S0 - 0.3, S0)) * (1 - seg(t, CLOSE_BOOK, CLOSE_BOOK + 0.4)) }}>
          {VISAS.map((v, j) => {
            const on = t > S0 + j * SP;
            return <div key={j} style={{ padding: "8px 22px 12px", borderRadius: 30, fontWeight: 800, fontSize: 30, color: on ? G : "rgba(255,255,255,.6)", background: on ? GOLD_GRAD : "rgba(255,255,255,.08)", border: `2px solid ${on ? GOLD : "rgba(255,255,255,.25)"}`, transform: `scale(${on ? 1 + 0.15 * Math.exp(-(t - S0 - j * SP) * 6) : 1})` }}>{v.n}</div>;
          })}
        </div>
      </div>
      <Flash at={OPEN} d={0.4} o={0.25} c={GL} />
      <Closing t0={CLOSE} cta="قدّم على تأشيرتك الآن" sub="وتذكرة طيرانك معها" />
      <Grain o={0.06} />
      <Music k="r3" total={R3_TOTAL} />
    </AbsoluteFill>
  );
};
void M; void back;
