// Reel 6 — 2027: gold extruded numbers roll 2026→2027 under fireworks, then three New Year tickets fly in.
import React from "react";
import { AbsoluteFill, Img } from "remotion";
import { FONT } from "./fonts";
import { Closing, DG, Flash, G, GL, GOLD, GOLD_GRAD, Grain, Lockup, Music, back, eio, eo, fmt, img, lerp, rise, rng, seg, useT } from "./common";

const B = 0.5108;
const ROLL = 3.5;                 // drop: 6 -> 7
const T1 = ROLL + 4 * B, TD = 6 * B;
const FAN = T1 + 3 * TD;
const CLOSE = FAN + 8 * B;
export const R6_TOTAL = CLOSE + 5.8;
const TRIPS = [
  { k: "istanbul", n: "إسطنبول", p: 675000, d: "4 أيام / 3 ليالٍ", air: "طيران فلاي بغداد" },
  { k: "beirut", n: "بيروت", p: 630000, d: "6 أيام / 5 ليالٍ", air: "طيران أور" },
  { k: "dubai", n: "دبي", p: 860000, d: "4 أيام / 3 ليالٍ", air: "طيران فلاي بغداد" },
];

// fireworks: deterministic bursts
const BURSTS = (() => {
  const r = rng(2027), out: { t: number; x: number; y: number; n: number; c: string; s: number }[] = [];
  const cols = [GL, "#FFFFFF", GOLD, "#FBE7A9", "#9FD9B0"];
  for (let i = 0; i < 26; i++) out.push({ t: -0.6 + i * 0.82 + r() * 0.3, x: 120 + r() * 840, y: 160 + r() * 700, n: 34 + Math.floor(r() * 26), c: cols[i % cols.length], s: 0.7 + r() * 0.7 });
  [ROLL, ROLL + 0.12, ROLL + 0.25].forEach((tt, i) => out.push({ t: tt, x: 300 + i * 240, y: 520 - (i % 2) * 120, n: 70, c: i === 1 ? "#fff" : GL, s: 1.5 }));
  return out;
})();

const Fireworks: React.FC<{ t: number; o?: number }> = ({ t, o = 1 }) => (
  <svg width={1080} height={1920} style={{ position: "absolute", inset: 0, opacity: o, mixBlendMode: "screen" }}>
    {BURSTS.map((b, i) => {
      const lt = t - b.t;
      if (lt < -0.5 || lt > 2.2) return null;
      if (lt < 0) { // rising shell
        const u = 1 + lt / 0.5; return <circle key={i} cx={b.x} cy={lerp(1900, b.y, eo(u))} r={3} fill={b.c} opacity={0.8} />;
      }
      const r = rng(9000 + i);
      return (
        <g key={i}>
          {lt < 0.25 && <circle cx={b.x} cy={b.y} r={80 * b.s * (lt / 0.25)} fill={b.c} opacity={0.5 * (1 - lt / 0.25)} />}
          {Array.from({ length: b.n }).map((_, j) => {
            const a = (j / b.n) * Math.PI * 2 + r() * 0.2, sp = (230 + r() * 120) * b.s;
            const e = 1 - Math.exp(-lt * 2.6), g = 70 * lt * lt;
            const x = b.x + Math.cos(a) * sp * e, y = b.y + Math.sin(a) * sp * e + g;
            const e2 = 1 - Math.exp(-Math.max(0, lt - 0.12) * 2.6);
            const x2 = b.x + Math.cos(a) * sp * e2, y2 = b.y + Math.sin(a) * sp * e2 + 70 * Math.max(0, lt - 0.12) ** 2;
            const op = (1 - seg(lt, 0.6, 2.0)) * (0.7 + 0.3 * Math.sin(lt * 30 + j));
            return <line key={j} x1={x2} y1={y2} x2={x} y2={y} stroke={b.c} strokeWidth={3.4 * b.s} strokeLinecap="round" opacity={op} />;
          })}
        </g>
      );
    })}
  </svg>
);

// 3D extruded gold digits
const Digit: React.FC<{ ch: string; fs: number }> = ({ ch, fs }) => {
  const depth = 16;
  const sh = Array.from({ length: depth }, (_, i) => `${i * 0.6}px ${i + 1}px 0 ${i < depth - 2 ? "#7A5A1C" : "#3A2A08"}`).join(",");
  return (
    <span style={{ position: "relative", display: "inline-block", fontWeight: 800, fontSize: fs, lineHeight: 1 }}>
      <span style={{ color: "#8C6A22", textShadow: sh + ", 0 30px 50px rgba(0,0,0,.5)" }}>{ch}</span>
      <span style={{ position: "absolute", left: 0, top: 0, background: "linear-gradient(180deg,#FFF6D2 0%,#F2DC98 30%,#C9A44C 62%,#A8862F 82%,#E9CF85 100%)", WebkitBackgroundClip: "text", color: "transparent" }}>{ch}</span>
    </span>
  );
};

const Year: React.FC<{ t: number }> = ({ t }) => {
  const roll = eio(seg(t, ROLL - 0.35, ROLL));
  const fs = 300;
  const tiltY = Math.sin(t * 0.7) * 10, tiltX = 12 + Math.cos(t * 0.6) * 4;
  return (
    <div style={{ perspective: 1600 }}>
      <div style={{ direction: "ltr", display: "flex", justifyContent: "center", transform: `rotateX(${tiltX}deg) rotateY(${tiltY}deg) scale(${1 + 0.08 * Math.exp(-Math.max(0, t - ROLL) * 5) * (t > ROLL ? 1 : 0)})`, position: "relative" }}>
        <Digit ch="2" fs={fs} /><Digit ch="0" fs={fs} /><Digit ch="2" fs={fs} />
        <span style={{ position: "relative", display: "inline-block", height: fs * 1.05, overflow: "hidden", width: fs * 0.6 }}>
          <span style={{ position: "absolute", left: 0, top: -roll * fs * 1.05 }}><Digit ch="6" fs={fs} /></span>
          <span style={{ position: "absolute", left: 0, top: (1 - roll) * fs * 1.05 }}><Digit ch="7" fs={fs} /></span>
        </span>
      </div>
    </div>
  );
};

const Ticket: React.FC<{ tr: (typeof TRIPS)[number]; lt: number; w?: number }> = ({ tr, lt }) => {
  const cnt = Math.round(lerp(tr.p * 0.6, tr.p, eio(seg(lt, 0.6, 1.4))) / 5000) * 5000;
  return (
    <div style={{ position: "relative", width: 820, height: 1000, borderRadius: 40, overflow: "hidden", background: "#fff", boxShadow: "0 50px 100px rgba(0,0,0,.55)" }}>
      <Img src={img(tr.k + ".jpg")} style={{ position: "absolute", left: 0, top: 0, width: 820, height: 560, objectFit: "cover" }} />
      <div style={{ position: "absolute", left: 0, top: 0, width: 820, height: 560, background: "linear-gradient(180deg,rgba(4,30,16,.15),rgba(4,30,16,.65))" }} />
      <div style={{ position: "absolute", right: 34, top: 30, padding: "6px 22px 10px", borderRadius: 30, background: GOLD_GRAD, color: G, fontWeight: 800, fontSize: 30 }}>برنامج رأس السنة 2027</div>
      <div style={{ position: "absolute", right: 40, top: 400, color: "#fff", fontWeight: 800, fontSize: 118, lineHeight: 1, textShadow: "0 6px 24px rgba(0,0,0,.5)" }}>{tr.n}</div>
      <div style={{ position: "absolute", left: 40, right: 40, top: 590, display: "flex", justifyContent: "space-between", direction: "rtl" }}>
        {[["المدة", tr.d], ["الطيران", tr.air]].map(([a, b]) => (
          <div key={a}><div style={{ color: DG, fontWeight: 700, fontSize: 28 }}>{a}</div><div style={{ color: G, fontWeight: 800, fontSize: 42 }}>{b}</div></div>
        ))}
      </div>
      <div style={{ position: "absolute", left: 30, right: 30, top: 720, borderTop: "4px dashed #C9D6CB" }} />
      <div style={{ position: "absolute", left: -30, top: 692, width: 60, height: 60, borderRadius: 30, background: "#061A10" }} />
      <div style={{ position: "absolute", right: -30, top: 692, width: 60, height: 60, borderRadius: 30, background: "#061A10" }} />
      <div style={{ position: "absolute", left: 0, right: 0, top: 750, bottom: 0, background: `linear-gradient(160deg,#17643A,${G})`, textAlign: "center", paddingTop: 30 }}>
        <div style={{ color: GL, fontWeight: 700, fontSize: 34 }}>ابتداءً من</div>
        <div style={{ direction: "ltr", fontWeight: 800, fontSize: 112, lineHeight: 1.05, background: GOLD_GRAD, WebkitBackgroundClip: "text", color: "transparent" }}>{fmt(cnt)}<span style={{ fontSize: 44, marginLeft: 10 }}>د.ع</span></div>
      </div>
    </div>
  );
};

export const NewYear: React.FC = () => {
  const t = useT();
  const yearOut = eio(seg(t, T1 - 0.4, T1 + 0.2));
  const endFade = 1 - seg(t, CLOSE, CLOSE + 0.35);
  const fanIn = eo(seg(t, FAN, FAN + 0.8));
  return (
    <AbsoluteFill style={{ fontFamily: FONT, direction: "rtl", overflow: "hidden", background: `radial-gradient(1300px 1000px at 50% 30%,#123D2A 0%,#071E14 50%,#020A06 100%)` }}>
      <svg width={1080} height={1920} style={{ position: "absolute", inset: 0 }}>
        {Array.from({ length: 120 }).map((_, k) => { const r = rng(40 + k); return <circle key={k} cx={r() * 1080} cy={r() * 1400} r={0.6 + r() * 1.4} fill="#fff" opacity={(0.2 + r() * 0.5) * (0.6 + 0.4 * Math.sin(t * 3 + k))} />; })}
      </svg>
      <Fireworks t={t} o={0.95 - 0.35 * seg(t, T1, T1 + 0.5) + 0.3 * seg(t, FAN, FAN + 0.5)} />
      <div style={{ position: "absolute", inset: 0, opacity: endFade }}>
        <div style={{ position: "absolute", top: 110, left: 0, right: 0, display: "flex", justifyContent: "center" }}><Lockup light scale={0.9} /></div>
        {/* year */}
        <div style={{ position: "absolute", top: 560, left: 0, right: 0, opacity: 1 - yearOut, transform: `translateY(${-yearOut * 300}px) scale(${1 - yearOut * 0.3})` }}>
          <div style={{ textAlign: "center", color: "#fff", fontWeight: 700, fontSize: 56, marginBottom: 20 }}>استقبل</div>
          <Year t={t} />
          <div style={{ textAlign: "center", marginTop: 50, color: "#fff", fontWeight: 800, fontSize: 66, ...rise(t, ROLL + 0.2, 0.5) }}>
            مع <span style={{ background: GOLD_GRAD, WebkitBackgroundClip: "text", color: "transparent" }}>برامج رأس السنة</span>
          </div>
        </div>
        {/* tickets */}
        {TRIPS.map((tr, i) => {
          const a = T1 + i * TD, lt = t - a;
          if (lt < 0 || t > FAN + 0.05) return null;
          const inn = eio(seg(lt, 0, 0.75)), out = eio(seg(lt, TD - 0.4, TD));
          const ry = lerp(i % 2 ? 70 : -70, 0, inn) + Math.sin(lt * 1.3) * 5 + out * (i % 2 ? -60 : 60);
          const rz = lerp(i % 2 ? -14 : 14, 0, inn);
          return (
            <div key={tr.k} style={{ position: "absolute", left: 130, top: 470, perspective: 1800 }}>
              <div style={{ transform: `translateZ(${lerp(-900, 0, inn) - out * 600}px) translateX(${out * (i % 2 ? 700 : -700)}px) rotateY(${ry}deg) rotateZ(${rz}deg)`, opacity: eo(seg(lt, 0, 0.25)) * (1 - out) }}>
                <Ticket tr={tr} lt={lt} />
              </div>
            </div>
          );
        })}
        {/* fan of all three */}
        {t >= FAN && (
          <div style={{ position: "absolute", left: 0, right: 0, top: -60, height: 900 }}>
            {TRIPS.map((tr, i) => {
              const ang = (i - 1) * 10 * fanIn, dx = (i - 1) * 275 * fanIn, dy = Math.abs(i - 1) * 50 * fanIn;
              return (
                <div key={tr.k} style={{ position: "absolute", left: 540 - 410, top: 0, transformOrigin: "50% 120%", transform: `translate(${dx}px,${dy}px) rotate(${ang}deg) scale(.5)`, zIndex: i === 1 ? 3 : 1 }}>
                  <Ticket tr={tr} lt={5} />
                </div>
              );
            })}
          </div>
        )}
        {t >= FAN && <div style={{ position: "absolute", top: 1240, left: 0, right: 0, textAlign: "center", ...rise(t, FAN + 0.4, 0.5) }}>
          <div style={{ color: "#fff", fontWeight: 800, fontSize: 72 }}>احجز مقعدك <span style={{ background: GOLD_GRAD, WebkitBackgroundClip: "text", color: "transparent" }}>الآن</span></div>
          <div style={{ color: GL, fontWeight: 700, fontSize: 40 }}>إسطنبول · بيروت · دبي</div>
        </div>}
      </div>
      <Flash at={ROLL} d={0.45} o={0.28} c={GL} />
      <Flash at={FAN} d={0.3} o={0.3} />
      <Closing t0={CLOSE} cta="احجز برنامج رأس السنة" sub="إسطنبول · بيروت · دبي" />
      <Grain o={0.06} />
      <Music k="r6" total={R6_TOTAL} />
    </AbsoluteFill>
  );
};
void back;
