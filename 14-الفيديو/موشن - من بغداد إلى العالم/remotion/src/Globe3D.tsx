import { ThreeCanvas } from "@remotion/three";
import { useLoader } from "@react-three/fiber";
import React, { useMemo } from "react";
import { staticFile, useCurrentFrame } from "remotion";
import * as THREE from "three";
import { CAMZ, FOV, FPS, H, W, globeState, globeTransform } from "./geo";
import { PATCH } from "./patch";

const atmoVert = `
varying vec3 vN; varying vec3 vP;
void main(){ vN = normalize(normalMatrix * normal); vec4 mv = modelViewMatrix * vec4(position,1.0); vP = mv.xyz; gl_Position = projectionMatrix * mv; }`;
const atmoFrag = `
uniform vec3 col; uniform float k; uniform float pw;
varying vec3 vN; varying vec3 vP;
void main(){ vec3 v = normalize(-vP); float f = pow(clamp(1.0 - abs(dot(vN, v)), 0.0, 1.0), pw); gl_FragColor = vec4(col * f * k, clamp(f * k, 0.0, 1.0)); }`;
const haloFrag = `
uniform vec3 col; uniform float k;
varying vec3 vN; varying vec3 vP;
void main(){ vec3 v = normalize(-vP); float d = dot(vN, v); float f = pow(clamp(d, 0.0, 1.0), 3.2); gl_FragColor = vec4(col * f * k, clamp(f * k, 0.0, 1.0)); }`;

const Earth: React.FC<{ t: number }> = ({ t }) => {
  const [day, bump, patch] = useLoader(THREE.TextureLoader, [
    staticFile("earth.jpg"),
    staticFile("topology.png"),
    staticFile("patch.png"),
  ]);
  useMemo(() => {
    day.colorSpace = THREE.SRGBColorSpace;
    patch.colorSpace = THREE.SRGBColorSpace;
    day.anisotropy = 8;
    patch.anisotropy = 8;
  }, [day, patch]);
  const s = globeState(t);
  const { euler, pos } = globeTransform(s);
  const d2r = Math.PI / 180;
  const atmoU = useMemo(() => ({ col: { value: new THREE.Color("#7fc4ff") }, k: { value: 0.75 }, pw: { value: 2.6 } }), []);
  const rimU = useMemo(() => ({ col: { value: new THREE.Color("#8fd0ff") }, k: { value: 0.55 }, pw: { value: 3.5 } }), []);
  const haloU = useMemo(() => ({ col: { value: new THREE.Color("#5fb4ff") }, k: { value: 0.4 } }), []);
  return (
    <>
      <group position={pos} rotation={euler}>
        <mesh>
          <sphereGeometry args={[1, 192, 128]} />
          <meshStandardMaterial map={day} bumpMap={bump} bumpScale={1.4} roughness={0.92} metalness={0} />
        </mesh>
        <mesh renderOrder={1}>
          <sphereGeometry
            args={[
              1.0006,
              96,
              96,
              (PATCH.L0 + 180) * d2r,
              (PATCH.L1 - PATCH.L0) * d2r,
              (90 - PATCH.B1) * d2r,
              (PATCH.B1 - PATCH.B0) * d2r,
            ]}
          />
          <meshStandardMaterial map={patch} transparent depthWrite={false} roughness={0.92} metalness={0} />
        </mesh>
      </group>
      {/* هالة الغلاف الجوي */}
      <mesh position={pos}>
        <sphereGeometry args={[1.003, 128, 96]} />
        <shaderMaterial vertexShader={atmoVert} fragmentShader={atmoFrag} uniforms={rimU} blending={THREE.AdditiveBlending} transparent depthWrite={false} />
      </mesh>
      <mesh position={pos}>
        <sphereGeometry args={[1.11, 128, 96]} />
        <shaderMaterial vertexShader={atmoVert} fragmentShader={haloFrag} uniforms={haloU} side={THREE.BackSide} blending={THREE.AdditiveBlending} transparent depthWrite={false} />
      </mesh>
      <mesh position={pos}>
        <sphereGeometry args={[1.025, 128, 96]} />
        <shaderMaterial vertexShader={atmoVert} fragmentShader={atmoFrag} uniforms={atmoU} side={THREE.BackSide} blending={THREE.AdditiveBlending} transparent depthWrite={false} />
      </mesh>
    </>
  );
};

export const Globe3D: React.FC = () => {
  const frame = useCurrentFrame();
  const t = frame / FPS;
  return (
    <ThreeCanvas
      width={W}
      height={H}
      camera={{ fov: FOV, position: [0, 0, CAMZ], near: 0.01, far: 100 }}
      gl={{ antialias: true, alpha: true }}
      style={{ position: "absolute", inset: 0 }}
    >
      <ambientLight intensity={0.55} />
      <directionalLight position={[-4, 3, 8]} intensity={2.4} />
      <directionalLight position={[5, -2, 3]} intensity={0.35} color="#ffe2a8" />
      <Earth t={t} />
    </ThreeCanvas>
  );
};
