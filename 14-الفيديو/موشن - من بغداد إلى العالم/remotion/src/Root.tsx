import React from "react";
import { Composition } from "remotion";
import { fontsLoaded } from "./fonts";
import { FPS, H, TOTAL, W } from "./geo";
import { Main } from "./Main";

void fontsLoaded;

export const RemotionRoot: React.FC = () => (
  <Composition id="FromBaghdad" component={Main} durationInFrames={TOTAL * FPS} fps={FPS} width={W} height={H} />
);
