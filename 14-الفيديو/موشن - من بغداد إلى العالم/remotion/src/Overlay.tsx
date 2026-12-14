import React from "react";
import { AbsoluteFill, useCurrentFrame } from "remotion";
import iraq from "./data/iraq.json";
import { FONT } from "./fonts";
import {
  BAGHDAD, FLIGHTS, LABEL_HOLD, FPS, H, T, W, arcPoint, clamp, easeOut, globeState, ll2v, makeProjector, seg,
} from "./geo";

const GOLD = "#C9A44C";
const GOLD_L = "#F2DC98";
const PLANE = "M21.5 15.2v-1.9l-8-5V3.5a1.5 1.5 0 0 0-3 0v4.8l-8 5v1.9l8-2.5v5.3l-2 1.5V21l3.5-1 3.5 1v-1.5l-2-1.5v-5.3z";
const IRAQ = (iraq as number[][][]).map((r) => r.map(([lon, lat]) => ll2v(lat, lon, 1.0012)));
const BG = ll2v(BAGHDAD.lat, BAGHDAD.lon, 1.0012);

export const Overlay: React.FC = () => {
  const frame = useCurrentFrame();
  const t = frame / FPS;
  const s = globeState(t);
  const proj = makeProjector(s);
  // مقياس العناصر حسب قرب الكاميرا
  const zoom = clamp((6.0 - s.dist) / (6.0 - 1.8));
  const endFade = 1 - seg(t, T.endStart - 0.1, T.endStart + 0.9);

  // حدود العراق: تُرسم من أول إطار وتكتمل في 1.2 ث، ثم تخفّ مع الابتعاد
  const iraqPaths = IRAQ.map((ring) => {
    const pts = ring.map(proj);
    return pts.map((p, i) => `${i ? "L" : "M"}${p.x.toFixed(1)} ${p.y.toFixed(1)}`).join(" ") + "Z";
  });
  const draw = 0.75 + 0.25 * easeOut(t / 1.0);
  const iraqOp = (0.35 + 0.65 * zoom) * endFade;
  const bg = proj(BG);

  // البطاقات: نبضة بغداد
  const pulses = [0, 1, 2].map((k) => {
    const ph = ((t - 0.45 + k * 0.55) % 1.65) / 1.65;
    return t < 0.45 - k * 0.55 + 0 && k > 0 ? null : ph;
  });

  return (
    <AbsoluteFill>
      <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
        <defs>
          <filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
            <feGaussianBlur stdDeviation="6" result="b" />
            <feMerge>
              <feMergeNode in="b" />
              <feMergeNode in="SourceGraphic" />
            </feMerge>
          </filter>
          <filter id="soft" x="-50%" y="-50%" width="200%" height="200%">
            <feGaussianBlur stdDeviation="3" />
          </filter>
          <radialGradient id="dot">
            <stop offset="0" stopColor="#fff" />
            <stop offset="0.35" stopColor={GOLD_L} />
            <stop offset="1" stopColor={GOLD} stopOpacity="0" />
          </radialGradient>
        </defs>

        {/* العراق */}
        <g opacity={iraqOp}>
          {iraqPaths.map((d, i) => (
            <path key={"f" + i} d={d} fill={GOLD} fillOpacity={0.05 + 0.09 * clamp(t / 1.0)} stroke="none" />
          ))}
          {iraqPaths.map((d, i) => (
            <path
              key={"s" + i}
              d={d}
              fill="none"
              stroke={GOLD_L}
              strokeWidth={2.2 + 2.2 * zoom}
              strokeLinejoin="round"
              pathLength={1}
              strokeDasharray={`${draw} 1`}
              filter="url(#glow)"
            />
          ))}
        </g>

        {/* مسارات الرحلات */}
        {FLIGHTS.map((f, i) => {
          const p = seg(t, f.start, f.end);
          if (p <= 0) return null;
          const pe = easeInOutSine(p);
          const N = 70;
          const pts = [];
          for (let k = 0; k <= N; k++) {
            const q = proj(arcPoint(f.A, f.B, (k / N) * pe));
            pts.push(q);
          }
          const d = pts.map((q, k) => `${k ? "L" : "M"}${q.x.toFixed(1)} ${q.y.toFixed(1)}`).join(" ");
          const head = pts[pts.length - 1];
          const prev = proj(arcPoint(f.A, f.B, Math.max(0, pe - 0.012)));
          const ang = (Math.atan2(head.y - prev.y, head.x - prev.x) * 180) / Math.PI + 90;
          const planeOp = (1 - seg(t, f.end - 0.25, f.end + 0.1)) * clamp((t - f.start) / 0.2);
          const sz = 30 + 26 * zoom;
          const op = endFade;
          return (
            <g key={i} opacity={op}>
              <path d={d} fill="none" stroke={GOLD} strokeOpacity={0.45} strokeWidth={10} strokeLinecap="round" filter="url(#soft)" />
              <path d={d} fill="none" stroke={GOLD} strokeWidth={3.4} strokeLinecap="round" />
              <path d={d} fill="none" stroke={GOLD_L} strokeWidth={1.2} strokeLinecap="round" strokeOpacity={0.8} />
              {planeOp > 0.01 && head.visible && (
                <g transform={`translate(${head.x} ${head.y}) rotate(${ang}) translate(${-sz / 2} ${-sz / 2}) scale(${sz / 24})`} opacity={planeOp}>
                  <path d={PLANE} fill="#000" opacity={0.35} transform="translate(0.6 1.2)" />
                  <path d={PLANE} fill="#0E4D2C" stroke="#fff" strokeWidth={1.1} strokeLinejoin="round" />
                </g>
              )}
            </g>
          );
        })}

        {/* نقاط الوصول وأسماء المدن */}
        {FLIGHTS.map((f, i) => {
          const a = t - f.end;
          if (a < -0.05) return null;
          const q = proj(f.B.clone().multiplyScalar(1.0012));
          if (!q.visible) return null;
          const pop = easeOut(a / 0.35);
          const ring = clamp(a / 0.9);
          const last = f.city.b === 4;
          const lab = easeOut((a - 0.05) / 0.45) * (last ? 1 : 1 - seg(a, LABEL_HOLD, LABEL_HOLD + 0.6));
          const fs = 34 + 8 * zoom;
          return (
            <g key={"c" + i} opacity={endFade}>
              <circle cx={q.x} cy={q.y} r={10 + 40 * ring} fill="none" stroke={GOLD_L} strokeWidth={2.5} opacity={(1 - ring) * 0.9} />
              <circle cx={q.x} cy={q.y} r={16 * pop} fill="url(#dot)" />
              <circle cx={q.x} cy={q.y} r={4.5 * pop} fill="#fff" />
              <text
                x={q.x + f.city.dx}
                y={q.y + f.city.dy + 12}
                textAnchor={f.city.anchor === "start" ? "end" : f.city.anchor === "end" ? "start" : "middle"}
                direction="rtl"
                fontFamily={FONT}
                fontWeight={700}
                fontSize={fs}
                fill="#fff"
                opacity={lab}
                style={{ paintOrder: "stroke", stroke: "rgba(4,20,12,.75)", strokeWidth: 7, strokeLinejoin: "round" }}
                transform={`translate(0 ${(1 - lab) * 10})`}
              >
                {f.city.name}
              </text>
            </g>
          );
        })}

        {/* بغداد */}
        {bg.visible && (
          <g opacity={(0.6 + 0.4 * clamp(t / 0.3)) * (1 - seg(t, T.endStart, T.endStart + 0.8))}>
            {pulses.map((ph, k) =>
              ph === null || t < 0.45 ? null : (
                <circle key={k} cx={bg.x} cy={bg.y} r={(12 + 70 * ph) * (0.55 + 0.45 * zoom)} fill="none" stroke={GOLD_L} strokeWidth={3} opacity={(1 - ph) * 0.95} />
              ),
            )}
            <circle cx={bg.x} cy={bg.y} r={(18 + 10 * zoom) * (1 + 0.25 * Math.max(0, Math.sin(Math.min(1, seg(t, 0.45, 0.85)) * Math.PI)))} fill="url(#dot)" />
            <circle cx={bg.x} cy={bg.y} r={5 + 3 * zoom} fill="#fff" />
            {[0, 1].map((k) => (
              <text
                key={k}
                x={k === 0 ? bg.x - 20 - 10 * zoom : bg.x + 18}
                y={k === 0 ? bg.y + 14 + 6 * zoom : bg.y + 44}
                textAnchor={k === 0 ? "start" : "end"}
                direction="rtl"
                fontFamily={FONT}
                fontWeight={800}
                fontSize={k === 0 ? 40 + 30 * zoom : 44}
                fill={GOLD_L}
                opacity={k === 0 ? easeOut((t - 0.4) / 0.5) * (1 - seg(t, 4.6, 5.4)) : seg(t, 10.6, 11.4)}
                style={{ paintOrder: "stroke", stroke: "rgba(4,20,12,.7)", strokeWidth: 9, strokeLinejoin: "round" }}
              >
                بغداد
              </text>
            ))}
          </g>
        )}
      </svg>
    </AbsoluteFill>
  );
};

function easeInOutSine(x: number) {
  return -(Math.cos(Math.PI * x) - 1) / 2;
}
