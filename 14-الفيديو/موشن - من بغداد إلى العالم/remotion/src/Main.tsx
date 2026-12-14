import React from "react";
import { AbsoluteFill, Html5Audio, staticFile } from "remotion";
import { Globe3D } from "./Globe3D";
import { Overlay } from "./Overlay";
import { Space } from "./Space";
import { Texts } from "./Texts";

export const Main: React.FC = () => (
  <AbsoluteFill style={{ background: "#020a06" }}>
    <Space />
    <Globe3D />
    <Overlay />
    <Texts />
    <Html5Audio src={staticFile("mix.wav")} />
  </AbsoluteFill>
);
