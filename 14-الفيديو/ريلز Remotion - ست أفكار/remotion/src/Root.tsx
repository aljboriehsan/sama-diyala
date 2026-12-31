import React from "react";
import { Composition } from "remotion";
import { fontsLoaded } from "./fonts";
import { FPS, H, W } from "./common";
import { R1_TOTAL, Shatter } from "./R1Shatter";
import { R2_TOTAL, Window } from "./R2Window";
import { R3_TOTAL, Passport } from "./R3Passport";
import { R4_TOTAL, Agent } from "./R4Agent";
import { R5_TOTAL, Silk } from "./R5Silk";
import { NewYear, R6_TOTAL } from "./R6NewYear";
import { Board, R7_TOTAL, BoardPlain, R7_PLAIN_TOTAL } from "./R7Board";
import { NewYearWindow, R9_TOTAL } from "./R9NewYearWindow";
import { Board8, R8_TOTAL, Board8Plain, R8_PLAIN_TOTAL } from "./R8Board";

void fontsLoaded;
const C = (id: string, c: React.FC, s: number) => <Composition id={id} component={c} durationInFrames={Math.round(s * FPS)} fps={FPS} width={W} height={H} />;

export const RemotionRoot: React.FC = () => (
  <>
    {C("R1Shatter", Shatter, R1_TOTAL)}
    {C("R2Window", Window, R2_TOTAL)}
    {C("R3Passport", Passport, R3_TOTAL)}
    {C("R4Agent", Agent, R4_TOTAL)}
    {C("R5Silk", Silk, R5_TOTAL)}
    {C("R6NewYear", NewYear, R6_TOTAL)}
    {C("R7Board", Board, R7_TOTAL)}
    {C("R7BoardPlain", BoardPlain, R7_PLAIN_TOTAL)}
    {C("R8Board", Board8, R8_TOTAL)}
    {C("R8BoardPlain", Board8Plain, R8_PLAIN_TOTAL)}
    {C("R9NewYearWindow", NewYearWindow, R9_TOTAL)}
  </>
);
