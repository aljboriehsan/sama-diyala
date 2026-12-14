import React from "react";
import { AbsoluteFill, random, useCurrentFrame } from "remotion";
import { FPS, H, W } from "./geo";

const STARS = Array.from({ length: 360 }, (_, i) => ({
  x: random("x" + i) * W,
  y: random("y" + i) * H,
  r: 0.5 + Math.pow(random("r" + i), 3) * 1.9,
  a: 0.25 + random("a" + i) * 0.75,
  ph: random("p" + i) * Math.PI * 2,
  sp: 0.6 + random("s" + i) * 1.6,
}));

// خلفية الفضاء: أخضر داكن جداً بنجوم خافتة تتلألأ ببطء
export const Space: React.FC = () => {
  const t = useCurrentFrame() / FPS;
  return (
    <AbsoluteFill style={{ background: "radial-gradient(120% 80% at 50% 58%, #0b3321 0%, #051a10 45%, #020a06 100%)" }}>
      <svg width={W} height={H}>
        {STARS.map((s, i) => (
          <circle key={i} cx={s.x} cy={s.y - t * 2.2 * s.r} r={s.r} fill="#fff" opacity={s.a * (0.65 + 0.35 * Math.sin(t * s.sp + s.ph))} />
        ))}
      </svg>
    </AbsoluteFill>
  );
};
