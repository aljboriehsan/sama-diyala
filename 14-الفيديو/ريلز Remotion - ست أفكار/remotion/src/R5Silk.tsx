// Reel 5 — the silk road: gold route over a dot map of Asia, rising lanterns, two tilting 3D boarding passes.
import React from "react";
import { AbsoluteFill, Img } from "remotion";
import { FONT } from "./fonts";
import { Closing, DG, Flash, G, GL, GOLD, GOLD_GRAD, Grain, Lockup, M, Music, back, eio, eo, fmt, img, lerp, rise, rng, seg, useT } from "./common";
import DOTS from "./asia_dots.json";

const B = 0.418;
const PULL = 2.0;              // drop: camera pulls out
const R1A = PULL + 0.3, R1B = R1A + 8 * B;   // route Baghdad–Basra–Beijing
const R2A = R1B - 0.6, R2B = R2A + 6 * B;    // route Baghdad–Guangzhou
const PASS1 = R2B + 0.3, PASS2 = PASS1 + 12 * B, BOTH = PASS2 + 12 * B;
const CLOSE = BOTH + 6 * B;
export const R5_TOTAL = CLOSE + 5.8;

// map projection (lon/lat -> px at zoom 1)
const K = 10.2, LON0 = 28, LAT0 = 57, OY = 470;
const pr = (lon: number, lat: number) => [(lon - LON0) * K, OY + (LAT0 - lat) * K * 1.12];
const BGW = pr(44.4, 33.3), BSR = pr(47.8, 30.5), PEK = pr(116.4, 39.9), CAN = pr(113.3, 23.1);

const arc = (a: number[], b: number[], h: number) => {
  const mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2 - h;
  return { d: `M${a[0]} ${a[1]} Q${mx} ${my} ${b[0]} ${b[1]}`, at: (u: number) => [(1 - u) ** 2 * a[0] + 2 * (1 - u) * u * mx + u * u * b[0], (1 - u) ** 2 * a[1] + 2 * (1 - u) * u * my + u * u * b[1]] };
};
const A1 = arc(BGW, BSR, 12), A2 = arc(BSR, PEK, 260), A3 = arc(BGW, CAN, 170);
const len = (p: ReturnType<typeof arc>) => { let L = 0, q = p.at(0); for (let i = 1; i <= 60; i++) { const r = p.at(i / 60); L += Math.hypot(r[0] - q[0], r[1] - q[1]); q = r; } return L; };
const L1 = len(A1), L2 = len(A2), L3 = len(A3);

const Plane: React.FC<{ x: number; y: number; a: number }> = ({ x, y, a }) => (
  <g transform={`translate(${x} ${y}) rotate(${a})`}>
    <path d="M14 0 L-8 -5 L-12 -16 L-15 -16 L-12 -4 L-16 -3 L-19 -8 L-21 -8 L-19 0 L-21 8 L-19 8 L-16 3 L-12 4 L-15 16 L-12 16 L-8 5 Z" fill="#fff" stroke={G} strokeWidth={1.5} />
  </g>
);

const Route: React.FC<{ p: ReturnType<typeof arc>; L: number; u: number; z: number }> = ({ p, L, u, z }) => {
  if (u <= 0) return null;
  const q = p.at(Math.min(u, 0.999)), q2 = p.at(Math.min(u + 0.01, 1));
  const ang = (Math.atan2(q2[1] - q[1], q2[0] - q[0]) * 180) / Math.PI;
  return (
    <g>
      <path d={p.d} fill="none" stroke={GOLD} strokeWidth={9 / z} strokeOpacity={0.25} strokeDasharray={`${L * u} ${L}`} style={{ filter: "blur(4px)" }} />
      <path d={p.d} fill="none" stroke={GL} strokeWidth={3.2 / z} strokeDasharray={`${L * u} ${L}`} strokeLinecap="round" />
      {u < 1 && <g transform={`translate(${q[0]} ${q[1]}) scale(${1 / z})`}><Plane x={0} y={0} a={ang} /></g>}
    </g>
  );
};

const City: React.FC<{ p: number[]; n: string; code: string; t: number; at: number; z: number; side?: number; dy?: number }> = ({ p, n, code, t, at, z, side = 1, dy = 0 }) => {
  const s = back(seg(t, at, at + 0.4), 2.5);
  if (s <= 0) return null;
  const ring = seg(t, at, at + 1.2);
  return (
    <g transform={`translate(${p[0]} ${p[1]}) scale(${1 / z})`}>
      <circle r={40 * ring} fill="none" stroke={GL} strokeWidth={3} opacity={1 - ring} />
      <circle r={11 * s} fill={GL} stroke="#fff" strokeWidth={3} />
      <g transform={`translate(${side * 20} ${-26 + dy}) scale(${s})`}>
        <text textAnchor={side > 0 ? "end" : "start"} fontFamily={FONT} fontWeight={800} fontSize={44} fill="#fff">{n}</text>
        <text y={34} textAnchor={side > 0 ? "start" : "end"} fontFamily={FONT} fontWeight={700} fontSize={26} fill={GL} letterSpacing={3}>{code}</text>
      </g>
    </g>
  );
};

const Lanterns: React.FC<{ t: number }> = ({ t }) => (
  <>
    {Array.from({ length: 22 }).map((_, k) => {
      const r = rng(700 + k); const sp = 40 + r() * 70, x0 = r() * 1080, ph = r() * 1920, s = 0.5 + r() * 1.1;
      const y = 1980 - ((ph + t * sp * s) % 2100); const x = x0 + Math.sin(t * 0.8 + k) * 30;
      const fl = 0.75 + 0.25 * Math.sin(t * 9 + k * 3) * Math.sin(t * 5.3 + k);
      return (
        <div key={k} style={{ position: "absolute", left: x, top: y, width: 34 * s, height: 46 * s, borderRadius: `${12 * s}px ${12 * s}px ${16 * s}px ${16 * s}px`,
          background: `radial-gradient(circle at 50% 70%,#FFF3C4 0%,#F6B54A 38%,#C9661E 78%,#7A2E10 100%)`, opacity: (0.55 + 0.4 * s / 1.6) * fl,
          boxShadow: `0 0 ${30 * s}px ${10 * s}px rgba(246,170,70,${0.35 * fl})`, filter: s < 0.8 ? "blur(1.5px)" : undefined }} />
      );
    })}
  </>
);

const Pass: React.FC<{ t: number; at: number; city: string; code: string; photo: string; via?: boolean; ow: [number, number]; rt: [number, number] }> = ({ t, at, city, code, photo, via, ow, rt }) => {
  const lt = t - at;
  const inn = eio(seg(lt, 0, 0.8));
  const ry = lerp(-75, 0, inn) + Math.sin(lt * 1.2) * 7, rx = lerp(30, 6, inn) + Math.cos(lt * 1.1) * 3;
  const sweep = seg(lt, 0.9, 1.9);
  const cnt = (a: [number, number], d: number) => Math.round(lerp(a[0], a[1], eio(seg(lt, d, d + 0.7))) / 1000) * 1000;
  const Stop = ({ n, c }: { n: string; c: string }) => (
    <div style={{ textAlign: "center" }}><div style={{ fontWeight: 800, fontSize: 46, color: G, lineHeight: 1.1 }}>{n}</div><div style={{ fontWeight: 700, fontSize: 24, color: DG, letterSpacing: 3, direction: "ltr" }}>{c}</div></div>
  );
  const Arrows = () => (<svg width={60} height={36} viewBox="0 0 60 36"><path d="M8 11 H52 M44 4 L52 11 L44 18" stroke={GOLD} strokeWidth={3.5} fill="none" strokeLinecap="round" /><path d="M52 25 H8 M16 18 L8 25 L16 32" stroke={GOLD} strokeWidth={3.5} fill="none" strokeLinecap="round" /></svg>);
  const Price = ({ lab, a, d }: { lab: string; a: [number, number]; d: number }) => (
    <div style={{ flex: 1, textAlign: "center" }}>
      <div style={{ fontWeight: 700, fontSize: 30, color: "#fff" }}>{lab}</div>
      <div style={{ direction: "ltr", fontWeight: 700, fontSize: 30, color: "rgba(255,255,255,.7)", position: "relative", display: "inline-block" }}>{fmt(a[0])}
        <span style={{ position: "absolute", left: -6, right: -6, top: "55%", height: 4, background: "#E53935", transform: `rotate(-9deg) scaleX(${eo(seg(lt, d + 0.6, d + 0.9))})`, transformOrigin: "left" }} /></div>
      <div style={{ direction: "ltr", fontWeight: 800, fontSize: 62, lineHeight: 1.05, background: GOLD_GRAD, WebkitBackgroundClip: "text", color: "transparent" }}>{fmt(cnt(a, d))}<span style={{ fontSize: 28, marginLeft: 6 }}>د.ع</span></div>
    </div>
  );
  return (
    <div style={{ position: "absolute", left: 90, top: 640, width: 900, height: 940, perspective: 1900 }}>
      <div style={{ position: "absolute", inset: 0, transformStyle: "preserve-3d", transform: `rotateY(${ry}deg) rotateX(${rx}deg) translateZ(${lerp(-500, 0, inn)}px)`, opacity: eo(seg(lt, 0, 0.3)) }}>
        <div style={{ position: "absolute", inset: 0, borderRadius: 38, overflow: "hidden", background: "#fff", boxShadow: "0 50px 90px rgba(0,0,0,.55)" }}>
          <Img src={img(photo)} style={{ position: "absolute", left: 0, top: 0, width: 900, height: 380, objectFit: "cover" }} />
          <div style={{ position: "absolute", left: 0, top: 0, width: 900, height: 380, background: "linear-gradient(180deg,rgba(0,0,0,.05),rgba(0,0,0,.45))" }} />
          <div style={{ position: "absolute", right: 36, top: 30, display: "flex", alignItems: "center", gap: 14 }}>
            <Img src={img("ia-white.png")} style={{ height: 46 }} /><div style={{ color: "#fff", fontWeight: 800, fontSize: 30 }}>الخطوط الجوية العراقية</div>
          </div>
          <div style={{ position: "absolute", right: 40, top: 230, color: "#fff", fontWeight: 800, fontSize: 104, lineHeight: 1, textShadow: "0 6px 24px rgba(0,0,0,.5)" }}>{city}</div>
          {/* route row (new style: Arabic city over code, two opposing arrows) */}
          <div style={{ position: "absolute", left: 40, right: 40, top: 410, height: 130, display: "flex", alignItems: "center", justifyContent: "center", gap: 26, direction: "rtl" }}>
            <Stop n="بغداد" c="BGW" /><Arrows />{via && <><Stop n="البصرة" c="BSR" /><Arrows /></>}<Stop n={city} c={code} />
          </div>
          <div style={{ position: "absolute", left: 40, right: 40, top: 560, display: "flex", justifyContent: "center", gap: 18 }}>
            {["الخطوط الجوية العراقية", via ? "مروراً بالبصرة" : "رحلة مباشرة", "عودة مفتوحة"].map((x) => <span key={x} style={{ padding: "6px 20px 10px", borderRadius: 30, background: "#E9F2EA", color: G, fontWeight: 700, fontSize: 28 }}>{x}</span>)}
          </div>
          {/* perforation */}
          <div style={{ position: "absolute", left: 30, right: 30, top: 652, borderTop: "4px dashed #C9D6CB" }} />
          <div style={{ position: "absolute", left: -30, top: 624, width: 60, height: 60, borderRadius: 30, background: "#0B2416" }} />
          <div style={{ position: "absolute", right: -30, top: 624, width: 60, height: 60, borderRadius: 30, background: "#0B2416" }} />
          {/* stub */}
          <div style={{ position: "absolute", left: 0, right: 0, top: 680, bottom: 0, background: `linear-gradient(160deg,#17643A,${G})`, display: "flex", alignItems: "center", padding: "0 30px", gap: 10, direction: "rtl" }}>
            <Price lab="ذهاب" a={ow} d={0.9} />
            <div style={{ width: 2, height: 170, background: GOLD, opacity: 0.6 }} />
            <Price lab="ذهاب وإياب" a={rt} d={1.2} />
          </div>
          <div style={{ position: "absolute", inset: 0, background: `linear-gradient(115deg,transparent ${sweep * 140 - 30}%,rgba(255,255,255,.45) ${sweep * 140 - 20}%,transparent ${sweep * 140 - 10}%)`, pointerEvents: "none" }} />
        </div>
      </div>
    </div>
  );
};

export const Silk: React.FC = () => {
  const t = useT();
  // camera: start zoomed on Iraq, pull out on the drop
  const pull = eio(seg(t, PULL, PULL + 1.6));
  const z = lerp(3.4, 1, pull) * lerp(1, 1.06, seg(t, PULL + 1.6, PASS1));
  const fx = lerp(BGW[0], 540, pull), fy = lerp(BGW[1], 760, pull);
  const tx = 540 - fx * z, ty = 860 - fy * z;
  const mapFade = 1 - 0.78 * eo(seg(t, PASS1 - 0.2, PASS1 + 0.5));
  const endFade = 1 - seg(t, CLOSE, CLOSE + 0.35);
  const passOut1 = seg(t, PASS2 - 0.35, PASS2);
  return (
    <AbsoluteFill style={{ fontFamily: FONT, direction: "rtl", overflow: "hidden", background: `radial-gradient(1300px 1100px at 50% 40%,#0F3F25 0%,#082A18 50%,#020D07 100%)` }}>
      <div style={{ position: "absolute", inset: 0, opacity: endFade }}>
        <svg width={1080} height={1920} style={{ position: "absolute", inset: 0, opacity: mapFade }}>
          <g transform={`translate(${tx} ${ty}) scale(${z})`}>
            {DOTS.map(([lon, lat, iq], i) => {
              const [x, y] = pr(lon, lat);
              const tw = iq ? 0.75 + 0.25 * Math.sin(t * 6 + i) : 0.28 + 0.1 * Math.sin(t * 1.5 + i * 0.7);
              return <circle key={i} cx={x} cy={y} r={iq ? 3.6 : 2.6} fill={iq ? GL : "#7FA488"} opacity={tw} />;
            })}
            <Route p={A1} L={L1} u={eio(seg(t, R1A, R1A + 0.5))} z={z} />
            <Route p={A2} L={L2} u={eio(seg(t, R1A + 0.5, R1B))} z={z} />
            <Route p={A3} L={L3} u={eio(seg(t, R2A, R2B))} z={z} />
            <City p={BGW} n="بغداد" code="BGW" t={t} at={0} z={z} side={-1} dy={-30} />
            <City p={BSR} n="البصرة" code="BSR" t={t} at={R1A + 0.4} z={z} side={1} dy={70} />
            <City p={PEK} n="بكين" code="PEK" t={t} at={R1B - 0.1} z={z} side={-1} />
            <City p={CAN} n="غوانزو" code="CAN" t={t} at={R2B - 0.1} z={z} side={-1} />
          </g>
        </svg>
        <Lanterns t={t} />
        <div style={{ position: "absolute", top: 110, left: 0, right: 0, display: "flex", justifyContent: "center", alignItems: "center", gap: 28 }}>
          <Lockup light scale={0.9} />
          <div style={{ width: 2, height: 140, background: GOLD, opacity: 0.8 }} />
          <Img src={img("ia-white.png")} style={{ height: 64 }} />
        </div>
        <div style={{ position: "absolute", top: 1560, left: 0, right: 0, textAlign: "center", opacity: 1 - seg(t, PASS1 - 0.3, PASS1) }}>
          <div style={{ color: "#fff", fontWeight: 800, fontSize: 84 }}>من بغداد <span style={{ background: GOLD_GRAD, WebkitBackgroundClip: "text", color: "transparent" }}>إلى الصين</span></div>
          <div style={{ color: GL, fontWeight: 700, fontSize: 42, ...rise(t, PULL + 0.4, 0.5) }}>على متن الخطوط الجوية العراقية</div>
        </div>
        {t >= PASS1 && t < PASS2 + 0.1 && <div style={{ position: "absolute", inset: 0, opacity: 1 - passOut1, transform: `translateX(${passOut1 * -400}px)` }}>
          <Pass t={t} at={PASS1} city="بكين" code="PEK" photo="beijing.jpg" via ow={[1185000, 1130000]} rt={[2130000, 2050000]} /></div>}
        {t >= PASS2 && t < BOTH + 0.1 && <div style={{ position: "absolute", inset: 0, opacity: 1 - seg(t, BOTH - 0.3, BOTH) }}>
          <Pass t={t} at={PASS2} city="غوانزو" code="CAN" photo="guangzhou2.jpg" ow={[1490000, 1420000]} rt={[2675000, 2575000]} /></div>}
        {t >= PASS1 && <div style={{ position: "absolute", top: 470, left: 0, right: 0, textAlign: "center", ...rise(t, PASS1, 0.4) }}>
          <span style={{ display: "inline-block", padding: "10px 34px 14px", borderRadius: 50, background: GOLD_GRAD, color: G, fontWeight: 800, fontSize: 40 }}>السعر الرسمي… وبخصم إضافي</span>
        </div>}
        {t >= BOTH && (
          <div style={{ position: "absolute", top: 720, left: 0, right: 0, textAlign: "center" }}>
            {[{ c: "بكين", p: 2050000, at: BOTH }, { c: "غوانزو", p: 2575000, at: BOTH + 2 * B }].map((x, i) => (
              <div key={x.c} style={{ margin: "0 auto 40px", width: 860, height: 250, borderRadius: 36, background: "linear-gradient(160deg,rgba(23,100,58,.95),rgba(6,40,22,.95))", border: `2px solid ${GOLD}`, boxShadow: "0 30px 60px rgba(0,0,0,.45)", display: "flex", alignItems: "center", justifyContent: "space-between", padding: "0 50px", ...rise(t, x.at, 0.45, 60) }}>
                <div style={{ color: "#fff", fontWeight: 800, fontSize: 80 }}>{x.c}</div>
                <div style={{ textAlign: "center" }}><div style={{ color: GL, fontWeight: 700, fontSize: 28 }}>ذهاب وإياب</div>
                  <div style={{ direction: "ltr", fontWeight: 800, fontSize: 72, background: GOLD_GRAD, WebkitBackgroundClip: "text", color: "transparent" }}>{fmt(x.p)}<span style={{ fontSize: 30, marginLeft: 8 }}>د.ع</span></div></div>
              </div>
            ))}
            <div style={{ color: "#fff", fontWeight: 700, fontSize: 40, ...rise(t, BOTH + 4 * B, 0.4) }}>عودة مفتوحة · بكين مروراً بالبصرة</div>
          </div>
        )}
      </div>
      <Flash at={PULL} d={0.4} o={0.3} c={GL} />
      <Flash at={PASS1} d={0.3} o={0.3} />
      <Flash at={PASS2} d={0.3} o={0.3} />
      <Closing t0={CLOSE} cta="احجز رحلتك إلى الصين" sub="بكين وغوانزو على الخطوط الجوية العراقية" />
      <Grain o={0.06} />
      <Music k="r5" total={R5_TOTAL} />
    </AbsoluteFill>
  );
};
void M;
