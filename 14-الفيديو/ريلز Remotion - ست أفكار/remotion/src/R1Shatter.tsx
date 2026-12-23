// Reel 1 — the official price on a glass slab shatters and the discounted price shows behind it.
import React from "react";
import { AbsoluteFill, Img } from "remotion";
import { FONT } from "./fonts";
import { Closing, DG, Flash, G, GL, GOLD, GOLD_GRAD, Grain, H, Lockup, Music, W, back, eio, eo, fmt, img, lerp, rise, rng, seg, useT } from "./common";

export const R1_TOTAL = 20.9;
const B = 0.4644;
const R0 = 2.0, P = 8 * B; // shatter times R_i = R0 + i*P
const CITIES = [
  { k: "istanbul", n: "إسطنبول", o: 589000, p: 570000 },
  { k: "beirut", n: "بيروت", o: 419000, p: 410000 },
  { k: "cairo", n: "القاهرة", o: 603000, p: 585000 },
  { k: "muscat", n: "مسقط", o: 618000, p: 600000 },
];
const CLOSE = R0 + 3 * P + 2.35;

// shards: jittered 6x3 grid, two triangles per cell
const SW = 880, SH = 380;
const SHARDS = (() => {
  const r = rng(7), cols = 6, rows = 3, pts: number[][][] = [];
  for (let j = 0; j <= rows; j++) { pts[j] = []; for (let i = 0; i <= cols; i++) {
    const edge = i === 0 || i === cols || j === 0 || j === rows;
    pts[j][i] = [(i / cols) * SW + (edge && (i === 0 || i === cols) ? 0 : (r() - 0.5) * 90), (j / rows) * SH + (edge && (j === 0 || j === rows) ? 0 : (r() - 0.5) * 70)];
  } }
  const out: { poly: number[][]; c: number[]; v: number[]; rot: number[] }[] = [];
  for (let j = 0; j < rows; j++) for (let i = 0; i < cols; i++) {
    const a = pts[j][i], b = pts[j][i + 1], c = pts[j + 1][i + 1], d = pts[j + 1][i];
    for (const tri of r() > 0.5 ? [[a, b, c], [a, c, d]] : [[a, b, d], [b, c, d]]) {
      const cx = (tri[0][0] + tri[1][0] + tri[2][0]) / 3, cy = (tri[0][1] + tri[1][1] + tri[2][1]) / 3;
      const dx = cx - SW / 2, dy = cy - SH / 2, L = Math.hypot(dx, dy) + 40;
      out.push({ poly: tri, c: [cx, cy], v: [(dx / L) * (700 + r() * 700), (dy / L) * (500 + r() * 600) - 150, 300 + r() * 900], rot: [(r() - 0.5) * 300, (r() - 0.5) * 300, (r() - 0.5) * 200] });
    }
  }
  return out;
})();
// crack lines = shard edges, revealed from the impact point
const CRACKS = (() => {
  const seen = new Set<string>(), L: number[][] = [];
  for (const s of SHARDS) for (let k = 0; k < 3; k++) {
    const p = s.poly[k], q = s.poly[(k + 1) % 3];
    const key = [p, q].map((v) => v.map(Math.round).join(",")).sort().join("|");
    if (seen.has(key)) continue; seen.add(key);
    const onEdge = (p[0] === q[0] && (p[0] === 0 || p[0] === SW)) || (p[1] === q[1] && (p[1] === 0 || p[1] === SH));
    if (!onEdge) L.push([p[0], p[1], q[0], q[1], Math.hypot((p[0] + q[0]) / 2 - SW * 0.55, (p[1] + q[1]) / 2 - SH * 0.45)]);
  }
  return L;
})();

const SlabFace: React.FC<{ c: (typeof CITIES)[number] }> = ({ c }) => (
  <div style={{ width: SW, height: SH, borderRadius: 36, position: "relative", overflow: "hidden",
    background: "linear-gradient(150deg,rgba(255,255,255,.34),rgba(255,255,255,.12) 45%,rgba(255,255,255,.22))",
    border: "2px solid rgba(255,255,255,.55)", boxShadow: "inset 0 2px 0 rgba(255,255,255,.7)" }}>
    <div style={{ position: "absolute", inset: 0, background: "linear-gradient(115deg,transparent 30%,rgba(255,255,255,.35) 38%,transparent 46%)" }} />
    <div style={{ position: "absolute", top: 58, left: 0, right: 0, textAlign: "center", color: "#fff", fontWeight: 700, fontSize: 44 }}>السعر الرسمي</div>
    <div style={{ position: "absolute", top: 120, left: 0, right: 0, textAlign: "center", color: "#fff", fontWeight: 800, fontSize: 150, direction: "ltr", lineHeight: 1.1 }}>
      {fmt(c.o)}<span style={{ fontSize: 50, marginLeft: 14 }}>د.ع</span>
    </div>
  </div>
);

export const Shatter: React.FC = () => {
  const t = useT();
  const i = t < R0 + P - 3 * B ? 0 : Math.min(3, Math.floor((t - (R0 - 3 * B)) / P));
  const c = CITIES[i];
  const R = R0 + i * P, A = R - 3 * B; // city appears at A, shatters at R
  const local = t - A;
  const shat = t - R;
  const bgZoom = 1.12 - 0.08 * seg(t, A, A + P);
  const endHide = 1 - seg(t, CLOSE, CLOSE + 0.4);
  // camera shake at impact
  const sh = shat > 0 && shat < 0.3 ? (1 - shat / 0.3) * 14 : 0;
  const shx = Math.sin(t * 90) * sh, shy = Math.cos(t * 77) * sh;
  return (
    <AbsoluteFill style={{ background: "#06210F", fontFamily: FONT, direction: "rtl", overflow: "hidden" }}>
      {/* background photos, cross-dissolve at A_i */}
      {CITIES.map((cc, j) => {
        const a = R0 + j * P - 3 * B;
        const op = j === 0 ? 1 - seg(t, R0 + P - 3 * B, R0 + P - 3 * B + 0.35) : seg(t, a, a + 0.35) * (j === 3 ? 1 : 1 - seg(t, a + P, a + P + 0.35));
        if (op <= 0) return null;
        const z = 1.14 - 0.1 * seg(t, a, a + P + 0.5);
        return <Img key={cc.k} src={img(cc.k + ".jpg")} style={{ position: "absolute", inset: 0, width: W, height: H, objectFit: "cover", opacity: op, transform: `scale(${j === i ? bgZoom : z})` }} />;
      })}
      <AbsoluteFill style={{ background: "linear-gradient(180deg,rgba(4,30,16,.86) 0%,rgba(6,40,22,.45) 32%,rgba(6,40,22,.35) 55%,rgba(4,26,14,.92) 100%)" }} />
      {/* moving gold light */}
      <AbsoluteFill style={{ background: `radial-gradient(700px 500px at ${540 + Math.sin(t * 0.7) * 260}px ${1020 + Math.cos(t * 0.5) * 120}px, rgba(201,164,76,.28), transparent 70%)`, mixBlendMode: "screen" }} />

      <div style={{ opacity: endHide, position: "absolute", inset: 0, transform: `translate(${shx}px,${shy}px)` }}>
        <div style={{ position: "absolute", top: 120, left: 0, right: 0, display: "flex", justifyContent: "center", alignItems: "center", gap: 30 }}>
          <Lockup light />
          <div style={{ width: 2, height: 150, background: GOLD, opacity: 0.8 }} />
          <Img src={img("ia-white.png")} style={{ height: 70 }} />
        </div>
        <div style={{ position: "absolute", top: 400, left: 0, right: 0, textAlign: "center" }}>
          <span style={{ display: "inline-block", padding: "12px 34px 16px", borderRadius: 60, background: GOLD_GRAD, color: G, fontWeight: 800, fontSize: 38 }}>خصومات العراقية · ذهاب وإياب</span>
        </div>
        {/* city */}
        <div key={c.k} style={{ position: "absolute", top: 520, left: 0, right: 0, textAlign: "center", color: "#fff" }}>
          <div style={{ fontWeight: 700, fontSize: 48, color: GL, ...rise(local, 0.0, 0.45, 30) }}>من بغداد إلى</div>
          <div style={{ fontWeight: 800, fontSize: 168, lineHeight: 1.1, textShadow: "0 10px 40px rgba(0,0,0,.45)",
            opacity: eo(seg(local, 0.05, 0.5)), transform: `scale(${lerp(1.25, 1, eo(seg(local, 0.05, 0.6)))})`, filter: `blur(${(1 - eo(seg(local, 0.05, 0.5))) * 16}px)` }}>{c.n}</div>
        </div>

        {/* revealed discounted price (behind the slab) */}
        <div style={{ position: "absolute", top: 930, left: (W - SW) / 2, width: SW, height: SH, textAlign: "center",
          opacity: eo(seg(shat, 0, 0.25)), transform: `scale(${lerp(0.86, 1, back(seg(shat, 0, 0.5), 2.2))})` }}>
          <div style={{ position: "absolute", inset: 0, borderRadius: 36, background: "radial-gradient(closest-side,rgba(242,220,152,.35),transparent)", filter: "blur(20px)" }} />
          <div style={{ position: "relative", marginTop: 18, display: "inline-block", padding: "8px 26px 12px", borderRadius: 40, background: G, border: `2px solid ${GOLD}`, color: GL, fontWeight: 800, fontSize: 36 }}>بعد الخصم</div>
          <div style={{ position: "relative", marginTop: 6, direction: "ltr", color: "rgba(255,255,255,.75)", fontWeight: 700, fontSize: 46 }}>
            <span style={{ position: "relative" }}>{fmt(c.o)}
              <span style={{ position: "absolute", left: -8, right: -8, top: "52%", height: 5, background: "#E53935", transform: `rotate(-8deg) scaleX(${eo(seg(shat, 0.25, 0.55))})`, transformOrigin: "left" }} />
            </span>
          </div>
          <div style={{ position: "relative", direction: "ltr", fontWeight: 800, fontSize: 168, lineHeight: 1.05,
            background: GOLD_GRAD, WebkitBackgroundClip: "text", color: "transparent", filter: "drop-shadow(0 8px 24px rgba(0,0,0,.5))" }}>
            {fmt(Math.round(lerp(c.o, c.p, eio(seg(shat, 0.15, 0.9))) / 1000) * 1000)}<span style={{ fontSize: 56, marginLeft: 14 }}>د.ع</span>
          </div>
        </div>

        {/* slab: whole before impact, shards after */}
        <div style={{ position: "absolute", top: 930, left: (W - SW) / 2, width: SW, height: SH, perspective: 1400 }}>
          {shat < 0 ? (
            <div style={{ position: "absolute", inset: 0, opacity: eo(seg(local, 0.15, 0.55)), transform: `translateY(${(1 - eo(seg(local, 0.15, 0.6))) * 80}px) rotateX(${(1 - eo(seg(local, 0.15, 0.7))) * 30}deg)` }}>
              <SlabFace c={c} />
              <svg width={SW} height={SH} style={{ position: "absolute", inset: 0 }}>
                {CRACKS.map((l, k) => {
                  const p = seg(t, R - 0.75 + (l[4] / 600) * 0.45, R - 0.05);
                  if (p <= 0) return null;
                  return <line key={k} x1={l[0]} y1={l[1]} x2={lerp(l[0], l[2], p)} y2={lerp(l[1], l[3], p)} stroke="#fff" strokeWidth={2.4} strokeOpacity={0.9} style={{ filter: "drop-shadow(0 0 4px #fff)" }} />;
                })}
              </svg>
            </div>
          ) : shat < 1.3 ? (
            SHARDS.map((s, k) => {
              const q = shat;
              const e = 1 - Math.exp(-q * 3.2);
              const x = s.v[0] * e * 0.75, y = s.v[1] * e * 0.75 + 900 * q * q, z = s.v[2] * e;
              const op = 1 - seg(q, 0.55, 1.2);
              return (
                <div key={k} style={{ position: "absolute", inset: 0, clipPath: `polygon(${s.poly.map((p) => `${p[0]}px ${p[1]}px`).join(",")})`,
                  transformOrigin: `${s.c[0]}px ${s.c[1]}px`, opacity: op,
                  transform: `translate3d(${x}px,${y}px,${z}px) rotateX(${s.rot[0] * e}deg) rotateY(${s.rot[1] * e}deg) rotateZ(${s.rot[2] * e}deg)` }}>
                  <SlabFace c={c} />
                  <div style={{ position: "absolute", inset: 0, background: "rgba(255,255,255,.25)", mixBlendMode: "screen" }} />
                </div>
              );
            })
          ) : null}
        </div>

        {/* sparks at impact */}
        {shat > 0 && shat < 1 && (
          <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
            {Array.from({ length: 46 }).map((_, k) => {
              const r = rng(100 + k + i * 50); const a = r() * Math.PI * 2, sp = 500 + r() * 900;
              const e = 1 - Math.exp(-shat * 4);
              const x = 540 + Math.cos(a) * sp * e * 0.6, y = 1120 + Math.sin(a) * sp * e * 0.45 + 500 * shat * shat;
              return <circle key={k} cx={x} cy={y} r={2 + r() * 4} fill={k % 3 ? GL : "#fff"} opacity={1 - shat} />;
            })}
          </svg>
        )}

        <div style={{ position: "absolute", top: 1390, left: 0, right: 0, display: "flex", justifyContent: "center", alignItems: "center", gap: 18, color: "#fff", fontWeight: 700, fontSize: 40, ...rise(t, 0.2, 0.6) }}>
          على متن الخطوط الجوية العراقية
        </div>
        {/* progress dots */}
        <div style={{ position: "absolute", top: 1490, left: 0, right: 0, display: "flex", justifyContent: "center", gap: 18, direction: "ltr" }}>
          {CITIES.map((_, j) => <div key={j} style={{ width: j === i ? 54 : 16, height: 16, borderRadius: 10, background: j <= i ? GOLD : "rgba(255,255,255,.35)" }} />)}
        </div>
      </div>
      {CITIES.map((_, j) => <Flash key={j} at={R0 + j * P} d={0.3} o={0.55} />)}
      <Closing t0={CLOSE} cta="احجز تذكرتك بالسعر الجديد" sub="خصومات على رحلات الخطوط الجوية العراقية" />
      <Grain o={0.06} />
      <Music k="r1" total={R1_TOTAL} />
    </AbsoluteFill>
  );
};
void DG;
